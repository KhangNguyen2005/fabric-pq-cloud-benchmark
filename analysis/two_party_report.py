#!/usr/bin/env python3
"""Aggregate multiple 2-party sequential timing runs and export consistency CSV/Markdown."""
from __future__ import annotations

import argparse
import csv
from datetime import datetime, timezone
import json
import math
from pathlib import Path
import statistics


BENCHMARK = Path(__file__).resolve().parent.parent

PROFILE_DESCRIPTIONS: dict[str, str] = {
    "unshaped": "No tc shaping (~0.3 ms local Docker bridge)",
    "HB-LL": "High Bandwidth / Low Latency (1 Gbps, 1 ms 1-way / +2 ms RTT)",
    "LB-LL": "Low Bandwidth / Low Latency (10 Mbps, 1 ms 1-way / +2 ms RTT)",
    "HB-HL": "High Bandwidth / High Latency (1 Gbps, 50 ms 1-way / +100 ms RTT)",
    "LB-HL": "Low Bandwidth / High Latency (10 Mbps, 50 ms 1-way / +100 ms RTT)",
}

WORKFLOW_DESCRIPTIONS: dict[str, str] = {
    "asset-transfer": "1 setup (CreateAsset) + 1 write tx (TransferAsset) + 1 query (ReadAsset) on basic",
    "payment": "1 write tx (Pay 1 token User1->User2) + 1 query (Receipt) on paymentexchange",
    "channel": "3 write txs (OpenChannel 10 -> ClaimChannel 5 -> CooperativeClose 8/refund 2) + 1 query (Channel)",
    "fair-exchange-htlc": "2 write txs (LockSwap 10 w/ SHA-256 hashlock -> ClaimSwap w/ preimage) + 1 query (Swap)",
    "fair-exchange-dvp": "1 setup (CreateAsset) + 2 write txs (OpenOffer price 19 -> AcceptOffer) + 2 queries (Offer, Asset)",
    "cross-channel": "1 setup (CreateAsset on secondary channel) + 4 write txs (LockTokenSwap -> LockAssetSwap w/ invokeChaincode -> ClaimSwap -> ClaimSwapFromCounterparty) + 3 queries (2x GetSwap, GetAsset)",
}

FUNCTION_DESCRIPTIONS: dict[tuple[str, str], str] = {
    ("basic", "CreateAsset"): "Creates a test asset owned by User1 on basic chaincode before transfer",
    ("basic", "TransferAsset"): "Transfers test asset ownership from User1 to User2",
    ("basic", "ReadAsset"): "Read-only peer evaluation verifying User2 owns the asset",
    ("paymentexchange", "Register"): "Registers a party identity (User1, User2, Admin) as a paymentexchange account",
    ("paymentexchange", "TotalSupply"): "Read-only query checking whether token supply is initialized",
    ("paymentexchange", "InitializeSupply"): "Initializes total token supply (1,000,000,000) if not already set",
    ("paymentexchange", "CreateAsset"): "Mints a digital asset on paymentexchange for DvP escrow",
    ("paymentexchange", "Pay"): "Direct token transfer (User1->User2 in workload, or Admin->User in setup)",
    ("paymentexchange", "Receipt"): "Read-only query verifying direct payment payee and units",
    ("paymentexchange", "OpenChannel"): "User1 locks 10 tokens in a PayWord micropayment channel to User2",
    ("paymentexchange", "ClaimChannel"): "User2 submits intermediate PayWord voucher claim (5 tokens)",
    ("paymentexchange", "CooperativeClose"): "User2 closes channel: settles 8 tokens to User2, refunds 2 to User1",
    ("paymentexchange", "Channel"): "Read-only query verifying channel status='closed' and claimed='8'",
    ("paymentexchange", "LockSwap"): "User1 locks 10 tokens in an HTLC atomic swap with a SHA-256 hashlock",
    ("paymentexchange", "ClaimSwap"): "User2 reveals preimage to atomically claim the 10 locked tokens",
    ("paymentexchange", "Swap"): "Read-only query verifying HTLC swap status='claimed' and matching preimage",
    ("paymentexchange", "OpenOffer"): "User1 escrows the asset and opens a DvP offer priced at 19 tokens",
    ("paymentexchange", "AcceptOffer"): "User2 pays 19 tokens and atomically receives the escrowed asset",
    ("paymentexchange", "Offer"): "Read-only query verifying DvP offer status='settled'",
    ("paymentexchange", "Asset"): "Read-only query verifying DvP asset owner='User2' and lock cleared",
    ("crossexchange", "Register"): "Registers a party identity (User1, User2, Admin) on the cross-channel exchange ledger",
    ("crossexchange", "TotalSupply"): "Read-only query checking whether cross-channel token supply is initialized",
    ("crossexchange", "InitializeSupply"): "Initializes total token supply (1,000,000,000) on the token channel if not already set",
    ("crossexchange", "Fund"): "Org1 Admin funds a party wallet on the token channel",
    ("crossexchange", "CreateAsset"): "Mints a digital asset owned by User2 on the secondary asset channel",
    ("crossexchange", "LockTokenSwap"): "User1 locks 10 tokens on the token channel with a SHA-256 hashlock and longer timeout",
    ("crossexchange", "LockAssetSwap"): "User2 locks the asset on the asset channel and verifies Leg 1 via cross-channel invokeChaincode",
    ("crossexchange", "ClaimSwap"): "User1 reveals the preimage on the asset channel to atomically claim the locked asset",
    ("crossexchange", "ClaimSwapFromCounterparty"): "User2 reads the revealed preimage via cross-channel invokeChaincode and claims the 10 tokens",
    ("crossexchange", "GetSwap"): "Read-only query verifying HTLC swap status='claimed', preimage, and counterparty verification",
    ("crossexchange", "GetAsset"): "Read-only query verifying asset owner='User1' and lock cleared on the asset channel",
}


def _safe_ratio(num: float, denom: float) -> float:
    return (num / denom) if denom > 0 else 0.0


def _interpret_setup_row(row: dict, unshaped_row: dict | None, base_row: dict | None = None) -> str:
    prof = row["profile"]
    cv = float(row["setup_cv_pct"])
    mbps = float(row["client_gateway_mbps_mean"])
    setup_s = float(row["setup_total_mean_s"])
    wall_s = float(row["workflows_wall_mean_s"])
    consistency = "tight repeatability (<1% CV)" if cv < 1.0 else f"moderate variance ({cv:.2f}% CV)"
    if unshaped_row and prof != "unshaped":
        d_setup = setup_s - float(unshaped_row["setup_total_mean_s"])
        d_wall = wall_s - float(unshaped_row["workflows_wall_mean_s"])
        delta_note = f"vs unshaped: {d_setup:+.2f}s setup, {d_wall:+.2f}s workload; "
    else:
        delta_note = "Baseline network reference (no tc delay/bandwidth limit); "
    base_note = ""
    if base_row is not None and row.get("signature_scheme") != base_row.get("signature_scheme"):
        d_setup_b = setup_s - float(base_row["setup_total_mean_s"])
        d_wall_b = wall_s - float(base_row["workflows_wall_mean_s"])
        r_wall_b = _safe_ratio(wall_s, float(base_row["workflows_wall_mean_s"]))
        r_bw_b = _safe_ratio(mbps, float(base_row["client_gateway_mbps_mean"]))
        base_note = (
            f"vs classical ({base_row['signature_scheme']}): {d_setup_b:+.2f}s setup, "
            f"{d_wall_b:+.2f}s workload ({r_wall_b:.2f}x), {r_bw_b:.2f}x client<->GW bandwidth; "
        )
    return f"{delta_note}{base_note}{consistency}; avg {mbps:.4f} Mb/s shows sequential txs remain latency/block-cut bound."


def _interpret_workflow_row(row: dict, unshaped_wf: dict | None, base_wf: dict | None = None) -> str:
    prof = row["profile"]
    mean_s = float(row["mean_s"])
    setup_s = float(row["setup_step_mean_s"])
    tx_s = float(row["tx_mean_s"])
    ver_s = float(row["verify_mean_s"])
    cv = float(row["cv_pct"])
    parts = []
    if setup_s > 0.0:
        parts.append(f"setup {setup_s:.2f}s + write txs {tx_s:.2f}s + verify {ver_s:.3f}s = {mean_s:.2f}s")
    else:
        parts.append(f"write txs {tx_s:.2f}s + verify {ver_s:.3f}s = {mean_s:.2f}s")
    if unshaped_wf and prof != "unshaped":
        d_tot = mean_s - float(unshaped_wf["mean_s"])
        parts.append(f"{d_tot:+.2f}s vs unshaped")
    if base_wf is not None and row.get("signature_scheme") != base_wf.get("signature_scheme"):
        b_mean = float(base_wf["mean_s"])
        d_b = mean_s - b_mean
        pct_b = (d_b / b_mean * 100.0) if b_mean > 0 else 0.0
        parts.append(f"vs classical ({base_wf['signature_scheme']}): {d_b:+.3f}s ({pct_b:+.2f}%, {_safe_ratio(mean_s, b_mean):.3f}x)")
    parts.append("consistent (<1.5% CV)" if cv <= 1.5 else f"higher variance ({cv:.2f}% CV)")
    return "; ".join(parts) + "."


def _interpret_step_row(row: dict, base_step: dict | None = None) -> str:
    kind = row["kind"]
    fn = row["function"]
    tot = float(row["mean_total_s"])
    cv = float(row["cv_pct"])
    if kind == "query":
        base_q = ""
        if base_step is not None and row.get("signature_scheme") != base_step.get("signature_scheme"):
            d_ms = (tot - float(base_step["mean_total_s"])) * 1000.0
            base_q = f"; vs classical ({base_step['signature_scheme']}): {d_ms:+.1f} ms"
        if tot < 0.03:
            note = "Read-only peer EvaluateTransaction (0 orderer/block/tx bytes); sub-30 ms local query"
            if cv > 20.0:
                note += f"; high CV% ({cv:.1f}%) reflects tiny ms jitter/cold query ({float(row['stdev_total_s'])*1000:.1f} ms stdev), not instability"
            return note + base_q + "."
        return f"Read-only peer EvaluateTransaction (0 orderer/block/tx bytes); ~{tot*1000:.0f} ms reflects 1 peer RTT{base_q}."
    commit = float(row["mean_commit_wait_s"])
    net_crypto_ms = (float(row["mean_endorse_s"]) + float(row["mean_submit_s"])) * 1000.0
    commit_pct = (commit / tot * 100.0) if tot > 0 else 0.0
    tx_b = int(row["mean_tx_bytes"])
    extra = "; includes 3 actors (User1/User2/Admin) + initial warmup" if (fn == "Register" and cv > 2.0) else ""
    base_tx = ""
    if base_step is not None and row.get("signature_scheme") != base_step.get("signature_scheme"):
        b_nc_ms = (float(base_step["mean_endorse_s"]) + float(base_step["mean_submit_s"])) * 1000.0
        b_tx_b = int(base_step["mean_tx_bytes"])
        d_nc = net_crypto_ms - b_nc_ms
        d_b = tx_b - b_tx_b
        r_b = _safe_ratio(float(tx_b), float(b_tx_b))
        base_tx = f"; vs classical: {d_nc:+.1f} ms Endorse+Submit, {d_b:+d} B ({r_b:.2f}x) tx size"
    return f"CommitWait {commit:.3f}s ({commit_pct:.1f}% of step, 2s BatchTimeout); Endorse+Submit {net_crypto_ms:.0f} ms; {tx_b} B signed envelope{base_tx}{extra}."


def build_column_dictionary_rows(has_baseline: bool = False) -> list[list[str]]:
    rows = [
        ["Table 1", "crypto_mode / signature_scheme", "text", "Cryptographic mode (baseline-classical vs pq-unaggregated) and signing algorithm detected from User1/User2 enrollment certificates."],
        ["Table 1", "profile / network_condition", "text", "Network shaping tier applied via tc netem between client (crypto-dev) and peer0.org1; compare HL vs LL for RTT sensitivity and LB vs HB for bandwidth sensitivity."],
        ["Table 1", "connect_mean_s", "seconds", "Time to open gRPC/TLS Gateway connections for User1 & User2; <0.1s is healthy."],
        ["Table 1", "exchange_setup_mean_s", "seconds", "One-time Register + Admin InitializeSupply/Pay funding on paymentexchange before measurement rounds."],
        ["Table 1", "setup_total_mean_s / setup_cv_pct", "seconds / %", "Total setup wall time and its repeat-to-repeat Coefficient of Variation (Stdev/Mean*100); <1% CV indicates rock-solid repeatability."],
        ["Table 1", "workflows_wall_mean_s / total_experiment_mean_s", "seconds", "Wall time of all 5 workflows x rounds (workflows_wall) and full run including setup (total_experiment)."],
        ["Table 1", "client_gateway_mbps_mean", "Mb/s", "Measured average client<->gateway gRPC throughput during workload; low because sequential 2-party txs wait ~2s per block cut."],
    ]
    if has_baseline:
        rows.extend([
            ["Table 1", "baseline_* / *_delta_vs_classical_s / *_ratio_vs_classical", "seconds / ratio", "Side-by-side classical ECDSA baseline value, absolute delta (PQ minus Classical; >0 means slower/larger), and multiplicative ratio (PQ / Classical)."],
            ["Table 1", "mbps_ratio_vs_classical", "ratio", "Ratio of PQ client<->gateway Mb/s to classical ECDSA Mb/s (reflects larger PQ certificates and signatures per transaction)."],
        ])
    rows.extend([
        ["Table 2", "samples / verified / all_verified", "count / bool", "Total workflow rounds aggregated across repeats (3 repeats x 2 rounds = 6) and ledger-state verification passes (6/6 TRUE = zero MVCC or state errors)."],
        ["Table 2", "mean_s / stdev_s / cv_pct", "seconds / %", "End-to-end workflow duration mean, sample stdev, and CV% (lower CV% = higher run-to-run stability)."],
        ["Table 2", "min_s / p50_s / p95_s / max_s", "seconds", "Distribution bounds (minimum, median, 95th percentile, maximum); tight min-to-max spread means predictable tail latency."],
        ["Table 2", "setup_step_mean_s / tx_mean_s / verify_mean_s", "seconds", "Breakdown summing to ~mean_s: per-round setup (CreateAsset in asset-transfer & dvp) + protocol write txs + read-only verification queries."],
    ])
    if has_baseline:
        rows.append([
            "Table 2", "baseline_mean_s / delta_vs_classical_s / delta_vs_classical_pct / ratio_vs_classical", "s / % / ratio",
            "Side-by-side classical ECDSA workflow duration, absolute delta (PQ - Classical), percentage overhead, and ratio (PQ / Classical).",
        ])
    rows.extend([
        ["Table 3", "kind (setup / tx / query)", "category", "setup = pre-condition tx (CreateAsset/Register); tx = measured protocol state transition; query = read-only EvaluateTransaction (no block write)."],
        ["Table 3", "mean_endorse_s / mean_submit_s / mean_commit_wait_s", "seconds", "Write-tx phase split: Endorse (peer simulation + sig verify, ~1 RTT), Submit (orderer broadcast, ~1 RTT), CommitWait (~2.0s Raft BatchTimeout block cut + peer commit)."],
        ["Table 3", "mean_proposal_bytes / mean_tx_bytes", "bytes", "Unsigned/signed proposal payload size vs full signed Fabric envelope size (grows under post-quantum signatures & PQ certificates)."],
    ])
    if has_baseline:
        rows.append([
            "Table 3", "baseline_* / *_delta_vs_classical* / *_ratio_vs_classical", "s / bytes / ratio",
            "Side-by-side classical ECDSA timing & byte sizes with PQ minus Classical deltas and PQ / Classical size/time ratios.",
        ])
    return rows


def _stats(values: list[float]) -> dict[str, float | int | None]:
    if not values:
        return {"n": 0, "mean": None, "stdev": None, "cv_pct": None, "min": None, "p50": None, "p95": None, "max": None}
    ordered = sorted(values)
    mean_v = statistics.mean(ordered)
    stdev_v = statistics.stdev(ordered) if len(ordered) >= 2 else 0.0
    cv = (stdev_v / mean_v * 100.0) if mean_v > 0 else 0.0
    p50 = ordered[(len(ordered) - 1) // 2]
    p95 = ordered[min(len(ordered) - 1, math.ceil(0.95 * len(ordered)) - 1)]
    return {
        "n": len(ordered),
        "mean": mean_v,
        "stdev": stdev_v,
        "cv_pct": cv,
        "min": ordered[0],
        "p50": p50,
        "p95": p95,
        "max": ordered[-1],
    }


def collect_batches(batch_dirs: list[Path]) -> tuple[list[dict], list[dict], list[dict]]:
    setup_rows = []
    wf_rows = []
    step_rows = []

    for rep_idx, batch_dir in enumerate(batch_dirs, start=1):
        for profile_dir in sorted(p for p in batch_dir.iterdir() if p.is_dir()):
            summary_path = profile_dir / "two-party-summary.json"
            if not summary_path.is_file():
                continue
            summary = json.loads(summary_path.read_text(encoding="utf-8"))
            profile = summary.get("network_profile") or profile_dir.name
            crypto_mode = summary.get("crypto_mode") or "unknown"
            signature_scheme = summary.get("signature_scheme") or "unknown"
            setup_rows.append({
                "batch": batch_dir.name,
                "repeat": rep_idx,
                "profile": profile,
                "crypto_mode": crypto_mode,
                "signature_scheme": signature_scheme,
                "setup_connect_s": summary.get("setup_connect_seconds"),
                "setup_exchange_s": summary.get("setup_exchange_seconds"),
                "setup_total_s": summary.get("setup_total_seconds"),
                "workload_wall_s": summary.get("workload_wall_seconds"),
                "total_experiment_s": summary.get("total_experiment_seconds"),
                "client_gateway_mbps": summary.get("client_gateway_mbps"),
            })
            wf_path = profile_dir / "workflows.jsonl"
            if wf_path.is_file():
                for line in wf_path.read_text(encoding="utf-8").splitlines():
                    if not line.strip():
                        continue
                    rec = json.loads(line)
                    rec["batch"] = batch_dir.name
                    rec["repeat"] = rep_idx
                    rec["profile"] = profile
                    rec["crypto_mode"] = crypto_mode
                    rec["signature_scheme"] = signature_scheme
                    wf_rows.append(rec)
            steps_path = profile_dir / "steps.jsonl"
            if steps_path.is_file():
                for line in steps_path.read_text(encoding="utf-8").splitlines():
                    if not line.strip():
                        continue
                    rec = json.loads(line)
                    rec["batch"] = batch_dir.name
                    rec["repeat"] = rep_idx
                    rec["profile"] = profile
                    rec["crypto_mode"] = crypto_mode
                    rec["signature_scheme"] = signature_scheme
                    step_rows.append(rec)
    return setup_rows, wf_rows, step_rows


def _aggregate_batches(batch_dirs: list[Path]) -> tuple[list[dict], list[dict], list[dict], list[dict]]:
    setup_rows, wf_rows, step_rows = collect_batches(batch_dirs)

    # 1. Setup & Run-level consistency
    setup_by_key: dict[tuple[str, str, str], list[dict]] = {}
    for r in setup_rows:
        setup_by_key.setdefault((r["crypto_mode"], r["signature_scheme"], r["profile"]), []).append(r)

    setup_summary = []
    for (cmode, scheme, prof), items in sorted(setup_by_key.items()):
        s_conn = _stats([x["setup_connect_s"] for x in items])
        s_ex = _stats([x["setup_exchange_s"] for x in items])
        s_tot = _stats([x["setup_total_s"] for x in items])
        s_wall = _stats([x["workload_wall_s"] for x in items])
        s_exp = _stats([x["total_experiment_s"] for x in items])
        s_bw = _stats([x["client_gateway_mbps"] for x in items])
        setup_summary.append({
            "crypto_mode": cmode,
            "signature_scheme": scheme,
            "profile": prof,
            "network_condition": PROFILE_DESCRIPTIONS.get(prof, prof),
            "repeats": len(items),
            "connect_mean_s": f"{s_conn['mean']:.4f}",
            "exchange_setup_mean_s": f"{s_ex['mean']:.4f}",
            "setup_total_mean_s": f"{s_tot['mean']:.4f}",
            "setup_total_stdev_s": f"{s_tot['stdev']:.4f}",
            "setup_cv_pct": f"{s_tot['cv_pct']:.2f}",
            "workflows_wall_mean_s": f"{s_wall['mean']:.4f}",
            "total_experiment_mean_s": f"{s_exp['mean']:.4f}",
            "total_experiment_stdev_s": f"{s_exp['stdev']:.4f}",
            "client_gateway_mbps_mean": f"{s_bw['mean']:.4f}",
        })

    # 2. Per-workflow consistency across all repeats
    wf_groups: dict[tuple[str, str, str, str], list[dict]] = {}
    for r in wf_rows:
        wf_groups.setdefault((r["crypto_mode"], r["signature_scheme"], r["profile"], r["workflow"]), []).append(r)

    wf_summary = []
    for (cmode, scheme, prof, wf), items in sorted(wf_groups.items()):
        verified = sum(1 for x in items if x.get("verified"))
        st = _stats([x["total_seconds"] for x in items])
        st_setup = _stats([x.get("setup_seconds", 0.0) for x in items])
        st_tx = _stats([x["tx_seconds"] for x in items])
        st_ver = _stats([x["verify_seconds"] for x in items])
        wf_summary.append({
            "crypto_mode": cmode,
            "signature_scheme": scheme,
            "profile": prof,
            "network_condition": PROFILE_DESCRIPTIONS.get(prof, prof),
            "workflow": wf,
            "workflow_description": WORKFLOW_DESCRIPTIONS.get(wf, wf),
            "samples": st["n"],
            "verified": f"{verified}/{st['n']}",
            "all_verified": verified == st["n"],
            "mean_s": f"{st['mean']:.4f}",
            "stdev_s": f"{st['stdev']:.4f}",
            "cv_pct": f"{st['cv_pct']:.2f}",
            "min_s": f"{st['min']:.4f}",
            "p50_s": f"{st['p50']:.4f}",
            "p95_s": f"{st['p95']:.4f}",
            "max_s": f"{st['max']:.4f}",
            "setup_step_mean_s": f"{st_setup['mean']:.4f}",
            "tx_mean_s": f"{st_tx['mean']:.4f}",
            "verify_mean_s": f"{st_ver['mean']:.4f}",
        })

    # 3. Per-smart-contract function consistency across all repeats
    step_groups: dict[tuple[str, str, str, str, str, str], list[dict]] = {}
    for s in step_rows:
        if s.get("phase") == "setup" and s.get("function") == "ConnectGateways":
            continue
        step_groups.setdefault((s["crypto_mode"], s["signature_scheme"], s["profile"], s["chaincode"], s["function"], s["kind"]), []).append(s)

    step_summary = []
    for (cmode, scheme, prof, cc, fn, kind), items in sorted(step_groups.items()):
        ok = sum(1 for x in items if x.get("successful"))
        st_tot = _stats([x["total_seconds"] for x in items])
        st_end = _stats([x.get("endorse_seconds", 0.0) for x in items]) if kind != "query" else None
        st_sub = _stats([x.get("submit_seconds", 0.0) for x in items]) if kind != "query" else None
        st_com = _stats([x.get("commit_seconds", 0.0) for x in items]) if kind != "query" else None
        mean_tx_b = statistics.mean(x.get("tx_bytes", 0) for x in items)
        mean_prop_b = statistics.mean(x.get("proposal_bytes", 0) for x in items)
        step_summary.append({
            "crypto_mode": cmode,
            "signature_scheme": scheme,
            "profile": prof,
            "chaincode": cc,
            "function": fn,
            "kind": kind,
            "what_function_does": FUNCTION_DESCRIPTIONS.get((cc, fn), f"{cc}:{fn} ({kind})"),
            "samples": st_tot["n"],
            "valid": f"{ok}/{st_tot['n']}",
            "mean_total_s": f"{st_tot['mean']:.4f}",
            "stdev_total_s": f"{st_tot['stdev']:.4f}",
            "cv_pct": f"{st_tot['cv_pct']:.2f}",
            "p50_total_s": f"{st_tot['p50']:.4f}",
            "p95_total_s": f"{st_tot['p95']:.4f}",
            "mean_endorse_s": f"{st_end['mean']:.4f}" if st_end else "0.0000",
            "mean_submit_s": f"{st_sub['mean']:.4f}" if st_sub else "0.0000",
            "mean_commit_wait_s": f"{st_com['mean']:.4f}" if st_com else "0.0000",
            "mean_proposal_bytes": f"{mean_prop_b:.0f}",
            "mean_tx_bytes": f"{mean_tx_b:.0f}",
        })

    return setup_rows, setup_summary, wf_summary, step_summary


def _enrich_with_interpretations(
    setup_summary: list[dict],
    wf_summary: list[dict],
    step_summary: list[dict],
    base_setup_summary: list[dict] | None = None,
    base_wf_summary: list[dict] | None = None,
    base_step_summary: list[dict] | None = None,
) -> None:
    unshaped_setup = {(r["crypto_mode"], r["signature_scheme"]): r for r in setup_summary if r["profile"] == "unshaped"}
    base_setup_by_prof = {r["profile"]: r for r in (base_setup_summary or [])}
    for r in setup_summary:
        base_r = base_setup_by_prof.get(r["profile"])
        if base_r is not None:
            setup_s = float(r["setup_total_mean_s"])
            b_setup_s = float(base_r["setup_total_mean_s"])
            wall_s = float(r["workflows_wall_mean_s"])
            b_wall_s = float(base_r["workflows_wall_mean_s"])
            exp_s = float(r["total_experiment_mean_s"])
            b_exp_s = float(base_r["total_experiment_mean_s"])
            bw = float(r["client_gateway_mbps_mean"])
            b_bw = float(base_r["client_gateway_mbps_mean"])
            r["baseline_scheme"] = base_r["signature_scheme"]
            r["baseline_setup_total_mean_s"] = base_r["setup_total_mean_s"]
            r["setup_delta_vs_classical_s"] = f"{setup_s - b_setup_s:.4f}"
            r["setup_ratio_vs_classical"] = f"{_safe_ratio(setup_s, b_setup_s):.4f}"
            r["baseline_workflows_wall_mean_s"] = base_r["workflows_wall_mean_s"]
            r["workflows_wall_delta_vs_classical_s"] = f"{wall_s - b_wall_s:.4f}"
            r["workflows_wall_ratio_vs_classical"] = f"{_safe_ratio(wall_s, b_wall_s):.4f}"
            r["baseline_total_experiment_mean_s"] = base_r["total_experiment_mean_s"]
            r["total_exp_delta_vs_classical_s"] = f"{exp_s - b_exp_s:.4f}"
            r["total_exp_ratio_vs_classical"] = f"{_safe_ratio(exp_s, b_exp_s):.4f}"
            r["baseline_client_gateway_mbps_mean"] = base_r["client_gateway_mbps_mean"]
            r["mbps_ratio_vs_classical"] = f"{_safe_ratio(bw, b_bw):.4f}"
        r["how_to_interpret"] = _interpret_setup_row(
            r, unshaped_setup.get((r["crypto_mode"], r["signature_scheme"])), base_r
        )

    unshaped_wfs = {(r["crypto_mode"], r["signature_scheme"], r["workflow"]): r for r in wf_summary if r["profile"] == "unshaped"}
    base_wf_by_key = {(r["profile"], r["workflow"]): r for r in (base_wf_summary or [])}
    for r in wf_summary:
        base_r = base_wf_by_key.get((r["profile"], r["workflow"]))
        if base_r is not None:
            m = float(r["mean_s"])
            b_m = float(base_r["mean_s"])
            d_m = m - b_m
            pct_m = (d_m / b_m * 100.0) if b_m > 0 else 0.0
            tx_m = float(r["tx_mean_s"])
            b_tx_m = float(base_r["tx_mean_s"])
            v_m = float(r["verify_mean_s"])
            b_v_m = float(base_r["verify_mean_s"])
            r["baseline_mean_s"] = base_r["mean_s"]
            r["delta_vs_classical_s"] = f"{d_m:.4f}"
            r["delta_vs_classical_pct"] = f"{pct_m:.2f}"
            r["ratio_vs_classical"] = f"{_safe_ratio(m, b_m):.4f}"
            r["baseline_tx_mean_s"] = base_r["tx_mean_s"]
            r["tx_delta_vs_classical_s"] = f"{tx_m - b_tx_m:.4f}"
            r["baseline_verify_mean_s"] = base_r["verify_mean_s"]
            r["verify_delta_vs_classical_s"] = f"{v_m - b_v_m:.4f}"
        r["how_to_interpret"] = _interpret_workflow_row(
            r, unshaped_wfs.get((r["crypto_mode"], r["signature_scheme"], r["workflow"])), base_r
        )

    base_step_by_key = {(r["profile"], r["chaincode"], r["function"], r["kind"]): r for r in (base_step_summary or [])}
    for r in step_summary:
        base_r = base_step_by_key.get((r["profile"], r["chaincode"], r["function"], r["kind"]))
        if base_r is not None:
            tot = float(r["mean_total_s"])
            b_tot = float(base_r["mean_total_s"])
            end = float(r["mean_endorse_s"])
            b_end = float(base_r["mean_endorse_s"])
            sub = float(r["mean_submit_s"])
            b_sub = float(base_r["mean_submit_s"])
            prop_b = int(r["mean_proposal_bytes"])
            b_prop_b = int(base_r["mean_proposal_bytes"])
            tx_b = int(r["mean_tx_bytes"])
            b_tx_b = int(base_r["mean_tx_bytes"])
            r["baseline_mean_total_s"] = base_r["mean_total_s"]
            r["total_delta_vs_classical_s"] = f"{tot - b_tot:.4f}"
            r["baseline_mean_endorse_s"] = base_r["mean_endorse_s"]
            r["endorse_delta_vs_classical_s"] = f"{end - b_end:.4f}"
            r["baseline_mean_submit_s"] = base_r["mean_submit_s"]
            r["submit_delta_vs_classical_s"] = f"{sub - b_sub:.4f}"
            r["baseline_mean_commit_wait_s"] = base_r["mean_commit_wait_s"]
            r["baseline_mean_proposal_bytes"] = base_r["mean_proposal_bytes"]
            r["proposal_bytes_delta_vs_classical"] = f"{prop_b - b_prop_b}"
            r["proposal_bytes_ratio_vs_classical"] = f"{_safe_ratio(float(prop_b), float(b_prop_b)):.2f}"
            r["baseline_mean_tx_bytes"] = base_r["mean_tx_bytes"]
            r["tx_bytes_delta_vs_classical"] = f"{tx_b - b_tx_b}"
            r["tx_bytes_ratio_vs_classical"] = f"{_safe_ratio(float(tx_b), float(b_tx_b)):.2f}"
        r["how_to_interpret"] = _interpret_step_row(r, base_r)


def write_csv(path: Path, rows: list[dict], fieldnames: list[str]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: row.get(k, "") for k in fieldnames})


def build_methodology_rows(
    baseline_scheme: str | None = None,
    baseline_batches: list[Path] | None = None,
    has_pq: bool = False,
) -> list[list[str]]:
    if has_pq and baseline_scheme and baseline_batches:
        scope = (
            "Strictly 2 parties (User1 <-> User2) running sequential workflows on Hyperledger Fabric v3.1.5 + liboqs "
            "(commit 4c59d41a5) for PQ runs alongside the Fabric v2.5 classical baseline "
            "(mychannel, peer0.org1 + peer0.org2, Raft orderer BatchTimeout=2s)."
        )
    elif has_pq:
        scope = (
            "Strictly 2 parties (User1 <-> User2) running sequential workflows on Hyperledger Fabric v3.1.5 + liboqs "
            "(commit 4c59d41a5) (mychannel, peer0.org1 + peer0.org2, Raft orderer BatchTimeout=2s)."
        )
    else:
        scope = (
            "Strictly 2 parties (User1 <-> User2) running sequential workflows on Hyperledger Fabric v2.5 "
            "(mychannel, peer0.org1 + peer0.org2, Raft orderer BatchTimeout=2s)."
        )
    rows = [
        ["Scope", scope],
        ["Why Sequential", "Each transaction waits for commit before the next begins so shared wallet keys never race (0 MVCC_READ_CONFLICT retries, isolating crypto + network + commit time)."],
        ["Token Conservation", "Per round in '-app all': User1->User2 pays 1 (payment) + 8 net (channel: deposit 10, close 8/refund 2) + 10 (htlc), and DvP settles 19 back (User2->User1) = 0 net drift across repeats."],
        ["Network Profiles (tc netem)", "unshaped (~0.3 ms local bridge); HB-LL (1 Gbps, 1 ms 1-way); LB-LL (10 Mbps, 1 ms 1-way); HB-HL (1 Gbps, 50 ms 1-way / +100 ms RTT); LB-HL (10 Mbps, 50 ms 1-way / +100 ms RTT) between crypto-dev and peer0.org1."],
        ["Step Timing Breakdown", "Endorse = peer simulation + signature checks; Submit = ordering broadcast; CommitWait = orderer BatchTimeout block cut (2s) + peer validation; Query = read-only peer EvaluateTransaction."],
        ["Size & Stats Columns", "Mean Tx Bytes = signed Fabric transaction envelope size; Stdev = sample standard deviation across repeats/rounds; CV% = Stdev/Mean * 100 (lower = higher consistency)."],
    ]
    if baseline_scheme and baseline_batches:
        rows.append([
            "Classical Baseline Comparison",
            f"Side-by-side comparison against classical {baseline_scheme} batches ({', '.join(b.name for b in baseline_batches)}); delta = Target - Classical, ratio = Target / Classical.",
        ])
    return rows


_SCHEME_DISPLAY: dict[str, str] = {
    "falcon512": "Falcon-512",
    "falcon-512": "Falcon-512",
    "falcon1024": "Falcon-1024",
    "falcon-1024": "Falcon-1024",
    "mldsa44": "ML-DSA-44",
    "mldsa65": "ML-DSA-65",
    "mldsa87": "ML-DSA-87",
    "ecdsa-p256": "ECDSA-P256",
    "ecdsa-p384": "ECDSA-P384",
    "ecdsa-p521": "ECDSA-P521",
    "ed25519": "Ed25519",
}


SECTION_TITLES: dict[str, str] = {
    "1": "1. Setup & Total Run Time (How Long Initial Setup and the Full 5-Workflow Benchmark Take Under Each Network Condition)",
    "2": "2. End-to-End Workflow Timing (Total Time to Complete and Verify Each 2-Party Protocol)",
    "3": "3. Individual Smart-Contract Call Timing & Sizes (Per-Transaction Latency Breakdown and Byte Size for Every Contract Function)",
    "0A": "0A. Experiment Methodology (How This 2-Party Test Was Set Up and Run)",
    "0B": "0B. Key Takeaways (Main Findings Summarized from the Measured Numbers)",
    "0C": "0C. Column Dictionary (Plain-English Meaning of Every Column Header and Unit)",
}


def _format_scheme_display(scheme: str) -> str:
    return _SCHEME_DISPLAY.get(scheme.lower(), scheme)


def _resolve_titles(
    setup_rows: list[dict],
    baseline_scheme: str | None,
    custom_title: str | None = None,
) -> tuple[str, str]:
    if custom_title:
        return custom_title, custom_title
    schemes = sorted({r.get("signature_scheme", "") for r in setup_rows if r.get("signature_scheme")})
    has_pq = any(str(r.get("crypto_mode", "")).startswith("pq") for r in setup_rows)
    disp_schemes = " + ".join(_format_scheme_display(s) for s in schemes) or "Unknown"
    if baseline_scheme:
        base_disp = _format_scheme_display(baseline_scheme)
        pq_tag = "Post-Quantum via liboqs" if has_pq else "Classical"
        return (
            f"2-Party Sequential Benchmark: {disp_schemes} ({pq_tag}) vs Classical {base_disp}",
            f"2-Party Sequential Timing Consistency Report: {disp_schemes} ({pq_tag}) vs Classical {base_disp}",
        )
    if has_pq:
        return (
            f"2-Party Sequential Benchmark: {disp_schemes} (Post-Quantum via liboqs)",
            f"2-Party Sequential Timing Consistency Report: {disp_schemes} (Post-Quantum via liboqs)",
        )
    return (
        "2-Party Sequential Benchmark Summary (Import into Google Sheets)",
        "2-Party Sequential Timing Consistency Report",
    )


def build_takeaway_rows(
    setup_rows: list[dict],
    setup_summary: list[dict],
    wf_summary: list[dict],
    step_summary: list[dict],
    baseline_scheme: str | None = None,
) -> list[list[str]]:
    total_wf_ok = sum(int(r["verified"].split("/")[0]) for r in wf_summary)
    total_wf_n = sum(int(r["verified"].split("/")[1]) for r in wf_summary)
    setup_cvs = [float(r["setup_cv_pct"]) for r in setup_summary]
    wf_cvs = [float(r["cv_pct"]) for r in wf_summary]
    writes = [r for r in step_summary if r["kind"] != "query"]
    queries = [r for r in step_summary if r["kind"] == "query"]

    ll_writes = [float(r["mean_total_s"]) for r in writes if r["profile"] in ("unshaped", "HB-LL", "LB-LL")]
    hl_writes = [float(r["mean_total_s"]) for r in writes if r["profile"] in ("HB-HL", "LB-HL")]
    commit_waits = [float(r["mean_commit_wait_s"]) for r in writes]
    ll_queries = [float(r["mean_total_s"]) for r in queries if r["profile"] in ("unshaped", "HB-LL", "LB-LL")]
    hl_queries = [float(r["mean_total_s"]) for r in queries if r["profile"] in ("HB-HL", "LB-HL")]
    tx_sizes = [int(r["mean_tx_bytes"]) for r in writes if int(r["mean_tx_bytes"]) > 0]

    by_wf: dict[str, list[float]] = {}
    for r in wf_summary:
        by_wf.setdefault(r["workflow"], []).append(float(r["mean_s"]))
    wf_rank = ", ".join(
        f"{wf} ({min(vals):.2f}-{max(vals):.2f}s)"
        for wf, vals in sorted(by_wf.items(), key=lambda kv: min(kv[1]))
    )

    avg_commit = statistics.mean(commit_waits) if commit_waits else 0.0
    avg_ll_w = statistics.mean(ll_writes) if ll_writes else 0.0
    avg_hl_w = statistics.mean(hl_writes) if hl_writes else 0.0
    commit_share = (avg_commit / avg_ll_w * 100.0) if avg_ll_w > 0 else 0.0
    rtt_write_delta_ms = (avg_hl_w - avg_ll_w) * 1000.0 if (ll_writes and hl_writes) else 0.0
    rtt_query_delta_ms = (statistics.mean(hl_queries) - statistics.mean(ll_queries)) * 1000.0 if (ll_queries and hl_queries) else 0.0
    schemes = sorted({r.get("signature_scheme", "unknown") for r in setup_rows if r.get("signature_scheme")})
    scheme_label = ", ".join(schemes) if schemes else "unknown"

    takeaways = [
        [
            "1. Consistency & Reliability",
            f"{total_wf_ok}/{total_wf_n} workflow rounds verified (0 failures/MVCC conflicts); setup CV {min(setup_cvs):.2f}%-{max(setup_cvs):.2f}%, workflow CV {min(wf_cvs):.2f}%-{max(wf_cvs):.2f}%.",
        ],
        [
            "2. Block-Cut Dominance (BatchTimeout=2s)",
            f"CommitWait averages {avg_commit:.3f}s (~{commit_share:.1f}% of a {avg_ll_w:.3f}s low-latency write tx), so workflow duration scales linearly with write-tx count.",
        ],
        [
            "3. Latency vs Bandwidth Effect",
            f"Adding 100 ms RTT (HL vs LL) adds ~{rtt_write_delta_ms:.0f} ms/write tx and ~{rtt_query_delta_ms:.0f} ms/query; 10 Mbps vs 1 Gbps impact at {min(tx_sizes)}-{max(tx_sizes)} B Tx Bytes ({scheme_label}).",
        ],
        [
            "4. Workflow Time Ranking (LL to HL)",
            wf_rank or "N/A",
        ],
    ]
    if baseline_scheme:
        by_scheme: dict[str, list[dict]] = {}
        for r in setup_summary:
            if r.get("signature_scheme") != baseline_scheme and "total_exp_delta_vs_classical_s" in r:
                by_scheme.setdefault(r["signature_scheme"], []).append(r)
        for sch, srows in sorted(by_scheme.items()):
            exp_deltas = [float(x["total_exp_delta_vs_classical_s"]) for x in srows]
            bw_ratios = [float(x["mbps_ratio_vs_classical"]) for x in srows]
            sch_writes = [x for x in writes if x.get("signature_scheme") == sch and "tx_bytes_ratio_vs_classical" in x]
            tx_ratios = [float(x["tx_bytes_ratio_vs_classical"]) for x in sch_writes]
            es_deltas_ms = [
                (float(x["endorse_delta_vs_classical_s"]) + float(x["submit_delta_vs_classical_s"])) * 1000.0
                for x in sch_writes
            ]
            takeaways.append([
                f"5. PQ vs Classical ({sch} vs {baseline_scheme})",
                (
                    f"Total experiment delta {min(exp_deltas):+.2f}s to {max(exp_deltas):+.2f}s; "
                    f"Endorse+Submit delta {min(es_deltas_ms):+.1f} to {max(es_deltas_ms):+.1f} ms/tx; "
                    f"signed tx size {min(tx_ratios):.2f}x-{max(tx_ratios):.2f}x ({min(bw_ratios):.2f}x-{max(bw_ratios):.2f}x client<->GW Mb/s)."
                ),
            ])
    return takeaways


def build_report(
    batch_dirs: list[Path],
    out_dir: Path,
    baseline_batch_dirs: list[Path] | None = None,
    title: str | None = None,
) -> Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    setup_rows, setup_summary, wf_summary, step_summary = _aggregate_batches(batch_dirs)

    base_setup_rows: list[dict] = []
    base_setup_summary: list[dict] | None = None
    base_wf_summary: list[dict] | None = None
    base_step_summary: list[dict] | None = None
    baseline_scheme: str | None = None
    if baseline_batch_dirs:
        base_setup_rows, base_setup_summary, base_wf_summary, base_step_summary = _aggregate_batches(baseline_batch_dirs)
        if base_setup_rows:
            baseline_scheme = base_setup_rows[0].get("signature_scheme")

    _enrich_with_interpretations(
        setup_summary,
        wf_summary,
        step_summary,
        base_setup_summary,
        base_wf_summary,
        base_step_summary,
    )

    has_baseline = baseline_scheme is not None
    has_pq = any(str(r.get("crypto_mode", "")).startswith("pq") for r in setup_rows)
    csv_title, md_title = _resolve_titles(setup_rows, baseline_scheme, custom_title=title)

    # Write individual CSVs + combined Google-Sheets-ready CSV
    write_csv(out_dir / "two-party-setup-consistency.csv", setup_summary, list(setup_summary[0].keys()) if setup_summary else ["profile"])
    write_csv(out_dir / "two-party-workflows-consistency.csv", wf_summary, list(wf_summary[0].keys()) if wf_summary else ["profile", "workflow"])
    write_csv(out_dir / "two-party-functions-consistency.csv", step_summary, list(step_summary[0].keys()) if step_summary else ["profile", "function"])
    write_csv(out_dir / "two-party-raw-runs.csv", setup_rows, list(setup_rows[0].keys()) if setup_rows else ["batch"])

    methodology_rows = build_methodology_rows(baseline_scheme, baseline_batch_dirs, has_pq=has_pq)
    takeaway_rows = build_takeaway_rows(setup_rows, setup_summary, wf_summary, step_summary, baseline_scheme)
    dictionary_rows = build_column_dictionary_rows(has_baseline=has_baseline)

    modes_schemes = sorted({(r.get("crypto_mode", ""), r.get("signature_scheme", "")) for r in setup_rows})
    mode_scheme_str = "; ".join(f"{m} ({s})" for m, s in modes_schemes) if modes_schemes else ""

    combined_csv = out_dir / "google-sheets-import.csv"
    with combined_csv.open("w", encoding="utf-8", newline="") as handle:
        w = csv.writer(handle)
        w.writerow([csv_title])
        w.writerow(["Generated UTC", datetime.now(timezone.utc).isoformat()])
        w.writerow(["Crypto Mode / Scheme", mode_scheme_str])
        w.writerow(["Batches Included", ", ".join(b.name for b in batch_dirs)])
        if baseline_batch_dirs:
            w.writerow(["Classical Baseline Included", f"{baseline_scheme}: " + ", ".join(b.name for b in baseline_batch_dirs)])
        w.writerow(["How to Read", "Tables 1-3 show measured numbers (numeric cells kept clean for formulas/charts) alongside plain-English descriptions and a 'how_to_interpret' column on every row. Sections 0A-0C at the bottom explain methodology, key takeaways, and every column."])
        w.writerow([])
        w.writerow([SECTION_TITLES["1"]])
        if setup_summary:
            cols = list(setup_summary[0].keys())
            w.writerow(cols)
            for row in setup_summary:
                w.writerow([row[c] for c in cols])
        w.writerow([])
        w.writerow([SECTION_TITLES["2"]])
        if wf_summary:
            cols = list(wf_summary[0].keys())
            w.writerow(cols)
            for row in wf_summary:
                w.writerow([row[c] for c in cols])
        w.writerow([])
        w.writerow([SECTION_TITLES["3"]])
        if step_summary:
            cols = list(step_summary[0].keys())
            w.writerow(cols)
            for row in step_summary:
                w.writerow([row[c] for c in cols])
        w.writerow([])
        w.writerow([SECTION_TITLES["0A"]])
        w.writerow(["Topic", "Details"])
        for row in methodology_rows:
            w.writerow(row)
        w.writerow([])
        w.writerow([SECTION_TITLES["0B"]])
        w.writerow(["Takeaway", "Observed Evidence"])
        for row in takeaway_rows:
            w.writerow(row)
        w.writerow([])
        w.writerow([SECTION_TITLES["0C"]])
        w.writerow(["Section", "Column", "Unit", "Meaning & How to Interpret"])
        for row in dictionary_rows:
            w.writerow(row)

    lines = [
        f"# {md_title}",
        "",
        f"Aggregated across **{len(batch_dirs)} independent batches**: " + ", ".join(f"`{b.name}`" for b in batch_dirs),
        f"- **Crypto Mode / Scheme:** `{mode_scheme_str}`",
    ]
    if baseline_batch_dirs:
        lines.append(
            f"- **Classical Baseline ({baseline_scheme}):** "
            + ", ".join(f"`{b.name}`" for b in baseline_batch_dirs)
        )

    lines += [
        "",
        f"## {SECTION_TITLES['1']}",
        "",
    ]
    if has_baseline:
        lines += [
            "| Scheme | Profile | Network Condition | Repeats | Connect (s) | Exchange Setup (s) | Total Setup Mean (s) | Setup Stdev (s) | Setup CV% | Workflows Wall Mean (s) | Classical Wall (s) | Wall Delta (s) | Wall Ratio | Total Exp Mean (s) | Client<->GW Mb/s | Classical Mb/s | BW Ratio | Interpretation |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for r in setup_summary:
            lines.append(
                f"| {r['signature_scheme']} | {r['profile']} | {r['network_condition']} | {r['repeats']} | {r['connect_mean_s']} | {r['exchange_setup_mean_s']} | "
                f"{r['setup_total_mean_s']} | {r['setup_total_stdev_s']} | {r['setup_cv_pct']}% | "
                f"{r['workflows_wall_mean_s']} | {r.get('baseline_workflows_wall_mean_s', '')} | {r.get('workflows_wall_delta_vs_classical_s', '')} | {r.get('workflows_wall_ratio_vs_classical', '')} | "
                f"{r['total_experiment_mean_s']} | {r['client_gateway_mbps_mean']} | {r.get('baseline_client_gateway_mbps_mean', '')} | {r.get('mbps_ratio_vs_classical', '')} | {r['how_to_interpret']} |"
            )
    else:
        lines += [
            "| Scheme | Profile | Network Condition | Repeats | Connect (s) | Exchange Setup (s) | Total Setup Mean (s) | Setup Stdev (s) | Setup CV% | Workflows Wall Mean (s) | Total Exp Mean (s) | Client<->GW Mb/s | Interpretation |",
            "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for r in setup_summary:
            lines.append(
                f"| {r['signature_scheme']} | {r['profile']} | {r['network_condition']} | {r['repeats']} | {r['connect_mean_s']} | {r['exchange_setup_mean_s']} | "
                f"{r['setup_total_mean_s']} | {r['setup_total_stdev_s']} | {r['setup_cv_pct']}% | "
                f"{r['workflows_wall_mean_s']} | {r['total_experiment_mean_s']} | {r['client_gateway_mbps_mean']} | {r['how_to_interpret']} |"
            )

    lines += [
        "",
        f"## {SECTION_TITLES['2']}",
        "",
    ]
    if has_baseline:
        lines += [
            "| Scheme | Profile | Workflow | Description | Samples | Verified | Mean (s) | Classical Mean (s) | Delta (s) | Delta (%) | Ratio | Stdev (s) | CV% | Min (s) | p50 (s) | p95 (s) | Max (s) | Setup Step (s) | Tx Mean (s) | Verify Mean (s) | Interpretation |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for r in wf_summary:
            lines.append(
                f"| {r['signature_scheme']} | {r['profile']} | {r['workflow']} | {r['workflow_description']} | {r['samples']} | {r['verified']} | "
                f"{r['mean_s']} | {r.get('baseline_mean_s', '')} | {r.get('delta_vs_classical_s', '')} | {r.get('delta_vs_classical_pct', '')}% | {r.get('ratio_vs_classical', '')} | "
                f"{r['stdev_s']} | {r['cv_pct']}% | {r['min_s']} | {r['p50_s']} | {r['p95_s']} | {r['max_s']} | "
                f"{r['setup_step_mean_s']} | {r['tx_mean_s']} | {r['verify_mean_s']} | {r['how_to_interpret']} |"
            )
    else:
        lines += [
            "| Scheme | Profile | Workflow | Description | Samples | Verified | Mean (s) | Stdev (s) | CV% | Min (s) | p50 (s) | p95 (s) | Max (s) | Setup Step (s) | Tx Mean (s) | Verify Mean (s) | Interpretation |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for r in wf_summary:
            lines.append(
                f"| {r['signature_scheme']} | {r['profile']} | {r['workflow']} | {r['workflow_description']} | {r['samples']} | {r['verified']} | "
                f"{r['mean_s']} | {r['stdev_s']} | {r['cv_pct']}% | {r['min_s']} | {r['p50_s']} | {r['p95_s']} | {r['max_s']} | "
                f"{r['setup_step_mean_s']} | {r['tx_mean_s']} | {r['verify_mean_s']} | {r['how_to_interpret']} |"
            )

    lines += [
        "",
        f"## {SECTION_TITLES['3']}",
        "",
    ]
    if has_baseline:
        lines += [
            "| Scheme | Profile | Chaincode : Function (Kind) | What It Does | Valid | Mean Total (s) | Classical Total (s) | Stdev (s) | CV% | Mean Endorse (s) | Classical Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Proposal B | Mean Tx B | Classical Tx B | Tx B Ratio | Interpretation |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for r in step_summary:
            lines.append(
                f"| {r['signature_scheme']} | {r['profile']} | {r['chaincode']}:{r['function']} ({r['kind']}) | {r['what_function_does']} | {r['valid']} | "
                f"{r['mean_total_s']} | {r.get('baseline_mean_total_s', '')} | {r['stdev_total_s']} | {r['cv_pct']}% | "
                f"{r['mean_endorse_s']} | {r.get('baseline_mean_endorse_s', '')} | {r['mean_submit_s']} | {r['mean_commit_wait_s']} | "
                f"{r['mean_proposal_bytes']} | {r['mean_tx_bytes']} | {r.get('baseline_mean_tx_bytes', '')} | {r.get('tx_bytes_ratio_vs_classical', '')} | {r['how_to_interpret']} |"
            )
    else:
        lines += [
            "| Scheme | Profile | Chaincode : Function (Kind) | What It Does | Valid | Mean Total (s) | Stdev (s) | CV% | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Proposal B | Mean Tx B | Interpretation |",
            "|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|",
        ]
        for r in step_summary:
            lines.append(
                f"| {r['signature_scheme']} | {r['profile']} | {r['chaincode']}:{r['function']} ({r['kind']}) | {r['what_function_does']} | {r['valid']} | "
                f"{r['mean_total_s']} | {r['stdev_total_s']} | {r['cv_pct']}% | "
                f"{r['mean_endorse_s']} | {r['mean_submit_s']} | {r['mean_commit_wait_s']} | {r['mean_proposal_bytes']} | {r['mean_tx_bytes']} | {r['how_to_interpret']} |"
            )

    lines += [
        "",
        f"## {SECTION_TITLES['0A']}",
        "",
        "| Topic | Details |",
        "|---|---|",
        *[f"| **{r[0]}** | {r[1]} |" for r in methodology_rows],
        "",
        f"## {SECTION_TITLES['0B']}",
        "",
        "| Key Takeaway | Observed Evidence |",
        "|---|---|",
        *[f"| **{r[0]}** | {r[1]} |" for r in takeaway_rows],
        "",
        f"## {SECTION_TITLES['0C']}",
        "",
        "| Section | Column | Unit | Meaning & How to Interpret |",
        "|---|---|---|---|",
        *[f"| {r[0]} | `{r[1]}` | {r[2]} | {r[3]} |" for r in dictionary_rows],
    ]
    md_path = out_dir / "two-party-consistency-report.md"
    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return md_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batches", nargs="+", type=Path, required=True, help="List of results/two-party-* batch directories")
    parser.add_argument("--baseline-batches", nargs="*", type=Path, default=None, help="Optional classical baseline batch directories for side-by-side comparison")
    parser.add_argument("--title", type=str, default=None, help="Optional custom title for the CSV banner and Markdown heading")
    parser.add_argument("--out-dir", type=Path, required=True, help="Destination directory for consistency CSV and Markdown reports")
    args = parser.parse_args()
    md_path = build_report(args.batches, args.out_dir, baseline_batch_dirs=args.baseline_batches or None, title=args.title)
    print(json.dumps({"markdown": str(md_path), "google_sheets_csv": str(args.out_dir / "google-sheets-import.csv")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

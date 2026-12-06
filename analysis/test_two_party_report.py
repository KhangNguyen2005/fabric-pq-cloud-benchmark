#!/usr/bin/env python3
"""Tests for 2-party consistency and PQ-vs-classical comparison reports."""
from __future__ import annotations

import csv
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import two_party_report as tpr


def _write_synthetic_batch(
    batch_dir: Path,
    crypto_mode: str,
    scheme: str,
    wall_s: float,
    wf_mean_s: float,
    tx_bytes: int,
    endorse_s: float,
) -> None:
    for profile in ("unshaped", "HB-HL"):
        pdir = batch_dir / profile
        pdir.mkdir(parents=True, exist_ok=True)
        add_rtt = 0.2 if profile == "HB-HL" else 0.0
        summary = {
            "run_id": f"{batch_dir.name}-{profile}",
            "mode": "two-party",
            "parties": 2,
            "rounds_per_workflow": 2,
            "crypto_mode": crypto_mode,
            "signature_scheme": scheme,
            "network_profile": profile,
            "setup_connect_seconds": 0.06,
            "setup_exchange_seconds": 6.20 + add_rtt,
            "setup_total_seconds": 6.26 + add_rtt,
            "workload_wall_seconds": wall_s + add_rtt * 5,
            "total_experiment_seconds": 6.26 + wall_s + add_rtt * 6,
            "client_gateway_mbps": 0.055 if scheme == "ecdsa-p256" else 0.145,
        }
        (pdir / "two-party-summary.json").write_text(json.dumps(summary), encoding="utf-8")

        wfs = [
            {
                "workflow": "payment",
                "round": r,
                "total_seconds": wf_mean_s + add_rtt,
                "setup_seconds": 0.0,
                "tx_seconds": wf_mean_s - 0.005 + add_rtt * 0.5,
                "verify_seconds": 0.005 + add_rtt * 0.5,
                "tx_count": 1,
                "valid_tx_count": 1,
                "verified": True,
            }
            for r in (1, 2)
        ]
        (pdir / "workflows.jsonl").write_text("\n".join(json.dumps(x) for x in wfs) + "\n", encoding="utf-8")

        steps = [
            {
                "phase": "workload",
                "workflow": "payment",
                "round": r,
                "actor": "User1",
                "chaincode": "paymentexchange",
                "function": "Pay",
                "kind": "tx",
                "endorse_seconds": endorse_s + add_rtt * 0.5,
                "submit_seconds": 0.003 + add_rtt * 0.5,
                "commit_seconds": 2.035,
                "total_seconds": endorse_s + 2.038 + add_rtt,
                "proposal_bytes": 1270 if scheme == "ecdsa-p256" else 4200,
                "tx_bytes": tx_bytes,
                "successful": True,
            }
            for r in (1, 2)
        ] + [
            {
                "phase": "workload",
                "workflow": "payment",
                "round": r,
                "actor": "User1",
                "chaincode": "paymentexchange",
                "function": "Receipt",
                "kind": "query",
                "total_seconds": 0.005 + add_rtt * 0.5,
                "successful": True,
            }
            for r in (1, 2)
        ]
        (pdir / "steps.jsonl").write_text("\n".join(json.dumps(x) for x in steps) + "\n", encoding="utf-8")


class TwoPartyReportTests(unittest.TestCase):
    def _assert_no_formula_traps(self, csv_path: Path) -> list[list[str]]:
        with csv_path.open("r", encoding="utf-8", newline="") as handle:
            rows = list(csv.reader(handle))
        for r_idx, row in enumerate(rows, start=1):
            for c_idx, cell in enumerate(row, start=1):
                if cell and cell[0] in ("=", "+", "@"):
                    self.fail(f"Formula-parsing trap in {csv_path.name} row {r_idx} col {c_idx}: {cell!r}")
        return rows

    def test_pq_vs_classical_comparison_layout_and_math(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            c1, c2 = root / "classical-1", root / "classical-2"
            p1, p2 = root / "mldsa44-1", root / "mldsa44-2"
            f1 = root / "falcon512-1"
            for b in (c1, c2):
                _write_synthetic_batch(b, "baseline-classical", "ecdsa-p256", 45.0, 2.06, 5200, 0.018)
            for b in (p1, p2):
                _write_synthetic_batch(b, "pq-unaggregated", "mldsa44", 45.4, 2.09, 15600, 0.048)
            _write_synthetic_batch(f1, "pq-unaggregated", "falcon512", 45.2, 2.075, 10400, 0.030)

            out = root / "report"
            md_path = tpr.build_report([p1, p2, f1], out, baseline_batch_dirs=[c1, c2])
            md_text = md_path.read_text(encoding="utf-8")

            for csv_name in (
                "google-sheets-import.csv",
                "two-party-setup-consistency.csv",
                "two-party-workflows-consistency.csv",
                "two-party-functions-consistency.csv",
                "two-party-raw-runs.csv",
            ):
                self._assert_no_formula_traps(out / csv_name)

            sheets_text = (out / "google-sheets-import.csv").read_text(encoding="utf-8")
            for section in tpr.SECTION_TITLES.values():
                self.assertIn(section, sheets_text)
                self.assertIn(f"## {section}", md_text)

            with (out / "two-party-functions-consistency.csv").open("r", encoding="utf-8", newline="") as handle:
                func_rows = list(csv.DictReader(handle))
            mldsa_pay = next(r for r in func_rows if r["signature_scheme"] == "mldsa44" and r["profile"] == "unshaped" and r["function"] == "Pay")
            self.assertEqual(mldsa_pay["mean_tx_bytes"], "15600")
            self.assertEqual(mldsa_pay["baseline_mean_tx_bytes"], "5200")
            self.assertEqual(mldsa_pay["tx_bytes_delta_vs_classical"], "10400")
            self.assertEqual(mldsa_pay["tx_bytes_ratio_vs_classical"], "3.00")
            self.assertIn("3.00x", mldsa_pay["how_to_interpret"])

            self.assertIn("Classical Baseline (ecdsa-p256)", md_text)
            self.assertIn("mldsa44", md_text)
            self.assertIn("falcon512", md_text)
            self.assertIn("Fabric v3.1.5 + liboqs (commit 4c59d41a5)", md_text)

    def test_falcon512_title_and_methodology_scope(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            c1 = root / "classical-1"
            f1 = root / "falcon512-1"
            _write_synthetic_batch(c1, "baseline-classical", "ecdsa-p256", 45.0, 2.06, 5200, 0.018)
            _write_synthetic_batch(f1, "pq-unaggregated", "falcon512", 45.2, 2.075, 8300, 0.020)

            out_standalone = root / "falcon-standalone"
            md_standalone = tpr.build_report([f1], out_standalone)
            self.assertEqual(
                md_standalone.read_text(encoding="utf-8").splitlines()[0],
                "# 2-Party Sequential Timing Consistency Report: Falcon-512 (Post-Quantum via liboqs)",
            )
            rows_standalone = self._assert_no_formula_traps(out_standalone / "google-sheets-import.csv")
            self.assertEqual(
                rows_standalone[0][0],
                "2-Party Sequential Benchmark: Falcon-512 (Post-Quantum via liboqs)",
            )
            for section in tpr.SECTION_TITLES.values():
                self.assertIn(section, (out_standalone / "google-sheets-import.csv").read_text(encoding="utf-8"))

            out = root / "falcon-report"
            md_path = tpr.build_report([f1], out, baseline_batch_dirs=[c1])
            md_lines = md_path.read_text(encoding="utf-8").splitlines()
            self.assertEqual(
                md_lines[0],
                "# 2-Party Sequential Timing Consistency Report: Falcon-512 (Post-Quantum via liboqs) vs Classical ECDSA-P256",
            )
            rows = self._assert_no_formula_traps(out / "google-sheets-import.csv")
            self.assertEqual(
                rows[0][0],
                "2-Party Sequential Benchmark: Falcon-512 (Post-Quantum via liboqs) vs Classical ECDSA-P256",
            )
            sheets_text = (out / "google-sheets-import.csv").read_text(encoding="utf-8")
            self.assertIn("Fabric v3.1.5 + liboqs (commit 4c59d41a5) for PQ runs alongside the Fabric v2.5 classical baseline", sheets_text)

            out_custom = root / "custom-title"
            md_custom = tpr.build_report([f1], out_custom, baseline_batch_dirs=[c1], title="Custom Falcon Title")
            self.assertEqual(md_custom.read_text(encoding="utf-8").splitlines()[0], "# Custom Falcon Title")
            rows_custom = self._assert_no_formula_traps(out_custom / "google-sheets-import.csv")
            self.assertEqual(rows_custom[0][0], "Custom Falcon Title")


if __name__ == "__main__":
    unittest.main()

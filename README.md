# Hyperledger Fabric Post-Quantum & Fair-Exchange Cloud Benchmark

Standalone benchmark suite, cloud orchestration scripts, analysis tooling, and curated experimental results for evaluating **post-quantum (PQ) signatures** (`Falcon-512` via `liboqs`, `ML-DSA`) and **classical ECDSA-P256** on Hyperledger Fabric across asset-transfer, direct payment, PayWord micropayment channels, and fair-exchange (HTLC & DvP) smart-contract workloads under `tc netem` WAN shaping.

---

## Repository Contents

### Cloud Automation & Sizing
- [`cloud/cloud-bootstrap.sh`](cloud/cloud-bootstrap.sh) — Bootstraps an Ubuntu 22.04/24.04 cloud VM (Docker, Go, Node.js, `iproute2`/`iperf3`, repos, `crypto-dev`, `fabric-benchmark-nettools:local`).
- [`cloud/run-two-party.sh`](cloud/run-two-party.sh) — Runs the 2-party sequential timing benchmark (`-mode two-party`) across network profiles (`unshaped`, `HB-LL`, `LB-LL`, `HB-HL`, `LB-HL`) with automatic `liboqs` detection and `tc netem` cleanup.
- [`cloud/run-small-cloud.sh`](cloud/run-small-cloud.sh) — Small VM sanity suite (`experiments/cloud-small.json`: 4 vCPU, 8–16 GiB RAM).
- [`cloud/run-large-cloud.sh`](cloud/run-large-cloud.sh) — Large-scale benchmark & capacity sweep runner (`experiments/cloud-large.json`, `experiments/capacity.json`, sanitized results archive).
- [`cloud/CLOUD_RESEARCH.md`](cloud/CLOUD_RESEARCH.md) — Cloud provider sizing, cost estimates, topologies, and `tc netem` safety notes.

### Benchmark Driver, Workloads & Analysis
- [`cmd/pilot/`](cmd/pilot/) — Go Fabric Gateway driver (`smoke`, `pilot`, `scale`, `two-party` modes; classical ECDSA/Ed25519 + PQ ML-DSA/Falcon/SLH-DSA support).
- [`analysis/two_party_report.py`](analysis/two_party_report.py) — Aggregates multi-repeat 2-party runs into Google-Sheets-ready CSV (`google-sheets-import.csv`) and Markdown reports.
- [`analysis/network_profile.py`](analysis/network_profile.py) — Symmetric port-filtered `tc netem` + `iperf3` shaping inside `crypto-dev` and `peer0.org1.example.com`.
- [`analysis/`](analysis/) — Reconciliation (`reconcile.py`), suite planning (`full_suite.py`), capacity bisection (`run_capacity.py`), unified HTML/CSV reporting (`report_page.py`), and unit tests.
- [`scripts/`](scripts/) — User provisioning (`extend-users.sh` with PQ `PublicKeyAlgorithm` support), nettools image (`network-tools.Dockerfile`), and pilot runners.
- [`microbench/`](microbench/) — Standalone cryptographic microbenchmarks (`compare_crypto.py`, `run_microbench.py`).
- [`workloads/`](workloads/) & [`experiments/`](experiments/) — Caliper workload callbacks and JSON suite configs.
- Guides: [`CAPACITY.md`](CAPACITY.md), [`DEMO_DAY.md`](DEMO_DAY.md), [`USER_COMPARISON.md`](USER_COMPARISON.md).

---

## Curated Benchmark Results

### 1. Falcon-512 (liboqs PQ) 2-Party Sequential Benchmark
- **Report:** [`results/two-party-pq-falcon512-consistency-20261205T011200/two-party-consistency-report.md`](results/two-party-pq-falcon512-consistency-20261205T011200/two-party-consistency-report.md)
- **Google Sheets CSV:** [`results/two-party-pq-falcon512-consistency-20261205T011200/google-sheets-import.csv`](results/two-party-pq-falcon512-consistency-20261205T011200/google-sheets-import.csv)
- **Raw batches (3 repeats × 5 profiles × 2 rounds × 5 workflows = 150/150 verified, 0 MVCC conflicts):**
  - [`results/two-party-pq-falcon512-20261204T231905-r1`](results/two-party-pq-falcon512-20261204T231905-r1)
  - [`results/two-party-pq-falcon512-20261204T232437-r2`](results/two-party-pq-falcon512-20261204T232437-r2)
  - [`results/two-party-pq-falcon512-20261204T233004-r3`](results/two-party-pq-falcon512-20261204T233004-r3)

| Profile | Network Condition | Repeats | Total Setup Mean (s) | Setup CV% | Workflows Wall Mean (s) | Total Exp Mean (s) | Client<->GW (Mb/s) |
|---|---|---:|---:|---:|---:|---:|---:|
| `unshaped` | No tc shaping (~0.3 ms local Docker bridge) | 3 | 6.2731 | 0.28% | 45.2723 | 51.7698 | 0.0954 |
| `HB-LL` | 1 Gbps, 1 ms 1-way (+2 ms RTT) | 3 | 6.3046 | 0.19% | 45.3211 | 51.8221 | 0.0955 |
| `LB-LL` | 10 Mbps, 1 ms 1-way (+2 ms RTT) | 3 | 6.3947 | 0.48% | 45.8949 | 52.4519 | 0.0943 |
| `HB-HL` | 1 Gbps, 50 ms 1-way (+100 ms RTT) | 3 | 7.8015 | 0.08% | 51.1308 | 59.4003 | 0.0846 |
| `LB-HL` | 10 Mbps, 50 ms 1-way (+100 ms RTT) | 3 | 7.8573 | 0.28% | 51.5075 | 59.9151 | 0.0840 |

*Observed transaction envelope size (`falcon512`, `pq-unaggregated`): `6,200–8,868 B` across smart-contract write calls; `CommitWait` averages `2.036s` (~98.9% of a `2.060s` low-latency write tx).*

### 2. Classical ECDSA-P256 2-Party Baseline
- **Report:** [`results/two-party-consistency-20261203T012129/two-party-consistency-report.md`](results/two-party-consistency-20261203T012129/two-party-consistency-report.md)
- **Google Sheets CSV:** [`results/two-party-consistency-20261203T012129/google-sheets-import.csv`](results/two-party-consistency-20261203T012129/google-sheets-import.csv)
- **Raw batches (3 repeats × 5 profiles × 2 rounds × 5 workflows = 150/150 verified, 0 MVCC conflicts):**
  - [`results/two-party-20261203T012137`](results/two-party-20261203T012137)
  - [`results/two-party-20261203T012716`](results/two-party-20261203T012716)
  - [`results/two-party-20261203T013249`](results/two-party-20261203T013249)

| Profile | Network Condition | Repeats | Total Setup Mean (s) | Setup CV% | Workflows Wall Mean (s) | Total Exp Mean (s) | Client<->GW (Mb/s) |
|---|---|---:|---:|---:|---:|---:|---:|
| `unshaped` | No tc shaping (~0.3 ms local Docker bridge) | 3 | 6.3406 | 0.53% | 45.3638 | 51.8151 | 0.0549 |
| `HB-LL` | 1 Gbps, 1 ms 1-way (+2 ms RTT) | 3 | 6.3231 | 0.10% | 45.4330 | 51.8553 | 0.0548 |
| `LB-LL` | 10 Mbps, 1 ms 1-way (+2 ms RTT) | 3 | 6.4154 | 0.09% | 45.6853 | 52.2051 | 0.0545 |
| `HB-HL` | 1 Gbps, 50 ms 1-way (+100 ms RTT) | 3 | 7.8058 | 0.18% | 51.2477 | 59.4362 | 0.0486 |
| `LB-HL` | 10 Mbps, 50 ms 1-way (+100 ms RTT) | 3 | 7.8909 | 0.25% | 51.4597 | 59.7553 | 0.0484 |

*Observed transaction envelope size (`ecdsa-p256`, `baseline-classical`): `4,127–5,756 B` across smart-contract write calls.*

### 3. Small Cloud Sanity Run (`cloud-small-20261203T005132`)
- **Report HTML:** [`results/cloud-small-20261203T005132/report.html`](results/cloud-small-20261203T005132/report.html)
- **Unified Summary:** [`results/cloud-small-20261203T005132/unified-report.md`](results/cloud-small-20261203T005132/unified-report.md) / [`unified-report.csv`](results/cloud-small-20261203T005132/unified-report.csv)

| Architecture | Application | Profile | Users | Status | Valid TPS | Latency p95 (s) | Client<->GW (Mb/s) | Avg Block (B) |
|---|---|---|---:|---|---:|---:|---:|---:|
| `baseline-classical` | `asset-transfer` | `HB-LL` | 5 | `PASS` | 0.9000 | 2.0852 | 0.0933 | 11,840 |
| `baseline-classical` | `asset-transfer` | `LB-HL` | 5 | `PASS` | 0.9500 | 2.2751 | 0.0934 | 11,839.875 |
| `baseline-classical` | `payment` | `HB-LL` | 5 | `INCOMPLETE` | 0.7000 | 2.1141 | 0.1068 | 12,475.556 |
| `baseline-classical` | `payment` | `LB-HL` | 5 | `INCOMPLETE` | 0.7000 | 2.3769 | 0.1068 | 13,259.875 |
| `baseline-classical` | `fair-exchange` | `HB-LL` | 5 | `INCOMPLETE` | 0.8000 | 2.0672 | 0.1481 | 15,806.5 |
| `baseline-classical` | `fair-exchange` | `LB-HL` | 5 | `INCOMPLETE` | 0.7500 | 3.1088 | 0.1473 | 15,807.5 |

---

## How to Retest on Your Own Machine

### Prerequisites & Sibling Repository Layout

These instructions target **Ubuntu 22.04/24.04** (native Linux cloud VM or WSL2 Ubuntu) with Docker Engine/Desktop, Go `>= 1.25`, Python 3, Node.js, `cmake`, `gcc`/`build-essential`, `pkg-config`, `jq`, `iproute2`, and `curl`.

Keep the four repositories as siblings under a single `<WORK_DIR>/repos/` directory (e.g., `/opt/modern-cryptography/repos/`):

```text
<WORK_DIR>/repos/
├── fabric-samples/             # branch: khang/benchmark-study (test-network, payment-exchange, benchmarks/exchange)
├── fabric-project/             # branch: codex/ml-dsa-bccsp or khang/benchmark-study (PQ + liboqs peer/orderer/cryptogen)
├── fabric-lib-go/              # branch: khang/benchmark-study (referenced via ../fabric-lib-go in go.mod)
└── fabric-pq-cloud-benchmark/  # branch: main (this repo)
```

- **Related repositories:** [`KhangNguyen2005/fabric-samples`](https://github.com/KhangNguyen2005/fabric-samples), [`KhangNguyen2005/fabric-project`](https://github.com/KhangNguyen2005/fabric-project), [`KhangNguyen2005/fabric-lib-go`](https://github.com/KhangNguyen2005/fabric-lib-go).
- **Execution path note:** Offline tests (`unittest`, `go test`) run directly inside `fabric-pq-cloud-benchmark/`. Live benchmark scripts in [`cloud/`](cloud/) resolve `../../test-network` relative to `fabric-samples/benchmarks/exchange/` and run `./pilot` inside the `crypto-dev` container (which mounts `<WORK_DIR>:/workspace` with `WORKDIR /workspace/repos/fabric-samples`). Run live Docker benchmarks from `<WORK_DIR>/repos/fabric-samples/benchmarks/exchange/` (syncing files from this repo if testing local edits).

### Step 1 — Bootstrap VM / Docker / `nettools` & Run Offline Checks

On a fresh Ubuntu cloud VM, run [`cloud/cloud-bootstrap.sh`](cloud/cloud-bootstrap.sh) (clones the sibling repos on `khang/benchmark-study`, installs dependencies, builds `modern-cryptography-dev:go1.26.10` + `fabric-benchmark-nettools:local`, starts `crypto-dev`, and writes `cloud/cloud-env.json`):

```bash
bash cloud/cloud-bootstrap.sh --work-dir /opt/modern-cryptography --branch khang/benchmark-study
```

If Docker, Go, Node.js, and the sibling repos are already installed (e.g., WSL2 Ubuntu), pass `--skip-packages --skip-fabric-install` or build only the `tc`/`iperf3` sidecar image:

```bash
docker build -t fabric-benchmark-nettools:local -f scripts/network-tools.Dockerfile scripts
```

Verify offline unit tests inside `fabric-pq-cloud-benchmark`:

```bash
python3 -B -m unittest discover -s analysis -v
CGO_ENABLED=0 go test -count=1 ./...
```

Validate the 2-party runner plan without touching Docker or the ledger (from `fabric-samples/benchmarks/exchange`):

```bash
bash cloud/run-two-party.sh --dry-run \
  --rounds 2 --app all --profiles "unshaped HB-LL LB-LL HB-HL LB-HL" \
  --crypto-mode pq-unaggregated --signature-scheme falcon512
```

### Step 2 — Build PQ + `liboqs` Fabric Binaries, Images & `crypto-dev` Falcon Support

From `<WORK_DIR>/repos/fabric-project` (checked out to `4c59d41a5` or `khang/benchmark-study` / `codex/ml-dsa-bccsp`, see [`Makefile`](https://github.com/KhangNguyen2005/fabric-project/blob/khang/benchmark-study/Makefile) and [`docs/source/falcon_signatures.md`](https://github.com/KhangNguyen2005/fabric-project/blob/khang/benchmark-study/docs/source/falcon_signatures.md)):

```bash
# Build native PQ + liboqs binaries (cryptogen, peer, orderer, configtxgen, etc.) into build/bin
make native-pq
make test-pq

# Build PQ + liboqs Docker images (peer, orderer, tools) and tag them :latest
make docker-pq
make docker-tag-latest
```

Install the rebuilt `build/bin/*` executables into `<WORK_DIR>/repos/fabric-samples/bin/` (back up stock `bin/` first if desired) so `test-network` and [`scripts/extend-users.sh`](scripts/extend-users.sh) use the PQ + `liboqs` `cryptogen`.

For **Falcon-512** (`falcon-512`), also install the pinned static `liboqs` library inside `crypto-dev` so `pilot` can compile with `CGO_ENABLED=1` and `-tags liboqs`:

```bash
docker exec crypto-dev bash -c '
  apt-get update && apt-get install -y --no-install-recommends cmake build-essential pkg-config
  bash /workspace/repos/fabric-project/scripts/build-liboqs.sh /usr/local
'
```

*(Note: [`cloud/run-two-party.sh`](cloud/run-two-party.sh) automatically checks `PKG_CONFIG_PATH=/usr/local/lib/pkgconfig pkg-config --exists liboqs` inside `crypto-dev` and builds `./pilot` with `CGO_ENABLED=1 ... go build -tags liboqs`.)*

### Step 3 — Start `test-network`, Deploy Chaincodes & Initialize

From `<WORK_DIR>/repos/fabric-samples/test-network`:

```bash
./network.sh down
./network.sh up createChannel -c mychannel
./network.sh deployCC -c mychannel -ccn basic \
  -ccp ../asset-transfer-basic/chaincode-go -ccl go \
  -ccep "AND('Org1MSP.peer','Org2MSP.peer')"
bash ../payment-exchange/deploy.sh mychannel
bash ../payment-exchange/smoke.sh --initialize
```

Ensure `crypto-dev` is running and connected to the `fabric_test` Docker network:

```bash
docker start crypto-dev
docker network connect fabric_test crypto-dev || true
```

### Step 4 — Provision PQ Users & Run Benchmarks

From `<WORK_DIR>/repos/fabric-samples/benchmarks/exchange`, provision isolated 2-party PQ identities under `<WORK_DIR>` (mounted at `/workspace` inside `crypto-dev`) using [`scripts/extend-users.sh`](scripts/extend-users.sh):

```bash
# Falcon-512 (use --algorithm mldsa44 for ML-DSA-44)
bash scripts/extend-users.sh --count 2 --algorithm falcon-512 --output /opt/modern-cryptography/pq-users-falcon512
```

Run **3 repeats** of the 2-party sequential benchmark (`-app all`, `--rounds 2`, all 5 `tc netem` profiles) via [`cloud/run-two-party.sh`](cloud/run-two-party.sh):

```bash
for r in r1 r2 r3; do
  bash cloud/run-two-party.sh \
    --rounds 2 \
    --app all \
    --profiles "unshaped HB-LL LB-LL HB-HL LB-HL" \
    --crypto-mode pq-unaggregated \
    --signature-scheme falcon512 \
    --users /workspace/pq-users-falcon512/peerOrganizations/org1.example.com/users \
    --batch-id "two-party-pq-falcon512-$(date -u +%Y%m%dT%H%M%S)-${r}"
done
```

Alternatively, run the multi-user small or large cloud suites (see [`cloud/CLOUD_RESEARCH.md`](cloud/CLOUD_RESEARCH.md)):

```bash
# Small cloud sanity suite (reuses running network when --skip-network-up is passed)
bash cloud/run-small-cloud.sh --skip-network-up

# Large cloud matrix + capacity bisection
bash cloud/run-large-cloud.sh --cryptogen-algo mldsa44 --signature-scheme mldsa44 --with-capacity --skip-network-setup
```

After any shaped run completes, verify `tc` shaping is cleared back to `noqueue` on both `crypto-dev` and `peer0.org1.example.com`:

```bash
docker run --rm --network container:crypto-dev --entrypoint tc fabric-benchmark-nettools:local qdisc show
docker run --rm --network container:peer0.org1.example.com --entrypoint tc fabric-benchmark-nettools:local qdisc show
```

### Step 5 — Aggregate 3 Repeats into Google-Sheets CSV & Markdown Report

From `<WORK_DIR>/repos/fabric-samples/benchmarks/exchange`, aggregate the 3 repeats with [`analysis/two_party_report.py`](analysis/two_party_report.py):

```bash
python3 -B analysis/two_party_report.py \
  --batches results/two-party-pq-falcon512-*-r1 results/two-party-pq-falcon512-*-r2 results/two-party-pq-falcon512-*-r3 \
  --out-dir results/two-party-pq-falcon512-consistency
```

This generates `google-sheets-import.csv`, `two-party-consistency-report.md`, and the split `two-party-{setup,workflows,functions}-consistency.csv` and `two-party-raw-runs.csv` files. Pass `--baseline-batches <classical_r1> <classical_r2> <classical_r3>` if you want side-by-side PQ-vs-classical comparison columns.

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

## Reproduction & Related Repositories

- **Fabric network & chaincodes:** [`KhangNguyen2005/fabric-samples`](https://github.com/KhangNguyen2005/fabric-samples) (source of `test-network`, `payment-exchange` chaincode, and original `benchmarks/exchange` workspace)
- **PQ-enabled Hyperledger Fabric peer/orderer/cryptogen (`v3.1.5 + liboqs`):** [`KhangNguyen2005/fabric-project`](https://github.com/KhangNguyen2005/fabric-project)
- **PQ BCCSP & microbenchmark Go library:** [`KhangNguyen2005/fabric-lib-go`](https://github.com/KhangNguyen2005/fabric-lib-go)

### Running Offline Checks

```bash
# Python analysis & report test suite
python3 -B -m unittest discover -s analysis -v

# Go driver tests (expects sibling ../fabric-lib-go checkout next to this repo)
CGO_ENABLED=0 go test -count=1 ./...
```

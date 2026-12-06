# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=unshaped, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.067s`
- **PaymentExchange Register + Fund Setup:** `6.268s`
- **Total Setup Time:** `6.335s`
- **All Smart Contract Workflows Wall Time:** `45.484s`
- **Total End-to-End Experiment Time:** `51.971s`
- **Client<->Gateway Bandwidth:** `0.0548 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.108 | 4.092 | 4.092 | 4.123 | 4.123 |
| channel | 2/2 | 6.191 | 6.188 | 6.188 | 6.194 | 6.194 |
| fair-exchange-dvp | 2/2 | 6.241 | 6.182 | 6.182 | 6.300 | 6.300 |
| fair-exchange-htlc | 2/2 | 4.118 | 4.117 | 4.117 | 4.119 | 4.119 |
| payment | 2/2 | 2.077 | 2.052 | 2.052 | 2.103 | 2.103 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0527 | 0.0086 | 0.0057 | 2.0383 | 4276 |
| basic:ReadAsset (query) | 2/2 | 0.0034 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0392 | 0.0079 | 0.0027 | 2.0286 | 4276 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0655 | 0.0142 | 0.0018 | 2.0495 | 5256 |
| paymentexchange:Asset (query) | 2/2 | 0.0038 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0043 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0550 | 0.0114 | 0.0080 | 2.0355 | 5568 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0487 | 0.0158 | 0.0021 | 2.0308 | 5478 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0541 | 0.0165 | 0.0020 | 2.0356 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0687 | 0.0086 | 0.0019 | 2.0582 | 4508 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0603 | 0.0159 | 0.0020 | 2.0423 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.0044 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0719 | 0.0149 | 0.0020 | 2.0550 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0905 | 0.0169 | 0.0029 | 2.0707 | 5132 |
| paymentexchange:Pay (tx) | 2/2 | 2.0691 | 0.0284 | 0.0048 | 2.0358 | 5288 |
| paymentexchange:Receipt (query) | 2/2 | 0.0045 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0690 | 0.0113 | 0.0032 | 2.0533 | 4128 |
| paymentexchange:Swap (query) | 2/2 | 0.0051 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0040 | 0.0000 | 0.0000 | 0.0000 | 0 |

# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=unshaped, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.064s`
- **PaymentExchange Register + Fund Setup:** `6.228s`
- **Total Setup Time:** `6.292s`
- **All Smart Contract Workflows Wall Time:** `45.203s`
- **Total End-to-End Experiment Time:** `51.851s`
- **Client<->Gateway Bandwidth:** `0.0955 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.102 | 4.096 | 4.096 | 4.108 | 4.108 |
| channel | 2/2 | 6.167 | 6.140 | 6.140 | 6.193 | 6.193 |
| fair-exchange-dvp | 2/2 | 6.148 | 6.120 | 6.120 | 6.175 | 6.175 |
| fair-exchange-htlc | 2/2 | 4.106 | 4.104 | 4.104 | 4.107 | 4.107 |
| payment | 2/2 | 2.071 | 2.060 | 2.060 | 2.082 | 2.082 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0457 | 0.0086 | 0.0022 | 2.0347 | 7456 |
| basic:ReadAsset (query) | 2/2 | 0.0038 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0440 | 0.0064 | 0.0025 | 2.0350 | 7455 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0477 | 0.0159 | 0.0030 | 2.0287 | 8386 |
| paymentexchange:Asset (query) | 2/2 | 0.0038 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0050 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0614 | 0.0139 | 0.0019 | 2.0454 | 8682 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0539 | 0.0120 | 0.0019 | 2.0399 | 8638 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0568 | 0.0170 | 0.0020 | 2.0377 | 8868 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0381 | 0.0079 | 0.0019 | 2.0282 | 7650 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0432 | 0.0119 | 0.0017 | 2.0295 | 8071 |
| paymentexchange:Offer (query) | 2/2 | 0.0055 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0381 | 0.0107 | 0.0019 | 2.0254 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0459 | 0.0123 | 0.0019 | 2.0316 | 8262 |
| paymentexchange:Pay (tx) | 2/2 | 2.0591 | 0.0255 | 0.0020 | 2.0312 | 8310 |
| paymentexchange:Receipt (query) | 2/2 | 0.0069 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0483 | 0.0112 | 0.0022 | 2.0335 | 6203 |
| paymentexchange:Swap (query) | 2/2 | 0.0041 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0048 | 0.0000 | 0.0000 | 0.0000 | 0 |

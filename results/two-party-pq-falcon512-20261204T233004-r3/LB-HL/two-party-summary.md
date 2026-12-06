# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=LB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.071s`
- **PaymentExchange Register + Fund Setup:** `7.812s`
- **Total Setup Time:** `7.883s`
- **All Smart Contract Workflows Wall Time:** `51.368s`
- **Total End-to-End Experiment Time:** `59.918s`
- **Client<->Gateway Bandwidth:** `0.0842 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.618 | 4.613 | 4.613 | 4.622 | 4.622 |
| channel | 2/2 | 6.941 | 6.928 | 6.928 | 6.953 | 6.953 |
| fair-exchange-dvp | 2/2 | 7.049 | 7.043 | 7.043 | 7.056 | 7.056 |
| fair-exchange-htlc | 2/2 | 4.687 | 4.671 | 4.671 | 4.703 | 4.703 |
| payment | 2/2 | 2.383 | 2.381 | 2.381 | 2.385 | 2.385 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2499 | 0.1158 | 0.1098 | 2.0240 | 7444 |
| basic:ReadAsset (query) | 2/2 | 0.1064 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2562 | 0.1168 | 0.1093 | 2.0300 | 7442 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2822 | 0.1313 | 0.1104 | 2.0403 | 8380 |
| paymentexchange:Asset (query) | 2/2 | 0.1118 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1109 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2812 | 0.1314 | 0.1116 | 2.0380 | 8682 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2696 | 0.1228 | 0.1100 | 2.0366 | 8626 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2795 | 0.1349 | 0.1132 | 2.0309 | 8868 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2594 | 0.1231 | 0.1102 | 2.0261 | 7643 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2963 | 0.1331 | 0.1105 | 2.0525 | 8070 |
| paymentexchange:Offer (query) | 2/2 | 0.1108 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2599 | 0.1264 | 0.1111 | 2.0222 | 8192 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2766 | 0.1303 | 0.1119 | 2.0342 | 8258 |
| paymentexchange:Pay (tx) | 2/2 | 2.2679 | 0.1253 | 0.1108 | 2.0317 | 8469 |
| paymentexchange:Receipt (query) | 2/2 | 0.1118 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3751 | 0.2201 | 0.1095 | 2.0450 | 6200 |
| paymentexchange:Swap (query) | 2/2 | 0.1092 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1056 | 0.0000 | 0.0000 | 0.0000 | 0 |

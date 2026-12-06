# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=HB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.061s`
- **PaymentExchange Register + Fund Setup:** `7.730s`
- **Total Setup Time:** `7.792s`
- **All Smart Contract Workflows Wall Time:** `51.142s`
- **Total End-to-End Experiment Time:** `59.296s`
- **Client<->Gateway Bandwidth:** `0.0487 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.598 | 4.594 | 4.594 | 4.602 | 4.602 |
| channel | 2/2 | 6.953 | 6.940 | 6.940 | 6.966 | 6.966 |
| fair-exchange-dvp | 2/2 | 7.011 | 7.006 | 7.006 | 7.017 | 7.017 |
| fair-exchange-htlc | 2/2 | 4.647 | 4.634 | 4.634 | 4.661 | 4.661 |
| payment | 2/2 | 2.355 | 2.354 | 2.354 | 2.355 | 2.355 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2389 | 0.1093 | 0.1029 | 2.0265 | 4264 |
| basic:ReadAsset (query) | 2/2 | 0.1050 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2460 | 0.1097 | 0.1023 | 2.0338 | 4264 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2525 | 0.1202 | 0.1077 | 2.0245 | 5253 |
| paymentexchange:Asset (query) | 2/2 | 0.1095 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1098 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2993 | 0.1320 | 0.1033 | 2.0638 | 5570 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2830 | 0.1254 | 0.1038 | 2.0536 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2689 | 0.1293 | 0.1050 | 2.0345 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2562 | 0.1154 | 0.1080 | 2.0328 | 4500 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2526 | 0.1152 | 0.1029 | 2.0344 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.1082 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2622 | 0.1185 | 0.1055 | 2.0380 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2705 | 0.1295 | 0.1022 | 2.0386 | 5128 |
| paymentexchange:Pay (tx) | 2/2 | 2.2441 | 0.1156 | 0.1046 | 2.0238 | 5273 |
| paymentexchange:Receipt (query) | 2/2 | 0.1063 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3478 | 0.2215 | 0.1032 | 2.0220 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.1064 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1072 | 0.0000 | 0.0000 | 0.0000 | 0 |

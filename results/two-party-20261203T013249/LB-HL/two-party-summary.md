# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=LB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.074s`
- **PaymentExchange Register + Fund Setup:** `7.804s`
- **Total Setup Time:** `7.878s`
- **All Smart Contract Workflows Wall Time:** `51.366s`
- **Total End-to-End Experiment Time:** `59.650s`
- **Client<->Gateway Bandwidth:** `0.0485 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.616 | 4.602 | 4.602 | 4.630 | 4.630 |
| channel | 2/2 | 6.953 | 6.909 | 6.909 | 6.997 | 6.997 |
| fair-exchange-dvp | 2/2 | 7.041 | 7.026 | 7.026 | 7.056 | 7.056 |
| fair-exchange-htlc | 2/2 | 4.682 | 4.636 | 4.636 | 4.728 | 4.728 |
| payment | 2/2 | 2.383 | 2.378 | 2.378 | 2.388 | 2.388 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2615 | 0.1125 | 0.1062 | 2.0426 | 4263 |
| basic:ReadAsset (query) | 2/2 | 0.1048 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2450 | 0.1114 | 0.1064 | 2.0270 | 4262 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2792 | 0.1313 | 0.1071 | 2.0407 | 5253 |
| paymentexchange:Asset (query) | 2/2 | 0.1066 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1081 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2680 | 0.1241 | 0.1080 | 2.0357 | 5568 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2947 | 0.1245 | 0.1085 | 2.0616 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2956 | 0.1408 | 0.1078 | 2.0386 | 5755 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2546 | 0.1165 | 0.1067 | 2.0313 | 4501 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2708 | 0.1236 | 0.1072 | 2.0399 | 4956 |
| paymentexchange:Offer (query) | 2/2 | 0.1195 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2707 | 0.1226 | 0.1073 | 2.0408 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2713 | 0.1257 | 0.1079 | 2.0376 | 5129 |
| paymentexchange:Pay (tx) | 2/2 | 2.2708 | 0.1248 | 0.1075 | 2.0384 | 5274 |
| paymentexchange:Receipt (query) | 2/2 | 0.1074 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3607 | 0.2222 | 0.1060 | 2.0319 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.1072 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1055 | 0.0000 | 0.0000 | 0.0000 | 0 |

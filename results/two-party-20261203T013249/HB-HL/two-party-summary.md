# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=HB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.081s`
- **PaymentExchange Register + Fund Setup:** `7.738s`
- **Total Setup Time:** `7.819s`
- **All Smart Contract Workflows Wall Time:** `51.189s`
- **Total End-to-End Experiment Time:** `59.399s`
- **Client<->Gateway Bandwidth:** `0.0487 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.600 | 4.588 | 4.588 | 4.612 | 4.612 |
| channel | 2/2 | 6.916 | 6.883 | 6.883 | 6.949 | 6.949 |
| fair-exchange-dvp | 2/2 | 7.019 | 7.012 | 7.012 | 7.026 | 7.026 |
| fair-exchange-htlc | 2/2 | 4.654 | 4.639 | 4.639 | 4.668 | 4.668 |
| payment | 2/2 | 2.399 | 2.371 | 2.371 | 2.426 | 2.426 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2436 | 0.1101 | 0.1033 | 2.0300 | 4262 |
| basic:ReadAsset (query) | 2/2 | 0.1042 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2436 | 0.1083 | 0.1020 | 2.0331 | 4264 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2652 | 0.1153 | 0.1054 | 2.0442 | 5252 |
| paymentexchange:Asset (query) | 2/2 | 0.1089 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1078 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2647 | 0.1196 | 0.1037 | 2.0414 | 5570 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2583 | 0.1149 | 0.1028 | 2.0405 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2841 | 0.1297 | 0.1079 | 2.0463 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2672 | 0.1258 | 0.1037 | 2.0377 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2814 | 0.1267 | 0.1023 | 2.0523 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.1066 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2507 | 0.1135 | 0.1098 | 2.0273 | 5077 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2609 | 0.1189 | 0.1035 | 2.0385 | 5129 |
| paymentexchange:Pay (tx) | 2/2 | 2.2866 | 0.1190 | 0.1038 | 2.0638 | 5272 |
| paymentexchange:Receipt (query) | 2/2 | 0.1066 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3495 | 0.2149 | 0.1039 | 2.0297 | 4128 |
| paymentexchange:Swap (query) | 2/2 | 0.1077 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1146 | 0.0000 | 0.0000 | 0.0000 | 0 |

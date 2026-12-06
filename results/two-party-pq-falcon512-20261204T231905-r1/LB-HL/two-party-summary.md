# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=LB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.059s`
- **PaymentExchange Register + Fund Setup:** `7.781s`
- **Total Setup Time:** `7.840s`
- **All Smart Contract Workflows Wall Time:** `51.601s`
- **Total End-to-End Experiment Time:** `59.872s`
- **Client<->Gateway Bandwidth:** `0.0838 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.637 | 4.631 | 4.631 | 4.644 | 4.644 |
| channel | 2/2 | 6.961 | 6.949 | 6.949 | 6.973 | 6.973 |
| fair-exchange-dvp | 2/2 | 7.091 | 7.086 | 7.086 | 7.096 | 7.096 |
| fair-exchange-htlc | 2/2 | 4.713 | 4.662 | 4.662 | 4.764 | 4.764 |
| payment | 2/2 | 2.391 | 2.382 | 2.382 | 2.400 | 2.400 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2531 | 0.1188 | 0.1115 | 2.0218 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.1085 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2718 | 0.1162 | 0.1133 | 2.0422 | 7442 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.3017 | 0.1388 | 0.1126 | 2.0502 | 8382 |
| paymentexchange:Asset (query) | 2/2 | 0.1095 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1125 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2800 | 0.1295 | 0.1121 | 2.0382 | 8684 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.3067 | 0.1316 | 0.1108 | 2.0642 | 8630 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2775 | 0.1293 | 0.1113 | 2.0367 | 8870 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2809 | 0.1259 | 0.1104 | 2.0445 | 7648 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2894 | 0.1408 | 0.1123 | 2.0361 | 8070 |
| paymentexchange:Offer (query) | 2/2 | 0.1079 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2840 | 0.1333 | 0.1115 | 2.0390 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2801 | 0.1289 | 0.1109 | 2.0401 | 8260 |
| paymentexchange:Pay (tx) | 2/2 | 2.2771 | 0.1345 | 0.1112 | 2.0302 | 8470 |
| paymentexchange:Receipt (query) | 2/2 | 0.1110 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3613 | 0.2213 | 0.1087 | 2.0306 | 6203 |
| paymentexchange:Swap (query) | 2/2 | 0.1119 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1069 | 0.0000 | 0.0000 | 0.0000 | 0 |

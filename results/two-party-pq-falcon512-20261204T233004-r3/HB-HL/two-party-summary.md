# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=HB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.057s`
- **PaymentExchange Register + Fund Setup:** `7.751s`
- **Total Setup Time:** `7.809s`
- **All Smart Contract Workflows Wall Time:** `51.078s`
- **Total End-to-End Experiment Time:** `59.404s`
- **Client<->Gateway Bandwidth:** `0.0847 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.599 | 4.598 | 4.598 | 4.599 | 4.599 |
| channel | 2/2 | 6.900 | 6.896 | 6.896 | 6.903 | 6.903 |
| fair-exchange-dvp | 2/2 | 7.026 | 7.009 | 7.009 | 7.043 | 7.043 |
| fair-exchange-htlc | 2/2 | 4.641 | 4.630 | 4.630 | 4.651 | 4.651 |
| payment | 2/2 | 2.368 | 2.361 | 2.361 | 2.374 | 2.374 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2459 | 0.1085 | 0.1034 | 2.0339 | 7444 |
| basic:ReadAsset (query) | 2/2 | 0.1063 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2398 | 0.1091 | 0.1033 | 2.0267 | 7442 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2641 | 0.1270 | 0.1047 | 2.0322 | 8384 |
| paymentexchange:Asset (query) | 2/2 | 0.1079 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1093 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2506 | 0.1203 | 0.1047 | 2.0254 | 8682 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2651 | 0.1265 | 0.1048 | 2.0333 | 8630 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2747 | 0.1370 | 0.1036 | 2.0340 | 8864 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2425 | 0.1128 | 0.1026 | 2.0269 | 7646 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2597 | 0.1256 | 0.1044 | 2.0295 | 8070 |
| paymentexchange:Offer (query) | 2/2 | 0.1101 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2581 | 0.1197 | 0.1039 | 2.0341 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2788 | 0.1365 | 0.1038 | 2.0381 | 8258 |
| paymentexchange:Pay (tx) | 2/2 | 2.2588 | 0.1253 | 0.1045 | 2.0286 | 8472 |
| paymentexchange:Receipt (query) | 2/2 | 0.1050 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3440 | 0.2172 | 0.1033 | 2.0228 | 6202 |
| paymentexchange:Swap (query) | 2/2 | 0.1098 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1046 | 0.0000 | 0.0000 | 0.0000 | 0 |

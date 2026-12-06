# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=HB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.073s`
- **PaymentExchange Register + Fund Setup:** `7.723s`
- **Total Setup Time:** `7.795s`
- **All Smart Contract Workflows Wall Time:** `51.193s`
- **Total End-to-End Experiment Time:** `59.404s`
- **Client<->Gateway Bandwidth:** `0.0845 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.617 | 4.592 | 4.592 | 4.643 | 4.643 |
| channel | 2/2 | 6.941 | 6.915 | 6.915 | 6.967 | 6.967 |
| fair-exchange-dvp | 2/2 | 7.007 | 7.006 | 7.006 | 7.007 | 7.007 |
| fair-exchange-htlc | 2/2 | 4.646 | 4.629 | 4.629 | 4.663 | 4.663 |
| payment | 2/2 | 2.379 | 2.373 | 2.373 | 2.386 | 2.386 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2376 | 0.1099 | 0.1027 | 2.0248 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.1061 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2664 | 0.1088 | 0.1053 | 2.0521 | 7442 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2576 | 0.1254 | 0.1028 | 2.0293 | 8382 |
| paymentexchange:Asset (query) | 2/2 | 0.1079 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1083 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2594 | 0.1198 | 0.1032 | 2.0340 | 8682 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2543 | 0.1167 | 0.1027 | 2.0348 | 8630 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2625 | 0.1208 | 0.1034 | 2.0381 | 8868 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2612 | 0.1195 | 0.1049 | 2.0366 | 7648 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2783 | 0.1242 | 0.1059 | 2.0480 | 8068 |
| paymentexchange:Offer (query) | 2/2 | 0.1088 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2956 | 0.1239 | 0.1051 | 2.0664 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2530 | 0.1130 | 0.1038 | 2.0360 | 8257 |
| paymentexchange:Pay (tx) | 2/2 | 2.2664 | 0.1206 | 0.1067 | 2.0384 | 8466 |
| paymentexchange:Receipt (query) | 2/2 | 0.1095 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3513 | 0.2147 | 0.1028 | 2.0329 | 6202 |
| paymentexchange:Swap (query) | 2/2 | 0.1085 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1053 | 0.0000 | 0.0000 | 0.0000 | 0 |

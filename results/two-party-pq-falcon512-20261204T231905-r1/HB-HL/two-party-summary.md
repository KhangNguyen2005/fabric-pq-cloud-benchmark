# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=HB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.085s`
- **PaymentExchange Register + Fund Setup:** `7.716s`
- **Total Setup Time:** `7.801s`
- **All Smart Contract Workflows Wall Time:** `51.121s`
- **Total End-to-End Experiment Time:** `59.393s`
- **Client<->Gateway Bandwidth:** `0.0846 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.630 | 4.587 | 4.587 | 4.673 | 4.673 |
| channel | 2/2 | 6.918 | 6.901 | 6.901 | 6.934 | 6.934 |
| fair-exchange-dvp | 2/2 | 6.985 | 6.983 | 6.983 | 6.987 | 6.987 |
| fair-exchange-htlc | 2/2 | 4.661 | 4.640 | 4.640 | 4.683 | 4.683 |
| payment | 2/2 | 2.359 | 2.357 | 2.357 | 2.360 | 2.360 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2356 | 0.1072 | 0.1029 | 2.0254 | 7440 |
| basic:ReadAsset (query) | 2/2 | 0.1055 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2842 | 0.1075 | 0.1033 | 2.0734 | 7439 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2502 | 0.1158 | 0.1052 | 2.0291 | 8381 |
| paymentexchange:Asset (query) | 2/2 | 0.1096 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1077 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2717 | 0.1224 | 0.1038 | 2.0430 | 8686 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2859 | 0.1235 | 0.1051 | 2.0570 | 8627 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2610 | 0.1219 | 0.1065 | 2.0326 | 8865 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2494 | 0.1191 | 0.1050 | 2.0250 | 7648 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2545 | 0.1158 | 0.1034 | 2.0353 | 8071 |
| paymentexchange:Offer (query) | 2/2 | 0.1081 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2675 | 0.1276 | 0.1050 | 2.0347 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2554 | 0.1233 | 0.1049 | 2.0271 | 8258 |
| paymentexchange:Pay (tx) | 2/2 | 2.2459 | 0.1180 | 0.1036 | 2.0243 | 8472 |
| paymentexchange:Receipt (query) | 2/2 | 0.1086 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3444 | 0.2153 | 0.1030 | 2.0255 | 6202 |
| paymentexchange:Swap (query) | 2/2 | 0.1075 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1054 | 0.0000 | 0.0000 | 0.0000 | 0 |

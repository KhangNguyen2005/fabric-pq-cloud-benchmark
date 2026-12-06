# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=HB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.084s`
- **PaymentExchange Register + Fund Setup:** `6.224s`
- **Total Setup Time:** `6.308s`
- **All Smart Contract Workflows Wall Time:** `45.404s`
- **Total End-to-End Experiment Time:** `51.963s`
- **Client<->Gateway Bandwidth:** `0.0953 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.096 | 4.093 | 4.093 | 4.100 | 4.100 |
| channel | 2/2 | 6.201 | 6.162 | 6.162 | 6.240 | 6.240 |
| fair-exchange-dvp | 2/2 | 6.217 | 6.193 | 6.193 | 6.241 | 6.241 |
| fair-exchange-htlc | 2/2 | 4.113 | 4.111 | 4.111 | 4.115 | 4.115 |
| payment | 2/2 | 2.070 | 2.060 | 2.060 | 2.079 | 2.079 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0387 | 0.0079 | 0.0039 | 2.0268 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.0054 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0497 | 0.0083 | 0.0041 | 2.0371 | 7441 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0587 | 0.0180 | 0.0040 | 2.0366 | 8382 |
| paymentexchange:Asset (query) | 2/2 | 0.0057 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0069 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0685 | 0.0213 | 0.0052 | 2.0418 | 8681 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0449 | 0.0138 | 0.0041 | 2.0269 | 8630 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0652 | 0.0169 | 0.0042 | 2.0439 | 8866 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0744 | 0.0103 | 0.0042 | 2.0598 | 7644 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0554 | 0.0157 | 0.0047 | 2.0298 | 8071 |
| paymentexchange:Offer (query) | 2/2 | 0.0070 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0463 | 0.0133 | 0.0050 | 2.0279 | 8189 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0595 | 0.0128 | 0.0039 | 2.0426 | 8256 |
| paymentexchange:Pay (tx) | 2/2 | 2.0588 | 0.0156 | 0.0043 | 2.0388 | 8469 |
| paymentexchange:Receipt (query) | 2/2 | 0.0081 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0462 | 0.0169 | 0.0046 | 2.0232 | 6204 |
| paymentexchange:Swap (query) | 2/2 | 0.0067 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0058 | 0.0000 | 0.0000 | 0.0000 | 0 |

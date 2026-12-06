# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=LB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.073s`
- **PaymentExchange Register + Fund Setup:** `6.307s`
- **Total Setup Time:** `6.380s`
- **All Smart Contract Workflows Wall Time:** `45.912s`
- **Total End-to-End Experiment Time:** `52.402s`
- **Client<->Gateway Bandwidth:** `0.0942 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.140 | 4.139 | 4.139 | 4.140 | 4.140 |
| channel | 2/2 | 6.249 | 6.242 | 6.242 | 6.256 | 6.256 |
| fair-exchange-dvp | 2/2 | 6.296 | 6.250 | 6.250 | 6.342 | 6.342 |
| fair-exchange-htlc | 2/2 | 4.153 | 4.149 | 4.149 | 4.156 | 4.156 |
| payment | 2/2 | 2.114 | 2.086 | 2.086 | 2.141 | 2.141 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0661 | 0.0242 | 0.0107 | 2.0310 | 7443 |
| basic:ReadAsset (query) | 2/2 | 0.0086 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0589 | 0.0171 | 0.0109 | 2.0307 | 7446 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0833 | 0.0282 | 0.0118 | 2.0431 | 8382 |
| paymentexchange:Asset (query) | 2/2 | 0.0211 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0105 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0790 | 0.0242 | 0.0123 | 2.0424 | 8682 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0698 | 0.0239 | 0.0119 | 2.0340 | 8626 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0740 | 0.0324 | 0.0127 | 2.0287 | 8869 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0780 | 0.0204 | 0.0112 | 2.0463 | 7646 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0650 | 0.0255 | 0.0117 | 2.0277 | 8068 |
| paymentexchange:Offer (query) | 2/2 | 0.0163 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0750 | 0.0237 | 0.0115 | 2.0397 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0802 | 0.0244 | 0.0116 | 2.0441 | 8256 |
| paymentexchange:Pay (tx) | 2/2 | 2.0976 | 0.0277 | 0.0120 | 2.0578 | 8472 |
| paymentexchange:Receipt (query) | 2/2 | 0.0117 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0676 | 0.0225 | 0.0105 | 2.0341 | 6202 |
| paymentexchange:Swap (query) | 2/2 | 0.0105 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0072 | 0.0000 | 0.0000 | 0.0000 | 0 |

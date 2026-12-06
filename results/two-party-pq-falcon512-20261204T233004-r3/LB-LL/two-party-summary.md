# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=LB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.080s`
- **PaymentExchange Register + Fund Setup:** `6.350s`
- **Total Setup Time:** `6.430s`
- **All Smart Contract Workflows Wall Time:** `45.967s`
- **Total End-to-End Experiment Time:** `52.520s`
- **Client<->Gateway Bandwidth:** `0.0941 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.126 | 4.119 | 4.119 | 4.133 | 4.133 |
| channel | 2/2 | 6.249 | 6.243 | 6.243 | 6.255 | 6.255 |
| fair-exchange-dvp | 2/2 | 6.286 | 6.232 | 6.232 | 6.340 | 6.340 |
| fair-exchange-htlc | 2/2 | 4.178 | 4.164 | 4.164 | 4.192 | 4.192 |
| payment | 2/2 | 2.128 | 2.097 | 2.097 | 2.160 | 2.160 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0577 | 0.0177 | 0.0108 | 2.0291 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.0082 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0571 | 0.0176 | 0.0105 | 2.0289 | 7441 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0924 | 0.0323 | 0.0138 | 2.0463 | 8383 |
| paymentexchange:Asset (query) | 2/2 | 0.0092 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0108 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0791 | 0.0284 | 0.0139 | 2.0367 | 8683 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0723 | 0.0225 | 0.0125 | 2.0372 | 8628 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0787 | 0.0263 | 0.0126 | 2.0398 | 8867 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0924 | 0.0211 | 0.0116 | 2.0596 | 7645 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0884 | 0.0247 | 0.0122 | 2.0513 | 8070 |
| paymentexchange:Offer (query) | 2/2 | 0.0101 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0740 | 0.0243 | 0.0134 | 2.0362 | 8188 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0672 | 0.0229 | 0.0129 | 2.0311 | 8256 |
| paymentexchange:Pay (tx) | 2/2 | 2.0776 | 0.0328 | 0.0117 | 2.0329 | 8470 |
| paymentexchange:Receipt (query) | 2/2 | 0.0165 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0835 | 0.0241 | 0.0096 | 2.0493 | 6200 |
| paymentexchange:Swap (query) | 2/2 | 0.0127 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0075 | 0.0000 | 0.0000 | 0.0000 | 0 |

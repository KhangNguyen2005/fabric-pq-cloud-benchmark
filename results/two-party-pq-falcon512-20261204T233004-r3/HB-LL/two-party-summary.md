# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=HB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.068s`
- **PaymentExchange Register + Fund Setup:** `6.246s`
- **Total Setup Time:** `6.314s`
- **All Smart Contract Workflows Wall Time:** `45.212s`
- **Total End-to-End Experiment Time:** `51.656s`
- **Client<->Gateway Bandwidth:** `0.0957 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.087 | 4.084 | 4.084 | 4.090 | 4.090 |
| channel | 2/2 | 6.170 | 6.159 | 6.159 | 6.181 | 6.181 |
| fair-exchange-dvp | 2/2 | 6.152 | 6.151 | 6.151 | 6.153 | 6.153 |
| fair-exchange-htlc | 2/2 | 4.111 | 4.101 | 4.101 | 4.121 | 4.121 |
| payment | 2/2 | 2.083 | 2.059 | 2.059 | 2.106 | 2.106 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0355 | 0.0076 | 0.0039 | 2.0240 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.0048 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0433 | 0.0096 | 0.0042 | 2.0293 | 7441 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0436 | 0.0163 | 0.0039 | 2.0234 | 8382 |
| paymentexchange:Asset (query) | 2/2 | 0.0059 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0075 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0510 | 0.0140 | 0.0039 | 2.0329 | 8681 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0446 | 0.0137 | 0.0039 | 2.0269 | 8628 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0491 | 0.0177 | 0.0040 | 2.0273 | 8866 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0400 | 0.0118 | 0.0041 | 2.0239 | 7647 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0529 | 0.0163 | 0.0041 | 2.0324 | 8068 |
| paymentexchange:Offer (query) | 2/2 | 0.0068 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0555 | 0.0132 | 0.0039 | 2.0384 | 8190 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0486 | 0.0136 | 0.0039 | 2.0311 | 8257 |
| paymentexchange:Pay (tx) | 2/2 | 2.0720 | 0.0164 | 0.0041 | 2.0514 | 8470 |
| paymentexchange:Receipt (query) | 2/2 | 0.0075 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0514 | 0.0147 | 0.0043 | 2.0318 | 6204 |
| paymentexchange:Swap (query) | 2/2 | 0.0074 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0067 | 0.0000 | 0.0000 | 0.0000 | 0 |

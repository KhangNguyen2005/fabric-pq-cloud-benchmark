# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=unshaped, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.067s`
- **PaymentExchange Register + Fund Setup:** `6.190s`
- **Total Setup Time:** `6.257s`
- **All Smart Contract Workflows Wall Time:** `45.435s`
- **Total End-to-End Experiment Time:** `51.845s`
- **Client<->Gateway Bandwidth:** `0.0951 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.099 | 4.096 | 4.096 | 4.101 | 4.101 |
| channel | 2/2 | 6.174 | 6.148 | 6.148 | 6.200 | 6.200 |
| fair-exchange-dvp | 2/2 | 6.247 | 6.219 | 6.219 | 6.274 | 6.274 |
| fair-exchange-htlc | 2/2 | 4.114 | 4.109 | 4.109 | 4.119 | 4.119 |
| payment | 2/2 | 2.078 | 2.059 | 2.059 | 2.097 | 2.097 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0421 | 0.0052 | 0.0017 | 2.0352 | 7454 |
| basic:ReadAsset (query) | 2/2 | 0.0027 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0467 | 0.0090 | 0.0026 | 2.0351 | 7456 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.1100 | 0.0342 | 0.0021 | 2.0736 | 8387 |
| paymentexchange:Asset (query) | 2/2 | 0.0037 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0046 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0552 | 0.0125 | 0.0021 | 2.0404 | 8684 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0533 | 0.0201 | 0.0018 | 2.0313 | 8636 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0628 | 0.0167 | 0.0020 | 2.0439 | 8864 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0422 | 0.0081 | 0.0018 | 2.0322 | 7650 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0501 | 0.0127 | 0.0038 | 2.0335 | 8070 |
| paymentexchange:Offer (query) | 2/2 | 0.0040 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0442 | 0.0118 | 0.0019 | 2.0304 | 8191 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0673 | 0.0143 | 0.0023 | 2.0506 | 8257 |
| paymentexchange:Pay (tx) | 2/2 | 2.0644 | 0.0251 | 0.0026 | 2.0367 | 8312 |
| paymentexchange:Receipt (query) | 2/2 | 0.0058 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0439 | 0.0115 | 0.0026 | 2.0294 | 6202 |
| paymentexchange:Swap (query) | 2/2 | 0.0053 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0041 | 0.0000 | 0.0000 | 0.0000 | 0 |

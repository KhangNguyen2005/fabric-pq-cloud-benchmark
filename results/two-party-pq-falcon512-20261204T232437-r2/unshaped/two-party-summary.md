# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=unshaped, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.067s`
- **PaymentExchange Register + Fund Setup:** `6.204s`
- **Total Setup Time:** `6.271s`
- **All Smart Contract Workflows Wall Time:** `45.179s`
- **Total End-to-End Experiment Time:** `51.613s`
- **Client<->Gateway Bandwidth:** `0.0956 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.074 | 4.072 | 4.072 | 4.077 | 4.077 |
| channel | 2/2 | 6.152 | 6.140 | 6.140 | 6.165 | 6.165 |
| fair-exchange-dvp | 2/2 | 6.180 | 6.176 | 6.176 | 6.185 | 6.185 |
| fair-exchange-htlc | 2/2 | 4.114 | 4.097 | 4.097 | 4.131 | 4.131 |
| payment | 2/2 | 2.066 | 2.041 | 2.041 | 2.090 | 2.090 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0323 | 0.0053 | 0.0017 | 2.0251 | 7450 |
| basic:ReadAsset (query) | 2/2 | 0.0039 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0342 | 0.0064 | 0.0019 | 2.0259 | 7453 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0584 | 0.0172 | 0.0019 | 2.0391 | 8386 |
| paymentexchange:Asset (query) | 2/2 | 0.0038 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0039 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0535 | 0.0140 | 0.0021 | 2.0373 | 8682 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0592 | 0.0149 | 0.0022 | 2.0420 | 8637 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0426 | 0.0134 | 0.0020 | 2.0271 | 8866 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0500 | 0.0080 | 0.0017 | 2.0403 | 7654 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0468 | 0.0108 | 0.0017 | 2.0334 | 8072 |
| paymentexchange:Offer (query) | 2/2 | 0.0051 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0465 | 0.0113 | 0.0019 | 2.0332 | 8192 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0538 | 0.0112 | 0.0020 | 2.0314 | 8260 |
| paymentexchange:Pay (tx) | 2/2 | 2.0455 | 0.0118 | 0.0019 | 2.0318 | 8310 |
| paymentexchange:Receipt (query) | 2/2 | 0.0049 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0454 | 0.0116 | 0.0022 | 2.0310 | 6202 |
| paymentexchange:Swap (query) | 2/2 | 0.0041 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0066 | 0.0000 | 0.0000 | 0.0000 | 0 |

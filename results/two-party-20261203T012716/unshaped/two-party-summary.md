# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=unshaped, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.070s`
- **PaymentExchange Register + Fund Setup:** `6.240s`
- **Total Setup Time:** `6.310s`
- **All Smart Contract Workflows Wall Time:** `45.279s`
- **Total End-to-End Experiment Time:** `51.708s`
- **Client<->Gateway Bandwidth:** `0.0550 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.105 | 4.096 | 4.096 | 4.114 | 4.114 |
| channel | 2/2 | 6.188 | 6.152 | 6.152 | 6.224 | 6.224 |
| fair-exchange-dvp | 2/2 | 6.157 | 6.145 | 6.145 | 6.168 | 6.168 |
| fair-exchange-htlc | 2/2 | 4.109 | 4.108 | 4.108 | 4.111 | 4.111 |
| payment | 2/2 | 2.075 | 2.061 | 2.061 | 2.089 | 2.089 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0418 | 0.0060 | 0.0017 | 2.0340 | 4277 |
| basic:ReadAsset (query) | 2/2 | 0.0033 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0531 | 0.0079 | 0.0020 | 2.0422 | 4276 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0468 | 0.0144 | 0.0017 | 2.0306 | 5257 |
| paymentexchange:Asset (query) | 2/2 | 0.0038 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0042 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0601 | 0.0205 | 0.0026 | 2.0369 | 5568 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0473 | 0.0146 | 0.0017 | 2.0308 | 5476 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0442 | 0.0142 | 0.0023 | 2.0276 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0456 | 0.0086 | 0.0021 | 2.0347 | 4506 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0536 | 0.0144 | 0.0019 | 2.0369 | 4956 |
| paymentexchange:Offer (query) | 2/2 | 0.0056 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0714 | 0.0316 | 0.0029 | 2.0359 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0472 | 0.0148 | 0.0015 | 2.0307 | 5132 |
| paymentexchange:Pay (tx) | 2/2 | 2.0582 | 0.0165 | 0.0026 | 2.0390 | 5289 |
| paymentexchange:Receipt (query) | 2/2 | 0.0049 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0496 | 0.0137 | 0.0025 | 2.0330 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.0041 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0039 | 0.0000 | 0.0000 | 0.0000 | 0 |

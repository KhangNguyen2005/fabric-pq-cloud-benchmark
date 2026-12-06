# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=LB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.082s`
- **PaymentExchange Register + Fund Setup:** `6.329s`
- **Total Setup Time:** `6.410s`
- **All Smart Contract Workflows Wall Time:** `45.769s`
- **Total End-to-End Experiment Time:** `52.243s`
- **Client<->Gateway Bandwidth:** `0.0544 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.108 | 4.108 | 4.108 | 4.109 | 4.109 |
| channel | 2/2 | 6.234 | 6.228 | 6.228 | 6.239 | 6.239 |
| fair-exchange-dvp | 2/2 | 6.297 | 6.243 | 6.243 | 6.351 | 6.351 |
| fair-exchange-htlc | 2/2 | 4.163 | 4.163 | 4.163 | 4.164 | 4.164 |
| payment | 2/2 | 2.077 | 2.071 | 2.071 | 2.082 | 2.082 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0491 | 0.0123 | 0.0076 | 2.0291 | 4262 |
| basic:ReadAsset (query) | 2/2 | 0.0061 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0481 | 0.0141 | 0.0077 | 2.0262 | 4263 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.1014 | 0.0257 | 0.0090 | 2.0666 | 5255 |
| paymentexchange:Asset (query) | 2/2 | 0.0080 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0079 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0695 | 0.0205 | 0.0110 | 2.0378 | 5570 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0821 | 0.0196 | 0.0088 | 2.0535 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0825 | 0.0224 | 0.0110 | 2.0489 | 5756 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0552 | 0.0151 | 0.0080 | 2.0321 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0665 | 0.0185 | 0.0086 | 2.0394 | 4957 |
| paymentexchange:Offer (query) | 2/2 | 0.0077 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0644 | 0.0198 | 0.0083 | 2.0362 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.1168 | 0.0206 | 0.0098 | 2.0862 | 5128 |
| paymentexchange:Pay (tx) | 2/2 | 2.0657 | 0.0196 | 0.0092 | 2.0369 | 5271 |
| paymentexchange:Receipt (query) | 2/2 | 0.0086 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0785 | 0.0212 | 0.0079 | 2.0490 | 4128 |
| paymentexchange:Swap (query) | 2/2 | 0.0084 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0085 | 0.0000 | 0.0000 | 0.0000 | 0 |

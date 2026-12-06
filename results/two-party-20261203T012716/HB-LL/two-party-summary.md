# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=HB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.085s`
- **PaymentExchange Register + Fund Setup:** `6.245s`
- **Total Setup Time:** `6.330s`
- **All Smart Contract Workflows Wall Time:** `45.395s`
- **Total End-to-End Experiment Time:** `51.779s`
- **Client<->Gateway Bandwidth:** `0.0549 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.085 | 4.079 | 4.079 | 4.090 | 4.090 |
| channel | 2/2 | 6.213 | 6.171 | 6.171 | 6.256 | 6.256 |
| fair-exchange-dvp | 2/2 | 6.193 | 6.163 | 6.163 | 6.222 | 6.222 |
| fair-exchange-htlc | 2/2 | 4.115 | 4.110 | 4.110 | 4.121 | 4.121 |
| payment | 2/2 | 2.087 | 2.078 | 2.078 | 2.096 | 2.096 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0388 | 0.0090 | 0.0037 | 2.0260 | 4263 |
| basic:ReadAsset (query) | 2/2 | 0.0055 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0371 | 0.0088 | 0.0037 | 2.0246 | 4262 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0473 | 0.0198 | 0.0038 | 2.0236 | 5252 |
| paymentexchange:Asset (query) | 2/2 | 0.0054 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0067 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0716 | 0.0165 | 0.0039 | 2.0511 | 5569 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0526 | 0.0144 | 0.0037 | 2.0344 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0538 | 0.0164 | 0.0039 | 2.0334 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0508 | 0.0118 | 0.0038 | 2.0352 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0498 | 0.0133 | 0.0041 | 2.0323 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.0068 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0693 | 0.0143 | 0.0038 | 2.0511 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0647 | 0.0195 | 0.0047 | 2.0402 | 5130 |
| paymentexchange:Pay (tx) | 2/2 | 2.0794 | 0.0157 | 0.0046 | 2.0590 | 5273 |
| paymentexchange:Receipt (query) | 2/2 | 0.0062 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0581 | 0.0156 | 0.0043 | 2.0376 | 4128 |
| paymentexchange:Swap (query) | 2/2 | 0.0061 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0062 | 0.0000 | 0.0000 | 0.0000 | 0 |

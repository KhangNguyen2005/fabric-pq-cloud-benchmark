# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=LB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.066s`
- **PaymentExchange Register + Fund Setup:** `6.348s`
- **Total Setup Time:** `6.414s`
- **All Smart Contract Workflows Wall Time:** `45.697s`
- **Total End-to-End Experiment Time:** `52.251s`
- **Client<->Gateway Bandwidth:** `0.0545 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.119 | 4.118 | 4.118 | 4.120 | 4.120 |
| channel | 2/2 | 6.269 | 6.216 | 6.216 | 6.321 | 6.321 |
| fair-exchange-dvp | 2/2 | 6.226 | 6.221 | 6.221 | 6.230 | 6.230 |
| fair-exchange-htlc | 2/2 | 4.157 | 4.140 | 4.140 | 4.173 | 4.173 |
| payment | 2/2 | 2.072 | 2.066 | 2.066 | 2.079 | 2.079 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0586 | 0.0129 | 0.0075 | 2.0381 | 4264 |
| basic:ReadAsset (query) | 2/2 | 0.0068 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0501 | 0.0134 | 0.0074 | 2.0292 | 4262 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0774 | 0.0258 | 0.0101 | 2.0414 | 5254 |
| paymentexchange:Asset (query) | 2/2 | 0.0075 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0111 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0916 | 0.0409 | 0.0163 | 2.0343 | 5569 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0587 | 0.0218 | 0.0090 | 2.0279 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0629 | 0.0239 | 0.0089 | 2.0300 | 5755 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0663 | 0.0165 | 0.0083 | 2.0415 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0809 | 0.0237 | 0.0092 | 2.0479 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.0100 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0933 | 0.0197 | 0.0083 | 2.0652 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0588 | 0.0238 | 0.0087 | 2.0261 | 5130 |
| paymentexchange:Pay (tx) | 2/2 | 2.0605 | 0.0222 | 0.0093 | 2.0289 | 5272 |
| paymentexchange:Receipt (query) | 2/2 | 0.0085 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0654 | 0.0202 | 0.0078 | 2.0370 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.0084 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0072 | 0.0000 | 0.0000 | 0.0000 | 0 |

# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=HB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.097s`
- **PaymentExchange Register + Fund Setup:** `6.222s`
- **Total Setup Time:** `6.319s`
- **All Smart Contract Workflows Wall Time:** `45.386s`
- **Total End-to-End Experiment Time:** `51.873s`
- **Client<->Gateway Bandwidth:** `0.0548 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.093 | 4.093 | 4.093 | 4.093 | 4.093 |
| channel | 2/2 | 6.191 | 6.174 | 6.174 | 6.208 | 6.208 |
| fair-exchange-dvp | 2/2 | 6.199 | 6.166 | 6.166 | 6.231 | 6.231 |
| fair-exchange-htlc | 2/2 | 4.145 | 4.135 | 4.135 | 4.155 | 4.155 |
| payment | 2/2 | 2.062 | 2.057 | 2.057 | 2.066 | 2.066 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0423 | 0.0087 | 0.0037 | 2.0299 | 4262 |
| basic:ReadAsset (query) | 2/2 | 0.0051 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0418 | 0.0096 | 0.0042 | 2.0279 | 4262 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0457 | 0.0191 | 0.0040 | 2.0225 | 5252 |
| paymentexchange:Asset (query) | 2/2 | 0.0064 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0068 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0569 | 0.0127 | 0.0040 | 2.0402 | 5570 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0687 | 0.0161 | 0.0048 | 2.0478 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0646 | 0.0161 | 0.0042 | 2.0443 | 5755 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0499 | 0.0110 | 0.0045 | 2.0343 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0636 | 0.0157 | 0.0041 | 2.0437 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.0068 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0532 | 0.0141 | 0.0042 | 2.0348 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0494 | 0.0150 | 0.0038 | 2.0303 | 5130 |
| paymentexchange:Pay (tx) | 2/2 | 2.0511 | 0.0181 | 0.0038 | 2.0292 | 5272 |
| paymentexchange:Receipt (query) | 2/2 | 0.0074 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0500 | 0.0150 | 0.0041 | 2.0296 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.0078 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0066 | 0.0000 | 0.0000 | 0.0000 | 0 |

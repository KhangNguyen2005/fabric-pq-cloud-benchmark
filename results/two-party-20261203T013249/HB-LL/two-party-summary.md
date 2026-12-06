# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=HB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.085s`
- **PaymentExchange Register + Fund Setup:** `6.236s`
- **Total Setup Time:** `6.321s`
- **All Smart Contract Workflows Wall Time:** `45.518s`
- **Total End-to-End Experiment Time:** `51.913s`
- **Client<->Gateway Bandwidth:** `0.0547 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.133 | 4.104 | 4.104 | 4.162 | 4.162 |
| channel | 2/2 | 6.181 | 6.165 | 6.165 | 6.197 | 6.197 |
| fair-exchange-dvp | 2/2 | 6.239 | 6.204 | 6.204 | 6.273 | 6.273 |
| fair-exchange-htlc | 2/2 | 4.122 | 4.122 | 4.122 | 4.122 | 4.122 |
| payment | 2/2 | 2.073 | 2.062 | 2.062 | 2.083 | 2.083 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0519 | 0.0124 | 0.0040 | 2.0354 | 4262 |
| basic:ReadAsset (query) | 2/2 | 0.0055 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0585 | 0.0084 | 0.0037 | 2.0463 | 4263 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0960 | 0.0184 | 0.0043 | 2.0732 | 5254 |
| paymentexchange:Asset (query) | 2/2 | 0.0062 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0108 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0479 | 0.0156 | 0.0043 | 2.0278 | 5570 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0572 | 0.0144 | 0.0039 | 2.0389 | 5469 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0543 | 0.0240 | 0.0043 | 2.0259 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0483 | 0.0108 | 0.0043 | 2.0332 | 4500 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0546 | 0.0159 | 0.0042 | 2.0344 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.0073 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0484 | 0.0173 | 0.0057 | 2.0253 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0648 | 0.0165 | 0.0044 | 2.0437 | 5130 |
| paymentexchange:Pay (tx) | 2/2 | 2.0601 | 0.0144 | 0.0039 | 2.0416 | 5273 |
| paymentexchange:Receipt (query) | 2/2 | 0.0060 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0520 | 0.0141 | 0.0041 | 2.0335 | 4126 |
| paymentexchange:Swap (query) | 2/2 | 0.0067 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0059 | 0.0000 | 0.0000 | 0.0000 | 0 |

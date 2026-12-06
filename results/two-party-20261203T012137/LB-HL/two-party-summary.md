# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=LB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.071s`
- **PaymentExchange Register + Fund Setup:** `7.810s`
- **Total Setup Time:** `7.881s`
- **All Smart Contract Workflows Wall Time:** `51.562s`
- **Total End-to-End Experiment Time:** `59.817s`
- **Client<->Gateway Bandwidth:** `0.0483 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.610 | 4.609 | 4.609 | 4.611 | 4.611 |
| channel | 2/2 | 6.939 | 6.920 | 6.920 | 6.959 | 6.959 |
| fair-exchange-dvp | 2/2 | 7.067 | 7.038 | 7.038 | 7.095 | 7.095 |
| fair-exchange-htlc | 2/2 | 4.749 | 4.742 | 4.742 | 4.755 | 4.755 |
| payment | 2/2 | 2.383 | 2.383 | 2.383 | 2.383 | 2.383 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2572 | 0.1160 | 0.1062 | 2.0349 | 4262 |
| basic:ReadAsset (query) | 2/2 | 0.1066 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2415 | 0.1149 | 0.1080 | 2.0185 | 4263 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2825 | 0.1288 | 0.1072 | 2.0464 | 5254 |
| paymentexchange:Asset (query) | 2/2 | 0.1079 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1106 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2755 | 0.1308 | 0.1077 | 2.0368 | 5568 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.3182 | 0.1285 | 0.1108 | 2.0787 | 5466 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2752 | 0.1322 | 0.1076 | 2.0352 | 5755 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2653 | 0.1196 | 0.1065 | 2.0389 | 4501 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2736 | 0.1272 | 0.1072 | 2.0391 | 4957 |
| paymentexchange:Offer (query) | 2/2 | 0.1084 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2670 | 0.1217 | 0.1073 | 2.0380 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2580 | 0.1250 | 0.1070 | 2.0259 | 5130 |
| paymentexchange:Pay (tx) | 2/2 | 2.2710 | 0.1216 | 0.1079 | 2.0415 | 5272 |
| paymentexchange:Receipt (query) | 2/2 | 0.1082 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3641 | 0.2261 | 0.1067 | 2.0300 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.1081 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1060 | 0.0000 | 0.0000 | 0.0000 | 0 |

# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=LB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.066s`
- **PaymentExchange Register + Fund Setup:** `7.847s`
- **Total Setup Time:** `7.913s`
- **All Smart Contract Workflows Wall Time:** `51.451s`
- **Total End-to-End Experiment Time:** `59.799s`
- **Client<->Gateway Bandwidth:** `0.0484 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.625 | 4.608 | 4.608 | 4.643 | 4.643 |
| channel | 2/2 | 6.976 | 6.945 | 6.945 | 7.007 | 7.007 |
| fair-exchange-dvp | 2/2 | 7.061 | 7.058 | 7.058 | 7.064 | 7.064 |
| fair-exchange-htlc | 2/2 | 4.675 | 4.655 | 4.655 | 4.695 | 4.695 |
| payment | 2/2 | 2.381 | 2.380 | 2.380 | 2.382 | 2.382 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2656 | 0.1279 | 0.1063 | 2.0313 | 4264 |
| basic:ReadAsset (query) | 2/2 | 0.1058 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2496 | 0.1135 | 0.1067 | 2.0293 | 4264 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2698 | 0.1262 | 0.1076 | 2.0359 | 5254 |
| paymentexchange:Asset (query) | 2/2 | 0.1069 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1077 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2909 | 0.1326 | 0.1072 | 2.0510 | 5570 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2804 | 0.1345 | 0.1132 | 2.0323 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2760 | 0.1229 | 0.1079 | 2.0450 | 5753 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2862 | 0.1243 | 0.1074 | 2.0544 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2776 | 0.1291 | 0.1080 | 2.0404 | 4957 |
| paymentexchange:Offer (query) | 2/2 | 0.1150 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2809 | 0.1262 | 0.1146 | 2.0400 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2691 | 0.1288 | 0.1073 | 2.0330 | 5128 |
| paymentexchange:Pay (tx) | 2/2 | 2.2697 | 0.1238 | 0.1072 | 2.0385 | 5274 |
| paymentexchange:Receipt (query) | 2/2 | 0.1083 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3689 | 0.2259 | 0.1077 | 2.0337 | 4127 |
| paymentexchange:Swap (query) | 2/2 | 0.1119 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1060 | 0.0000 | 0.0000 | 0.0000 | 0 |

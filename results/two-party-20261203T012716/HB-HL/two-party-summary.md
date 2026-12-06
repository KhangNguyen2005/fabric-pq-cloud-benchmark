# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=HB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.074s`
- **PaymentExchange Register + Fund Setup:** `7.733s`
- **Total Setup Time:** `7.806s`
- **All Smart Contract Workflows Wall Time:** `51.412s`
- **Total End-to-End Experiment Time:** `59.614s`
- **Client<->Gateway Bandwidth:** `0.0484 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.610 | 4.593 | 4.593 | 4.627 | 4.627 |
| channel | 2/2 | 7.028 | 6.959 | 6.959 | 7.096 | 7.096 |
| fair-exchange-dvp | 2/2 | 6.993 | 6.969 | 6.969 | 7.017 | 7.017 |
| fair-exchange-htlc | 2/2 | 4.665 | 4.650 | 4.650 | 4.680 | 4.680 |
| payment | 2/2 | 2.388 | 2.385 | 2.385 | 2.390 | 2.390 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2416 | 0.1103 | 0.1028 | 2.0284 | 4262 |
| basic:ReadAsset (query) | 2/2 | 0.1039 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2602 | 0.1109 | 0.1031 | 2.0461 | 4264 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.2576 | 0.1262 | 0.1026 | 2.0287 | 5252 |
| paymentexchange:Asset (query) | 2/2 | 0.1052 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1088 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2641 | 0.1165 | 0.1080 | 2.0394 | 5569 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.2972 | 0.1481 | 0.1029 | 2.0461 | 5469 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.3010 | 0.1324 | 0.1032 | 2.0653 | 5754 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2600 | 0.1154 | 0.1032 | 2.0412 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2525 | 0.1159 | 0.1034 | 2.0331 | 4957 |
| paymentexchange:Offer (query) | 2/2 | 0.1060 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2442 | 0.1126 | 0.1028 | 2.0287 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2566 | 0.1168 | 0.1035 | 2.0362 | 5128 |
| paymentexchange:Pay (tx) | 2/2 | 2.2645 | 0.1210 | 0.1030 | 2.0404 | 5273 |
| paymentexchange:Receipt (query) | 2/2 | 0.1076 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3513 | 0.2193 | 0.1029 | 2.0282 | 4128 |
| paymentexchange:Swap (query) | 2/2 | 0.1069 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1051 | 0.0000 | 0.0000 | 0.0000 | 0 |

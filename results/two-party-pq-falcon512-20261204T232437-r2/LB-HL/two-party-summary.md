# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=LB-HL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.064s`
- **PaymentExchange Register + Fund Setup:** `7.784s`
- **Total Setup Time:** `7.849s`
- **All Smart Contract Workflows Wall Time:** `51.553s`
- **Total End-to-End Experiment Time:** `59.955s`
- **Client<->Gateway Bandwidth:** `0.0839 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.649 | 4.640 | 4.640 | 4.659 | 4.659 |
| channel | 2/2 | 6.952 | 6.928 | 6.928 | 6.976 | 6.976 |
| fair-exchange-dvp | 2/2 | 7.070 | 7.060 | 7.060 | 7.080 | 7.080 |
| fair-exchange-htlc | 2/2 | 4.708 | 4.644 | 4.644 | 4.772 | 4.772 |
| payment | 2/2 | 2.388 | 2.385 | 2.385 | 2.391 | 2.391 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.2570 | 0.1149 | 0.1105 | 2.0315 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.1066 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.2764 | 0.1234 | 0.1099 | 2.0411 | 7441 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.3057 | 0.1342 | 0.1105 | 2.0609 | 8382 |
| paymentexchange:Asset (query) | 2/2 | 0.1084 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.1118 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.2719 | 0.1262 | 0.1107 | 2.0349 | 8684 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.3273 | 0.1250 | 0.1108 | 2.0914 | 8628 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.2770 | 0.1326 | 0.1124 | 2.0318 | 8866 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.2605 | 0.1174 | 0.1101 | 2.0329 | 7646 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.2629 | 0.1274 | 0.1105 | 2.0249 | 8068 |
| paymentexchange:Offer (query) | 2/2 | 0.1097 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.2749 | 0.1354 | 0.1123 | 2.0267 | 8191 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.2754 | 0.1286 | 0.1109 | 2.0357 | 8258 |
| paymentexchange:Pay (tx) | 2/2 | 2.2738 | 0.1280 | 0.1118 | 2.0338 | 8469 |
| paymentexchange:Receipt (query) | 2/2 | 0.1097 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.3621 | 0.2245 | 0.1083 | 2.0287 | 6203 |
| paymentexchange:Swap (query) | 2/2 | 0.1097 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.1078 | 0.0000 | 0.0000 | 0.0000 | 0 |

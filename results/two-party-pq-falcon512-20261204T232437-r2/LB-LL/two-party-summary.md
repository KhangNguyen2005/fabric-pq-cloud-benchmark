# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=LB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.080s`
- **PaymentExchange Register + Fund Setup:** `6.294s`
- **Total Setup Time:** `6.374s`
- **All Smart Contract Workflows Wall Time:** `45.806s`
- **Total End-to-End Experiment Time:** `52.434s`
- **Client<->Gateway Bandwidth:** `0.0944 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.122 | 4.120 | 4.120 | 4.124 | 4.124 |
| channel | 2/2 | 6.253 | 6.252 | 6.252 | 6.255 | 6.255 |
| fair-exchange-dvp | 2/2 | 6.260 | 6.260 | 6.260 | 6.260 | 6.260 |
| fair-exchange-htlc | 2/2 | 4.171 | 4.156 | 4.156 | 4.186 | 4.186 |
| payment | 2/2 | 2.093 | 2.092 | 2.092 | 2.093 | 2.093 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0551 | 0.0171 | 0.0108 | 2.0271 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.0082 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0557 | 0.0172 | 0.0109 | 2.0275 | 7442 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0860 | 0.0341 | 0.0145 | 2.0373 | 8381 |
| paymentexchange:Asset (query) | 2/2 | 0.0088 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0107 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0759 | 0.0260 | 0.0127 | 2.0359 | 8686 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0881 | 0.0241 | 0.0122 | 2.0516 | 8625 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0741 | 0.0253 | 0.0126 | 2.0360 | 8867 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0684 | 0.0191 | 0.0110 | 2.0382 | 7643 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0701 | 0.0225 | 0.0110 | 2.0364 | 8072 |
| paymentexchange:Offer (query) | 2/2 | 0.0097 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0868 | 0.0255 | 0.0122 | 2.0489 | 8192 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0819 | 0.0253 | 0.0120 | 2.0443 | 8258 |
| paymentexchange:Pay (tx) | 2/2 | 2.0771 | 0.0279 | 0.0128 | 2.0363 | 8469 |
| paymentexchange:Receipt (query) | 2/2 | 0.0116 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0689 | 0.0243 | 0.0095 | 2.0345 | 6198 |
| paymentexchange:Swap (query) | 2/2 | 0.0096 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0073 | 0.0000 | 0.0000 | 0.0000 | 0 |

# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=unshaped, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.061s`
- **PaymentExchange Register + Fund Setup:** `6.316s`
- **Total Setup Time:** `6.377s`
- **All Smart Contract Workflows Wall Time:** `45.328s`
- **Total End-to-End Experiment Time:** `51.767s`
- **Client<->Gateway Bandwidth:** `0.0550 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.091 | 4.078 | 4.078 | 4.104 | 4.104 |
| channel | 2/2 | 6.192 | 6.178 | 6.178 | 6.207 | 6.207 |
| fair-exchange-dvp | 2/2 | 6.171 | 6.167 | 6.167 | 6.175 | 6.175 |
| fair-exchange-htlc | 2/2 | 4.109 | 4.108 | 4.108 | 4.111 | 4.111 |
| payment | 2/2 | 2.096 | 2.062 | 2.062 | 2.131 | 2.131 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0367 | 0.0062 | 0.0017 | 2.0287 | 4276 |
| basic:ReadAsset (query) | 2/2 | 0.0032 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0469 | 0.0067 | 0.0017 | 2.0384 | 4277 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0694 | 0.0200 | 0.0021 | 2.0472 | 5256 |
| paymentexchange:Asset (query) | 2/2 | 0.0040 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0040 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0575 | 0.0187 | 0.0022 | 2.0366 | 5569 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0495 | 0.0122 | 0.0022 | 2.0350 | 5477 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0530 | 0.0191 | 0.0026 | 2.0312 | 5755 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0382 | 0.0102 | 0.0018 | 2.0262 | 4508 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0427 | 0.0133 | 0.0018 | 2.0275 | 4957 |
| paymentexchange:Offer (query) | 2/2 | 0.0048 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0689 | 0.0104 | 0.0016 | 2.0568 | 5078 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0479 | 0.0126 | 0.0030 | 2.0322 | 5132 |
| paymentexchange:Pay (tx) | 2/2 | 2.0769 | 0.0205 | 0.0022 | 2.0541 | 5288 |
| paymentexchange:Receipt (query) | 2/2 | 0.0068 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0859 | 0.0546 | 0.0024 | 2.0284 | 4126 |
| paymentexchange:Swap (query) | 2/2 | 0.0053 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0047 | 0.0000 | 0.0000 | 0.0000 | 0 |

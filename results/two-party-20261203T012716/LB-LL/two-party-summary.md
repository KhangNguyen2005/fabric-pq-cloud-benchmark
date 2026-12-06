# 2-Party Sequential Timing (baseline-classical, ecdsa-p256, profile=LB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.073s`
- **PaymentExchange Register + Fund Setup:** `6.349s`
- **Total Setup Time:** `6.422s`
- **All Smart Contract Workflows Wall Time:** `45.590s`
- **Total End-to-End Experiment Time:** `52.121s`
- **Client<->Gateway Bandwidth:** `0.0546 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.113 | 4.099 | 4.099 | 4.127 | 4.127 |
| channel | 2/2 | 6.232 | 6.223 | 6.223 | 6.242 | 6.242 |
| fair-exchange-dvp | 2/2 | 6.214 | 6.198 | 6.198 | 6.229 | 6.229 |
| fair-exchange-htlc | 2/2 | 4.169 | 4.142 | 4.142 | 4.196 | 4.196 |
| payment | 2/2 | 2.063 | 2.062 | 2.062 | 2.064 | 2.064 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0582 | 0.0215 | 0.0078 | 2.0287 | 4264 |
| basic:ReadAsset (query) | 2/2 | 0.0061 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0454 | 0.0144 | 0.0082 | 2.0226 | 4263 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0729 | 0.0254 | 0.0084 | 2.0391 | 5254 |
| paymentexchange:Asset (query) | 2/2 | 0.0065 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0091 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0648 | 0.0220 | 0.0091 | 2.0336 | 5569 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0760 | 0.0226 | 0.0162 | 2.0372 | 5468 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0761 | 0.0251 | 0.0098 | 2.0411 | 5756 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0569 | 0.0177 | 0.0079 | 2.0313 | 4502 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0801 | 0.0191 | 0.0086 | 2.0523 | 4958 |
| paymentexchange:Offer (query) | 2/2 | 0.0075 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0753 | 0.0251 | 0.0083 | 2.0419 | 5076 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0643 | 0.0189 | 0.0089 | 2.0364 | 5128 |
| paymentexchange:Pay (tx) | 2/2 | 2.0537 | 0.0193 | 0.0088 | 2.0256 | 5272 |
| paymentexchange:Receipt (query) | 2/2 | 0.0076 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0756 | 0.0232 | 0.0080 | 2.0439 | 4128 |
| paymentexchange:Swap (query) | 2/2 | 0.0088 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0458 | 0.0000 | 0.0000 | 0.0000 | 0 |

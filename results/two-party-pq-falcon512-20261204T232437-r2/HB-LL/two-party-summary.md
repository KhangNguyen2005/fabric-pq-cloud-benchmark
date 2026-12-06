# 2-Party Sequential Timing (pq-unaggregated, falcon512, profile=HB-LL, rounds=2)

## 1. Setup & Total Experiment Time

- **Connect 2 party Gateways + Admin:** `0.066s`
- **PaymentExchange Register + Fund Setup:** `6.225s`
- **Total Setup Time:** `6.291s`
- **All Smart Contract Workflows Wall Time:** `45.347s`
- **Total End-to-End Experiment Time:** `51.847s`
- **Client<->Gateway Bandwidth:** `0.0954 Mb/s`

## 2. End-to-End Workflow Timing (2 Parties)

| Workflow | Rounds Verified | Mean (s) | Min (s) | p50 (s) | p95 (s) | Max (s) |
|---|---:|---:|---:|---:|---:|---:|
| asset-transfer | 2/2 | 4.088 | 4.087 | 4.087 | 4.089 | 4.089 |
| channel | 2/2 | 6.186 | 6.163 | 6.163 | 6.209 | 6.209 |
| fair-exchange-dvp | 2/2 | 6.182 | 6.144 | 6.144 | 6.220 | 6.220 |
| fair-exchange-htlc | 2/2 | 4.148 | 4.133 | 4.133 | 4.164 | 4.164 |
| payment | 2/2 | 2.065 | 2.064 | 2.064 | 2.067 | 2.067 |

## 3. Per-Smart-Contract Step Timing & Sizes

| Contract : Function | Valid | Mean Total (s) | Mean Endorse (s) | Mean Submit (s) | Mean CommitWait (s) | Mean Tx Bytes |
|---|---:|---:|---:|---:|---:|---:|
| basic:CreateAsset (setup) | 2/2 | 2.0334 | 0.0108 | 0.0040 | 2.0185 | 7442 |
| basic:ReadAsset (query) | 2/2 | 0.0054 | 0.0000 | 0.0000 | 0.0000 | 0 |
| basic:TransferAsset (tx) | 2/2 | 2.0456 | 0.0081 | 0.0039 | 2.0336 | 7443 |
| paymentexchange:AcceptOffer (tx) | 2/2 | 2.0664 | 0.0161 | 0.0042 | 2.0461 | 8380 |
| paymentexchange:Asset (query) | 2/2 | 0.0072 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Channel (query) | 2/2 | 0.0063 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:ClaimChannel (tx) | 2/2 | 2.0730 | 0.0166 | 0.0042 | 2.0521 | 8681 |
| paymentexchange:ClaimSwap (tx) | 2/2 | 2.0782 | 0.0136 | 0.0041 | 2.0599 | 8630 |
| paymentexchange:CooperativeClose (tx) | 2/2 | 2.0443 | 0.0160 | 0.0046 | 2.0232 | 8865 |
| paymentexchange:CreateAsset (setup) | 2/2 | 2.0555 | 0.0099 | 0.0039 | 2.0417 | 7646 |
| paymentexchange:LockSwap (tx) | 2/2 | 2.0562 | 0.0136 | 0.0042 | 2.0383 | 8068 |
| paymentexchange:Offer (query) | 2/2 | 0.0064 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:OpenChannel (tx) | 2/2 | 2.0570 | 0.0152 | 0.0090 | 2.0294 | 8188 |
| paymentexchange:OpenOffer (tx) | 2/2 | 2.0416 | 0.0130 | 0.0042 | 2.0243 | 8257 |
| paymentexchange:Pay (tx) | 2/2 | 2.0545 | 0.0182 | 0.0040 | 2.0323 | 8470 |
| paymentexchange:Receipt (query) | 2/2 | 0.0077 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:Register (setup) | 3/3 | 2.0476 | 0.0149 | 0.0041 | 2.0282 | 6203 |
| paymentexchange:Swap (query) | 2/2 | 0.0061 | 0.0000 | 0.0000 | 0.0000 | 0 |
| paymentexchange:TotalSupply (query) | 1/1 | 0.0070 | 0.0000 | 0.0000 | 0.0000 | 0 |

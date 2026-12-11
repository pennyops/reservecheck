# Key-exposure check: krakenBTC (2 addresses in DefiLlama list)

Checked 2 addresses, 2026-12-11 22:36Z, public chain data (blockstream.info / mempool.space).

- Total balance: 12,426.96 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 0.00 BTC (0.0%)
- Behind hidden keys (never spent): 12,426.96 BTC
- Change-to-self: 3/4 recent spends pay change back to the address they spent from
- Distinct public keys seen: 1; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1q56p075cgup705urqy2w8hwggcf7h7k039afh0g | 12,426.9613 | 0 | no |  | 0/0 |
| bc1qqwf6hexnnswmj6yuhz5xyj20frtp8exv7mclck | 0.0000 | 14 | yes | single key (P2WPKH) | 3/4 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

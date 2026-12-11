# Key-exposure check: Tether bitcoin reserve (bc1qjasf9z3h.., labeled "Tether: Bitcoin Reserves" by Arkham and press)

Checked 1 addresses, 2026-12-11 10:24Z, public chain data (blockstream.info / mempool.space).

- Total balance: 96,932.41 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 96,932.41 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 5/5 recent spends pay change back to the address they spent from
- Distinct public keys seen: 5; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1qjasf9z3h7w3jspkhtgatgpyvvzgpa2wwd2lr0eh5tx44reyn2k7sfc27a4 | 96,932.4070 | 204 | yes | 3-of-5 multisig | 5/5 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

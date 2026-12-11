# Key-exposure check: HTX (7 BTC addresses in the Nov 1 2026 PoR snapshot, huobiapi/Tool-Node.js-VerifyAddress)

Checked 7 addresses, 2026-12-11 22:15Z, public chain data (blockstream.info / mempool.space).

- Total balance: 7,893.86 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 7,893.86 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 56/89 recent spends pay change back to the address they spent from
- Distinct public keys seen: 9; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| 143gLvWYUojXaWZRrxquRKpVNTkhmr415B | 5,959.7030 | 390 | yes | single key (P2PKH) | 17/17 |
| 12qTdZHx6f77aQ74CPCZGSY47VaRwYjVD8 | 970.8076 | 12 | yes | single key (P2PKH) | 9/9 |
| 1LXzGrDQqKqVBqxfGDUyhC6rTRBN5s8Sbj | 829.6772 | 21 | yes | single key (P2PKH) | 9/9 |
| 12AxQ3mM2rwY2mwLa5qNVY65uHoQGfvSVF | 80.5541 | 34 | yes | single key (P2PKH) | 0/1 |
| 1AQLXAB6aXSVbRMjbhSBudLf1kcsbWSEjg | 26.7376 | 144679 | yes | single key (P2PKH) | 21/21 |
| 3EpyhpDRu2wz5LtS4sPAmXaGozuxYWdRkN | 18.0000 | 2421 | yes | 2-of-3 multisig | 0/10 |
| 1HckjUpRGcrrRAtFaaCAUaGjsPx9oYmLaZ | 8.3843 | 3646302 | yes | single key (P2PKH) | 0/22 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

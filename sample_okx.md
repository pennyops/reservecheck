# Key-exposure check: OKX proof of reserves (16 legacy P2PKH addresses with published message signatures, Nov 1 2026 file)

Checked 16 addresses, 2026-12-11 06:30Z, public chain data (blockstream.info / mempool.space).

- Total balance: 72,101.00 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 72,101.00 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 2/2 recent spends pay change back to the address they spent from
- Distinct public keys seen: 1; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| 1CY7fykRLWXeSbKB885Kr4KjQxmDdvW923 | 10,000.0005 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 16rF2zwSJ9goQ9fZfYoti5LsUqqegb5RnA | 6,100.9935 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1FY6RL8Ju9b6CGsHTK68yYEcnzUasufyCe | 6,000.0002 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1BsdDaJtgFZrLfzEXvh6cD4VhtHHSHhMea | 6,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 178E8tYZ5WJ6PpADdpmmZd67Se7uPhJCLX | 6,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1Lj2mCPJYbbC2X6oYwV6sXnE8CZ4heK5UD | 6,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1LnoZawVFFQihU8d8ntxLMpYheZUfyeVAK | 5,000.0014 | 2 | yes | single key (P2PKH) | 2/2 |
| 18QUDxjDZAqAJorr4jkSEWHUDGLBF9uRCc | 3,000.0005 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 14kHu26yWkVD8qAnBfcFXHXxgquNoSpKum | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1DVTB9YKi4KNjyEbAHPp17T8R1Pp17nSmA | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1DnHx95d2t5URq2SYvVk6kxGryvTEbTnTs | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 15Exz1BAVan4Eweagy1rcPJnfyc6KJ4GvL | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1M6E6vPaYsuCb34mDNS2aepu2aJyL6xBG4 | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 13jTtHxBPFwZkaCdm6BwJMMJkqvTpBZccw | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1FfgXrQUjX5nQ4zsiLBWjvFwW61jQHCqn | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |
| 1CE8chGD6Nu8qjcDF2uR1wMKyoWb8Kyxwz | 3,000.0001 | 0 | yes | key public via signed message (PoR) | 0/0 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

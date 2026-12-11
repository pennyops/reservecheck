# Key-exposure check: Binance cold-wallet migration of Dec 6 2026 (old wallet 34xp4v.. and the 6 receiving addresses of its 6 large spends; attribution per CoinDesk)

Checked 7 addresses, 2026-12-11 10:08Z, public chain data (blockstream.info / mempool.space).

- Total balance: 255,017.39 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 0.04 BTC (0.0%)
- Behind hidden keys (never spent): 255,017.35 BTC
- Change-to-self: 0/11 recent spends pay change back to the address they spent from
- Distinct public keys seen: 1; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1qnpzv8j5q0m05s8axksa8z56mgr8h4crgpqz5mc | 66,000.0000 | 0 | no |  | 0/0 |
| bc1qthemhrvrfjprg8jgnph2pxvxl2phkznf3t77ph | 44,000.0000 | 0 | no |  | 0/0 |
| bc1q70wy90qqr4vh5js7mkull8t27uagvdhxvmaejh | 44,000.0000 | 0 | no |  | 0/0 |
| bc1qhauqjz4wae4tr4f52pjze5fwsfvq44lm4ajr8y | 40,000.0000 | 0 | no |  | 0/0 |
| bc1qjvwl8s36vpd22m7sxjfg7pencmfatspst4tpe5 | 38,000.0000 | 0 | no |  | 0/0 |
| bc1qufj6y9n2l7r738n53gydte9j65qar6ja06m33m | 23,017.3508 | 0 | no |  | 0/0 |
| 34xp4vRoCGJym3xR7yCVPFHoCNxv4Twseo | 0.0396 | 734 | yes | single key (P2WPKH) | 0/11 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

# Key-exposure check: Crypto.com (8 BTC addresses in DefiLlama's Crypto.com list)

Checked 8 addresses, 2026-12-11 22:30Z, public chain data (blockstream.info / mempool.space).

- Total balance: 24,305.82 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 24,305.82 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 15/66 recent spends pay change back to the address they spent from
- Distinct public keys seen: 14; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1qr4dl5wa7kl8yu792dceg9z5knl2gkn220lk7a9 | 24,304.1967 | 110342 | yes | single key (P2WPKH) | 1/2 |
| bc1qpy4jwethqenp4r7hqls660wy8287vw0my32lmy | 1.6160 | 250 | yes | single key (P2WPKH) | 12/12 |
| bc1qcdqj2smprre85c78d942wx5tauw5n7uw92r7wr | 0.0087 | 49042 | yes | single key (P2WPKH) | 1/1 |
| bc1q4c8n5t00jmj8temxdgcc3t32nkg2wjwz24lywv | 0.0001 | 47440 | yes | single key (P2WPKH) | 1/14 |
| 3QsGsAXQ4rqRNvh5pEW55hf3F9PEyb7rVq | 0.0001 | 13781 | yes | 2-of-3 multisig | 0/23 |
| 14m3sd9HCCFJW4LymahJCKMabAxTK4DAqW | 0.0000 | 788 | yes | single key (P2PKH) | 0/12 |
| 3LhhDLBVWBZChNQv8Dn4nDKFnCyojG1FqN | 0.0000 | 1 | yes | 2-of-3 multisig | 0/1 |
| bc1qjqy709gqpse60hdsm2d2v0dzzu7yp5dej7fdrpl2x3taccvujq4s0vzsyd | 0.0000 | 1 | yes | 2-of-3 multisig | 0/1 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

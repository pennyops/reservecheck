# Key-exposure check: BTC on Tron (BTC-TRC20) collateral, 2 addresses per Tron/HTX PoR to DefiLlama

Checked 2 addresses, 2026-12-11 22:23Z, public chain data (blockstream.info / mempool.space).

- Total balance: 2,332.51 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 2,332.51 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 16/17 recent spends pay change back to the address they spent from
- Distinct public keys seen: 2; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| 1NBX1UZE3EFPTnYNkDfVhRADvVc8v6pRYu | 2,332.5149 | 46 | yes | single key (P2PKH) | 16/16 |
| 14NEbSYdjumn9h4spMjbp3PdUpeXuM5PBZ | 0.0000 | 1 | yes | single key (P2PKH) | 0/1 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

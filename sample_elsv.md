# Key-exposure check: El Salvador national reserve (addresses from the government's public wallet page, Nov 2026 snapshot)

Checked 20 addresses, 2026-12-11 06:31Z, public chain data (blockstream.info / mempool.space).

- Total balance: 7,861.37 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 0.00 BTC (0.0%)
- Behind hidden keys (never spent): 7,861.37 BTC
- Change-to-self: 3/7 recent spends pay change back to the address they spent from
- Distinct public keys seen: 10; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| 359jBt2XuTdgk6YEz1WwhwMwrzTd7Qb3Gw | 500.0010 | 0 | no |  | 0/0 |
| 3DrHiHzfAKnne3zn8pqJdxJQhRFtW1jnMG | 500.0000 | 0 | no |  | 0/0 |
| 3Fh6QjPzfu2LWYxVYqRZ45QPTja1PrFmNC | 500.0000 | 0 | no |  | 0/0 |
| 38BSq1sUaGFxDVdqhCraRMg1Kgh4wpTbfG | 500.0000 | 0 | no |  | 0/0 |
| 3KzeoYiSFaRxPktmdoehuXRNmE1hZQM2Cp | 500.0000 | 0 | no |  | 0/0 |
| 33heTZ5DNKVeCDrknBvZnk95f7rzVYC6X4 | 500.0000 | 0 | no |  | 0/0 |
| 38czTLv6ufGFjqLgiRdaQpDduErqszgfDX | 500.0000 | 0 | no |  | 0/0 |
| 32N6ugHCwxQ7esqSY6dwmanDx2onLHCdyp | 500.0000 | 0 | no |  | 0/0 |
| 3McfTktodPWHwigfg7e9pQti4wXYKP47LW | 500.0000 | 0 | no |  | 0/0 |
| 37jS98twXbuDHMVDvZCEaAyqBngD2XmKTr | 500.0000 | 0 | no |  | 0/0 |
| 3544w8kqR1SFKwysmidDz4LHrLJv58rP4o | 500.0000 | 0 | no |  | 0/0 |
| 39bEbJWGAYjpRvoJfDUEY4cQaFtJgDgdvH | 500.0000 | 0 | no |  | 0/0 |
| 38PKBmzVrmuiGnSMzSsLGXUXP61LCf1t9T | 500.0000 | 0 | no |  | 0/0 |
| 3ExoWb4ZwU5F8rRHGfQdeqLtK2AgP4jjwt | 500.0000 | 0 | no |  | 0/0 |
| 3QUddmvT36K4edS9AsKGHydygM8MavXSbc | 500.0000 | 0 | no |  | 0/0 |
| 3KXKHH5hhiYkx9nfJdUxZL3ivrVSnQNfKz | 270.6890 | 0 | no |  | 0/0 |
| 3ARCzX8kjALXjfnAhEbyfqXLiRUpNJJfa3 | 90.1907 | 0 | no |  | 0/0 |
| 3QhNpAuMJjN6WJNWmHuZQHyBcTxrrWpS5g | 0.4935 | 0 | no |  | 0/0 |
| 3Ky5QojgyfdfaQ7hoPQfio4BCLtavsPqsB | 0.0000 | 204 | yes | 3-of-5 multisig | 0/2 |
| 32ixEdVJWo3kmvJGMTZq5jAQVZZeuwnqzo | 0.0000 | 853 | yes | 3-of-5 multisig | 3/5 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

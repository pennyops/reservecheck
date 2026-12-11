# Key-exposure check: Deribit (17 BTC addresses in DefiLlama's Deribit list, sourced from Deribit's proof-of-reserves post)

Checked 17 addresses, 2026-12-11 22:20Z, public chain data (blockstream.info / mempool.space).

- Total balance: 43,407.22 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 43,407.22 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 90/138 recent spends pay change back to the address they spent from
- Distinct public keys seen: 21; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1qws342rlkhszh58rtn35zrw7w076puz83gkcufy | 41,677.0002 | 379 | yes | single key (P2WPKH) | 11/11 |
| bc1qa3phj5uhnuauk6r62cku6r6fl9rawqx4n6d690 | 873.4960 | 56523 | yes | single key (P2WPKH) | 6/6 |
| bc1qnecufhyxp2dlymcs63asygydjs9x2k55scuc5s | 572.5563 | 1179 | yes | single key (P2WPKH) | 13/14 |
| bc1q78c4tk53hx28ladm3j7cn8x7yw6gnh38ur8j47 | 192.4447 | 7296 | yes | single key (P2WPKH) | 23/23 |
| bc1qf6lm99tp5p27hsmyskve236nsv32lnfwt4h8wk | 91.7208 | 6553 | yes | single key (P2WPKH) | 10/10 |
| 1932eKraQ3Ad9MeNBHb14WFQbNrLaKeEpT | 0.0006 | 4 | yes | single key (P2PKH) | 3/4 |
| 1MDq7zyLw6oKichbFiDDZ3aaK59byc6CT8 | 0.0002 | 75 | yes | single key (P2PKH) | 0/14 |
| 35WHp4Hid61peyH4tuhNunwRj2gtNB41Lo | 0.0002 | 15 | yes | 3-of-5 multisig | 1/2 |
| 1MdrdcEzfiJdvs6eVSwUx6bWboPX8if5U3 | 0.0001 | 31 | yes | single key (P2PKH) | 1/4 |
| 13JJ1nxDeX5fMsDeyGHiLoK8rF2ayGq1cX | 0.0000 | 2 | yes | single key (P2PKH) | 1/2 |
| 14HeA1YRUiJGb95HVpVTBuavMUBYGk6y7R | 0.0000 | 1022 | yes | single key (P2PKH) | 0/10 |
| 34ZHV8dd6uucEUABUydWpKi6F4qKQntEUf | 0.0000 | 10 | yes | single key (P2WPKH) | 0/4 |
| bc1q2qkuk5hr6yjw2jshtrfqw29tyy3x62rqk3ep6x | 0.0000 | 8 | yes | single key (P2WPKH) | 0/8 |
| bc1qdk5y6mztxustg20zqgtfn88cec3f9u8la7dk4f | 0.0000 | 4 | yes | single key (P2WPKH) | 0/1 |
| bc1qrmuxak470z7zch5f3gz05dc6h4ngwqdq4wx80w | 0.0000 | 4 | yes | single key (P2WPKH) | 0/2 |
| bc1qtq5zfllw9fs9w6stnfgalf9v59fgrcxxyawuvm | 0.0000 | 1573 | yes | single key (P2WPKH) | 11/12 |
| bc1qzwhw94uldd3c8736lsxrda6t6x56030f8zk8nr | 0.0000 | 77 | yes | single key (P2WPKH) | 10/11 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

# Key-exposure check: Twenty One Capital disclosed addresses (xxi.mempool.space wallet list, 13 addresses)

Checked 13 addresses, 2026-12-11 10:12Z, public chain data (blockstream.info / mempool.space).

- Total balance: 44,034.25 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 88.38 BTC (0.2%)
- Behind hidden keys (never spent): 43,945.87 BTC
- Change-to-self: 8/19 recent spends pay change back to the address they spent from
- Distinct public keys seen: 34; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| 3FsDiWdG76meMpdCLbVV4dUXhrFyaLrtxL | 27,437.3617 | 0 | no |  | 0/0 |
| 38rFtDdFpXc4y6XPbSnNd2UvveEt5Xms2E | 16,116.3168 | 0 | no |  | 0/0 |
| 3R2b6zwkFzQrpuccYF2nymhyrgBnjBEhZH | 392.1943 | 0 | no |  | 0/0 |
| 3MEa4sPyGLCf2xQR5k68gUsxYSosJ6UhJh | 88.3772 | 2 | yes | single key (P2WPKH) | 0/2 |
| 3HNFTegz1nSDjoq8iepW5wMxDZCcVq1VuC | 0.0001 | 1 | yes | single key (P2WPKH) | 0/1 |
| 37GgrfZcywSLuBpQDf1t6aJicWzHRf2GFB | 0.0000 | 1 | yes | single key (P2WPKH) | 0/1 |
| bc1q8qpfmpf6hcu3tgfvp8dgtf534rws8uhsl9vtk6p2f3r2gnqdz5sqxmty6q | 0.0000 | 7 | yes | 3-of-5 multisig | 3/4 |
| bc1q4uccuzje5y77tajhgguzj3dut0rjkkq6thym8u2xvqhqn4zykrlsfsyhvl | 0.0000 | 2 | yes | 3-of-5 multisig | 0/1 |
| bc1qpzt4m58zzqgp84ktyuj5tz8g8k8ssg2g2d5eeerwhx4gxulqq5mqjzm5gc | 0.0000 | 4 | yes | 3-of-5 multisig | 1/2 |
| bc1qzup4k7zn9jur7a8kz0dnaernzyf60h8ez6s9cpmp23wfw5djhvusd4p0v3 | 0.0000 | 6 | yes | 3-of-5 multisig | 2/3 |
| bc1qp7ngy8fdevakrqd98z0j27cl6vmeemtn9tc7mrsulcg8g3g52lkq92ulqr | 0.0000 | 5 | yes | 3-of-5 multisig | 1/2 |
| bc1qu02a3xq593j3t8ulrjsrtswgje236qn4up57h0245c8ngp03fl8qdnaaz9 | 0.0000 | 4 | yes | 3-of-5 multisig | 1/2 |
| 33muLjkXciJSLbpKLdiwAYasSdJvo7Rro3 | 0.0000 | 1 | yes | single key (P2WPKH) | 0/1 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

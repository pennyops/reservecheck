# Key-exposure check: Upbit cold wallet 1Ay8vMC7.. (labeled Upbit cold storage by Bitcoin.com, Jul 2026) and the 12 addresses it paid >=100 BTC on Dec 10 2026

Attribution: only 1Ay8vMC7.. carries a public Upbit label. The 11 never-spent vaults received 86,890 BTC from it on Dec 10 and hold 186,000 BTC in total; where their other inputs came from is not checked here.

Checked 13 addresses, 2026-12-11 10:28Z, public chain data (blockstream.info / mempool.space).

- Total balance: 187,448.86 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 1,448.85 BTC (0.8%)
- Behind hidden keys (never spent): 186,000.01 BTC
- Change-to-self: 26/26 recent spends pay change back to the address they spent from
- Distinct public keys seen: 2; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1q2pkj5vp7dly5pm2rkstf8u5jlwnxgr59mj5cv0 | 18,000.0053 | 0 | no |  | 0/0 |
| bc1qkwf94mh6x69qm5zms35f8m4ydh04eqlf3yqpj8 | 18,000.0001 | 0 | no |  | 0/0 |
| bc1q6fh7klxmr9c5vcj470u2f2w7rgmycn4t22ph3l | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qq3npt5y4masfl8gunne9gettsk2mjvdy8cqkyc | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qndz0s8ujsn4aqx3yqn82sjg6yvkfv7f57l3rxu | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qqppwyad27uzj9tqsh5pcrtfsaljxrqdrvg8578 | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qn9wf8p339sf6wa2ayq6anr6u7s3xj499y9qu9e | 18,000.0001 | 0 | no |  | 0/0 |
| bc1q8ltjf3g48jsaxc8zll9c729dnthxc62qk5wwxj | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qdajf0dxcrph4x969qds39dw6k3es4vtdecmq58 | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qghl4u8vggk33k2ms78cwqnkgy3d75293v8jkuw | 18,000.0001 | 0 | no |  | 0/0 |
| bc1qjv56wjwr40tjy87q04zjywkh4lzykd2rze7k29 | 6,000.0001 | 0 | no |  | 0/0 |
| bc1qfqvtnh3a7w3cmkd08ywpcnr7r0nqtrly95wqx9 | 1,448.8304 | 1 | yes | single key (P2WPKH) | 1/1 |
| 1Ay8vMC7R1UbyCCZRVULMV7iQpHSAbguJP | 0.0223 | 3771 | yes | single key (P2PKH) | 25/25 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

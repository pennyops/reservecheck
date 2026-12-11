# Key-exposure check: River proof-of-reserves list (river.com/reserves/assets, list dated Dec 5 2026)

Checked 21 addresses, 2026-12-11 10:06Z, public chain data (blockstream.info / mempool.space).

- Total balance: 33,384.32 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 532.70 BTC (1.6%)
- Behind hidden keys (never spent): 32,851.62 BTC
- Change-to-self: 41/41 recent spends pay change back to the address they spent from
- Distinct public keys seen: 5; keys reused across 2+ addresses: 0

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1q8nyl5d7vxg7lv5dp8ehx8vfgwqzatlqtg7lj5mfh0t76jlwgx6xssacw56 | 20,000.0001 | 0 | no |  | 0/0 |
| bc1q0jnn5rduy92qr6uvmzps2pgf8t9j50fm25yt2w5t28h52vxkpd8q8j6xnx | 10,000.0001 | 0 | no |  | 0/0 |
| bc1q2es0qq5dwhhjatmpu2fwnxfgh679xkzs3q4fh0aassjl5cam2dvs4n5zk6 | 500.0001 | 0 | no |  | 0/0 |
| bc1q4a4axwvm622m6gd8far0umvl5qzq5cxnnf52r0hz6cxfdzkcjntsfv3ska | 500.0001 | 0 | no |  | 0/0 |
| bc1qdvq446j24f5556t7uqh6rjxaa9h8wy5ercfjn08gaedmrv6avltsff0rtx | 500.0001 | 0 | no |  | 0/0 |
| bc1qhfd8m5qflx7nhq76zn4g6m405z0da4cz0sehwf | 377.9131 | 4813 | yes | single key (P2WPKH) | 15/15 |
| bc1qsv5j4vgrylz42ct9rw5ehmd3vvf3nc73m8sf0vy79k4tndvmpagsq9lssa | 251.6196 | 0 | no |  | 0/0 |
| bc1q4nsnh7yvlsstq8ajcrrv3t3hvfzcjtct76z3jcetvf3k0vs8y4tsyrsrys | 250.0001 | 0 | no |  | 0/0 |
| bc1qlxe77c7enkdtm3p45w7f9q0sfaqnz7tmalfl8qk4zw9pmdcjde0q6pquy5 | 250.0001 | 0 | no |  | 0/0 |
| bc1qlfpmjqfc4mwc7mz6sretkgh0utzdad9rlqrnf7jstctp4vjafp6suq66jw | 200.0001 | 0 | no |  | 0/0 |
| bc1qvujzjuxl8f644kl3as2q23zcvrv9f3ucx4sjtg470rejl20mefsslwa8hn | 200.0001 | 0 | no |  | 0/0 |
| bc1qyfmvvh97lkugufqgpeta5tukk8qn6yp8tsp2rxsu2h3u5n9a7els6xdejq | 200.0001 | 0 | no |  | 0/0 |
| bc1q7apv8nakrja4426620my3qym9hq0et8nyw0csrxvc62lmkx7ecfqk2ecuu | 100.0012 | 5 | yes | 3-of-3 multisig | 4/4 |
| bc1qynygs8d3ju9cpum9pepmh94qk57tf67paka78g | 54.7871 | 163929 | yes | single key (P2WPKH) | 22/22 |
| bc1q3xmz2xkk922cu2yt6c22h9d0jdqyyey6x5dxcplk5mk67fd0tvvqr9e6pv | 0.0001 | 0 | no |  | 0/0 |
| bc1q3yg4yc0r7eze904qdzd3dns3tjukq52t7c2zl0frw7sm5x2508vqqesvwa | 0.0001 | 0 | no |  | 0/0 |
| bc1q8avkn0ug2y70q8c93yhpd6ey2mkt5f48wmvkhcst6sta7vsk7y2slkkg56 | 0.0001 | 0 | no |  | 0/0 |
| bc1qcvqv4vam9fzusk2yrc538djlwcgsufyzxtdx4yvcfq4zu4rz3f9s2pe47q | 0.0001 | 0 | no |  | 0/0 |
| bc1qp474lscu6nv55s05lj2tjt2f7lkcuzz9xnjdk3dret5jy32ctp7q8r2n7h | 0.0001 | 0 | no |  | 0/0 |
| bc1qy2986wsghm224tcrgp2slkzfux5j6tytz6nftkaalc8d5ac4mvwqvh55lk | 0.0001 | 0 | no |  | 0/0 |
| bc1qyp3wf3z8hxyfgltvz3wh8e2me9rhaqg49c8excg04pqn8vf93zcsskplzj | 0.0001 | 0 | no |  | 0/0 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

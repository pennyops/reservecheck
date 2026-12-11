# Key-exposure check: Gate (14 BTC addresses in DefiLlama's Gate list, added Oct 22 2026)

Checked 14 addresses, 2026-12-11 22:24Z, public chain data (blockstream.info / mempool.space).

- Total balance: 23,916.23 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 23,916.23 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 124/133 recent spends pay change back to the address they spent from
- Distinct public keys seen: 18; keys reused across 2+ addresses: 0

## Funded after a test spend revealed the key (<=3 spends, most of the balance arrived later)

- 1ECeVF6wfbiihCRrrpRnkbwrWsZfYmixMG: first spend at block 647,908, then 1,838.75 BTC arrived; balance 1,838.75 BTC. Prove control on a sibling address and fund one that has never spent.
- 38PFUcFi7o7RVYYJjWCodU9t9yiQ9Qt8Gw: first spend at block 944,196, then 911.00 BTC arrived; balance 861.01 BTC. Prove control on a sibling address and fund one that has never spent.

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| 162bzZT2hJfv5Gm3ZmWfWfHJjCtMD6rHhw | 13,844.4539 | 915 | yes | single key (P2PKH) | 6/6 |
| 3HroDXv8hmzKRtaSfBffRgedKpru8fgy6M | 5,285.3623 | 99 | yes | 2-of-3 multisig | 12/12 |
| 1ECeVF6wfbiihCRrrpRnkbwrWsZfYmixMG | 1,838.7515 | 1 | yes | single key (P2PKH) | 0/1 |
| 14kmvhQrWrNEHbrSKBySj4qHGjemDtS3SF | 971.2056 | 32 | yes | single key (P2PKH) | 15/15 |
| 38PFUcFi7o7RVYYJjWCodU9t9yiQ9Qt8Gw | 861.0099 | 2 | yes | 3-of-5 multisig | 2/2 |
| 1G47mSr3oANXMafVrR8UC4pzV7FEAzo3r9 | 488.1560 | 1357842 | yes | single key (P2PKH) | 22/22 |
| 1HpED69tpKSaEaWpY3Udt1DtcVcuCUoh2Y | 469.4690 | 16 | yes | single key (P2PKH) | 2/2 |
| 1EkkGXR7dTbZbrKFKoe6YEP4gj4GzMeKvw | 117.5264 | 1249 | yes | single key (P2PKH) | 20/20 |
| 1MEPB525tEHRFLdq6aR8d2t8jaaRQj2iWX | 29.0660 | 161 | yes | single key (P2PKH) | 15/15 |
| bc1phqnz3j2a6dh2srwmfv9mnznvv68fxvhu0u683nmhe6v52fagtcsqlmrtge | 5.0100 | 0 | yes | taproot (output key public from creation) | 0/0 |
| 1L1SN3BxXaXEAzzGcWqjF9svxmN6F2mBoR | 3.9769 | 54 | yes | single key (P2PKH) | 11/11 |
| 16G1xYBbiNG78LSuZdMqp6tux5xvVp9Wxh | 2.2410 | 92375 | yes | single key (P2PKH) | 12/12 |
| 1FLKsCiEsABS7LysfDA8R181TQ6eLjoxPv | 0.0032 | 10669 | yes | single key (P2PKH) | 7/15 |
| 1FhncfokiSDagazXbuVqKQ6ew4oyDmAzhG | 0.0000 | 0 | no |  | 0/0 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

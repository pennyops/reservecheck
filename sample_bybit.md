<!-- 1DLeNApsHNNzUMNZJVoXeyEY5sdp8vzx3w failed: Unterminated string starting at: line 1 column 1162468 (char 1162467) -->
# Key-exposure check: Bybit (21 wallets in the May 27 2026 Hacken PoR report, via LatticeScan list)

Checked 20 addresses, 2026-12-11 14:30Z, public chain data (blockstream.info / mempool.space).

- Total balance: 34,837.51 BTC
- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): 34,837.51 BTC (100.0%)
- Behind hidden keys (never spent): 0.00 BTC
- Change-to-self: 137/177 recent spends pay change back to the address they spent from
- Distinct public keys seen: 20; keys reused across 2+ addresses: 0

## Funded after a test spend revealed the key (<=3 spends, most of the balance arrived later)

- bc1q0npwm7hphq4w3pn0m4nr5hmum2sdg725edylgn: first spend at block 927,430, then 9,000.00 BTC arrived; balance 9,000.00 BTC. Prove control on a sibling address and fund one that has never spent.
- bc1qqc0h2sxt9lvrsqt90rtpjqnjj7qcwv457g28h2: first spend at block 927,430, then 8,900.00 BTC arrived; balance 8,900.00 BTC. Prove control on a sibling address and fund one that has never spent.
- bc1qknl6p2cmw30cyx3fz4sdvjjqf6sj682qndcerk: first spend at block 948,166, then 900.00 BTC arrived; balance 900.00 BTC. Prove control on a sibling address and fund one that has never spent.

## Per address

| address | BTC | spends | revealed | script | change-to-self |
|---|---:|---:|---|---|---|
| bc1qr7dl0rtnfvzkfqrvctpk068c8zluknkzapwhe9 | 9,000.0033 | 12 | yes | single key (P2WPKH) | 1/1 |
| bc1q0npwm7hphq4w3pn0m4nr5hmum2sdg725edylgn | 9,000.0020 | 1 | yes | single key (P2WPKH) | 1/1 |
| bc1qqc0h2sxt9lvrsqt90rtpjqnjj7qcwv457g28h2 | 8,900.0019 | 1 | yes | single key (P2WPKH) | 1/1 |
| 14ug9BVtGnxY8ezvd5cr1PXHeXBYXkpsdw | 1,465.0067 | 41 | yes | single key (P2PKH) | 13/13 |
| 12rFmDggwCNrRL6vuPEjzCDSskTRPjDajP | 1,440.0084 | 41 | yes | single key (P2PKH) | 13/13 |
| bc1q2qqqt87kh33s0er58akh7v9cwjgd83z5smh9rp | 1,300.4662 | 267 | yes | single key (P2WPKH) | 11/11 |
| 1Ko6Sbu8VgZaQNZMfRgNjR8zVzVN9wL7aX | 1,275.0074 | 45 | yes | single key (P2PKH) | 15/15 |
| 139RYdfv7vNtbnK88juMR3s4pgwvB4db9Y | 955.0097 | 11 | yes | single key (P2PKH) | 9/9 |
| bc1qknl6p2cmw30cyx3fz4sdvjjqf6sj682qndcerk | 900.0012 | 1 | yes | single key (P2WPKH) | 1/1 |
| 1GrwDkr33gT6LuumniYjKEGjTLhsL5kmqC | 291.0525 | 431196 | yes | single key (P2PKH) | 12/12 |
| 1LrsskS2hmLvevKiqASDymS8xRmJ7Gp83u | 245.0052 | 56 | yes | single key (P2PKH) | 18/18 |
| 1Nb9NUVWpjruzafXh2uKK5v5xxEEL1hPrH | 32.9848 | 38373 | yes | single key (P2PKH) | 13/13 |
| 1P7o14PYsuiaj57DUDWoeD8f36fsc4VgVf | 32.9245 | 207 | yes | single key (P2PKH) | 9/13 |
| 1KHch51TT2eazxYkUXtr38GXtPTjf8Mue | 0.0100 | 1 | yes | single key (P2PKH) | 1/1 |
| bc1q7enk8z5gkuzk2sla4vnmzh5qq8jq6wptx0pty5 | 0.0099 | 1 | yes | single key (P2WPKH) | 1/1 |
| bc1qpz86ltanq6042k36rs0yl0wjpd6tgu8fwckan7 | 0.0099 | 1 | yes | single key (P2WPKH) | 1/1 |
| bc1qmv30sf5tnlx52x6vszl0gmey7vae6elzpm2zxw | 0.0099 | 1 | yes | single key (P2WPKH) | 1/1 |
| 12XZMdaAGmcHf4ocFSqpd8jFd1WH7RHUPs | 0.0000 | 38104 | yes | single key (P2PKH) | 0/25 |
| 1HDnsptgeJ6fYFHCgd1TFzLSRpuVcV51GL | 0.0000 | 40 | yes | single key (P2PKH) | 16/17 |
| 16jVbMCcqq1deKrMB3esL2HPso7kvqUsec | 0.0000 | 51 | yes | single key (P2PKH) | 0/10 |

Method: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.

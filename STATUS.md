# Custody watch

Last run: 2026-12-16 02:18 UTC. Updated daily by `.github/workflows/watch.yml` (public chain data, blockchain.info).

## WBTC proof-of-reserve (108 P2WSH, live API list Dec 13 2026)

New vaults after the Dec 12 roll. The first spend from any of them shows whether they reuse the old shared keys.

- Addresses: 108
- Balance: 117,803.20 BTC
- Ever spent from (script revealed): 0 of 108
- First spends since last run: 0
- Balance changes of 1 BTC or more since last run: 0

## Upbit vaults (Dec 10 2026 drain destinations)

Destinations of the Dec 10 Upbit move; none had spent when listed.

- Addresses: 11
- Balance: 186,000.01 BTC
- Ever spent from (script revealed): 0 of 11
- First spends since last run: 0
- Balance changes of 1 BTC or more since last run: 0

## Coinbase cold vaults with revealed keys

Coinbase says its cold wallets move to one-time keys by Jan 19 2027. A drop to ~0 here means these moved.

- Addresses: 11
- Balance: 28,763.20 BTC
- Ever spent from (script revealed): 11 of 11
- First spends since last run: 0
- Balance changes of 1 BTC or more since last run: 0

## Largest cold addresses with revealed keys

Single addresses holding thousands of BTC behind public keys. A drop to ~0 means the holder moved off the revealed key.

- Addresses: 14
- Balance: 788,374.72 BTC
- Ever spent from (script revealed): 13 of 14
- First spends since last run: 0
- Balance changes of 1 BTC or more since last run: 8
  - `bc1q4j7fcl8zx5yl56j00nkqez9zf3f6ggqchwzzcs5hjxwqhsgxvavq3qfgpr`: 42,739.56 -> 42,796.52
  - `1EoGpcfUVYtLqptk2C8y31brTGfow3PJFM`: 42,091.55 -> 42,183.54
  - `1PJiGp2yDLvUgqeBsuZVCBADArNsk6XEiw`: 41,900.58 -> 41,074.58
  - `1Pzaqw98PeRfyHypfqyEgg5yycJRsENrE7`: 31,450.99 -> 32,276.99
  - `12VuUfQHTGqWDvBzm8TBad1mZBm4hjGEzN`: 15,366.12 -> 15,445.66
  - `bc1qr4dl5wa7kl8yu792dceg9z5knl2gkn220lk7a9`: 24,370.02 -> 24,367.11
  - `bc1qx2x5cqhymfcnjtg902ky6u5t5htmt7fvqztdsm028hkrvxcl4t2sjtpd9l`: 21,578.82 -> 21,606.15
  - `bc1qws342rlkhszh58rtn35zrw7w076puz83gkcufy`: 42,677.00 -> 41,327.00

| Address | Label | BTC | Change since last run |
|---|---|---:|---:|
| `bc1qgdjqv0..vw97` | Bitfinex cold (explorer tag) | 157,010 | +0 |
| `bc1ql49yda..59v2` | Robinhood cold, single key (BitInfoCharts tag) | 140,850 | +0 |
| `bc1qjasf9z..27a4` | Tether reserve (published) | 96,932 | +0 |
| `3LYJfcfHPX..zexb` | unlabeled 68k BTC | 68,200 | +0 |
| `3MgEAFWu1H..5pgd` | unattributed (explorer tags conflict) | 54,305 | +0 |
| `bc1q4j7fcl..fgpr` | Coincheck cold 2-of-2 (explorer tag) | 42,797 | +57 |
| `1EoGpcfUVY..PJFM` | Bithumb cold P2PKH (Arkham tag only) | 42,184 | +92 |
| `bc1qws342r..cufy` | Deribit, single key (published list) | 41,327 | -1,350 |
| `1PJiGp2yDL..XEiw` | Binance (PoR list) | 41,075 | -826 |
| `1Pzaqw98Pe..NrE7` | Binance (PoR list) | 32,277 | +826 |
| `bc1qr4dl5w..k7a9` | Crypto.com (published list) | 24,367 | -3 |
| `bc1qx2x5cq..pd9l` | Bitbank cold 2-of-2 (Arkham tag) | 21,606 | +27 |
| `12VuUfQHTG..GEzN` | Binance (PoR list) | 15,446 | +80 |
| `1CY7fykRLW..W923` | OKX (key revealed by signed PoR message) | 10,000 | +0 |

## Top 100 addresses dormant 5+ years (BitInfoCharts list, Dec 13 2026)

About 935k BTC that has not moved in 5+ years (Mt. Gox hack, seized coins, early miners, unknown). A first spend here is news.

- Addresses: 100
- Balance: 934,626.53 BTC
- Ever spent from (script revealed): 11 of 100
- First spends since last run: 0
- Balance changes of 1 BTC or more since last run: 0

| Address | Label | BTC | Change since last run |
|---|---|---:|---:|
| `1FeexV6bAH..b6uF` | #1 79,957 BTC (MtGox-Hack) | 79,957 | +0 |
| `bc1qa5wkga..9hz6` | #2 69,370 BTC (SilkRoad-FBI-Confiscated) | 69,370 | +0 |
| `1LdRcdxfbS..EQeC` | #3 53,880 BTC | 53,880 | +0 |
| `1AC4fMwgY8..dmtA` | #4 51,830 BTC | 51,830 | +0 |
| `1LruNZjwam..c5os` | #5 44,000 BTC | 44,000 | +0 |
| `bc1q7ydrtd..jkug` | #6 36,000 BTC (UK-Gov-Confiscated) | 36,000 | +0 |
| `bc1qx9t2l3..drp4` | #7 31,643 BTC (Binance-Pool) | 31,643 | +0 |
| `12ib7dApVF..N1dr` | #8 31,000 BTC | 31,000 | +0 |
| `12tkqA9xSo..Bqkv` | #9 28,151 BTC | 28,151 | +0 |
| `17rm2dvb43..eNRn` | #10 20,008 BTC | 20,008 | +0 |
| `1PeizMg76C..5zGW` | #11 19,414 BTC | 19,414 | +0 |
| `1GR9qNz7zg..ieCG` | #12 15,746 BTC | 15,746 | +0 |
| `bc1q4vxn43..8lwa` | #13 13,003 BTC (UK-Gov-Confiscated) | 13,003 | +0 |
| `1F34duy2ee..AyWC` | #14 10,771 BTC | 10,771 | +0 |
| `1Q8QR5k32h..hdv9` | #15 10,217 BTC (Binance-Pool) | 10,217 | +0 |
| `bc1qsxdxm0..hhtq` | #16 10,002 BTC | 10,002 | +0 |
| `1Ki3WTEEqT..dCXT` | #17 10,000 BTC | 10,000 | +0 |
| `1CY7fykRLW..W923` | #18 10,000 BTC (OKX) | 10,000 | +0 |
| `1P9fAFAsSL..y9N8` | #19 9,425 BTC | 9,425 | +0 |
| `1HLvaTs3zR..XYJT` | #20 9,260 BTC | 9,260 | +0 |
| `167ZWTT8n6..vmHg` | #21 8,999 BTC | 8,999 | +0 |
| `18zuLTKQnL..if2b` | #22 8,021 BTC | 8,021 | +0 |
| `3PWn1AGqo8..ziFU` | #23 8,000 BTC | 8,000 | +0 |
| `198aMn6ZYA..g3Hi` | #24 8,000 BTC | 8,000 | +0 |
| `15Z5YJaaNS..u6RX` | #25 7,941 BTC | 7,941 | +0 |
| `bc1qk2q9pt..ys2h` | #26 7,500 BTC | 7,500 | +0 |
| `13eEt6myAo..6ApH` | #27 7,000 BTC | 7,000 | +0 |
| `1DzjE3ANaK..vwsf` | #28 7,000 BTC | 7,000 | +0 |
| `1FJuzzQFVM..mSCF` | #29 6,999 BTC | 6,999 | +0 |
| `186XqVoL7T..7raY` | #30 6,977 BTC | 6,977 | +0 |
| `1Ac2JdpQ5c..35ft` | #31 6,878 BTC | 6,878 | +0 |
| `1AYLzYN7SG..6Bw6` | #32 6,512 BTC | 6,512 | +0 |
| `1NpZcfBnaJ..VsuE` | #33 6,507 BTC | 6,507 | +0 |
| `1JxmKkNK1b..adJb` | #34 6,316 BTC | 6,316 | +0 |
| `1LBBmkr9mu..navs` | #35 6,200 BTC | 6,200 | +0 |
| `16rF2zwSJ9..5RnA` | #36 6,101 BTC (OKX) | 6,101 | +0 |
| `1FY6RL8Ju9..fyCe` | #37 6,000 BTC | 6,000 | +0 |
| `1BsdDaJtgF..hMea` | #38 6,000 BTC | 6,000 | +0 |
| `178E8tYZ5W..JCLX` | #39 6,000 BTC | 6,000 | +0 |
| `1Lj2mCPJYb..K5UD` | #40 6,000 BTC | 6,000 | +0 |
| `1DR93bfKVC..wjNt` | #41 5,600 BTC | 5,600 | +0 |
| `1BeouDc6jt..RrtC` | #42 5,075 BTC | 5,075 | +0 |
| `1ARWCREnmd..QEQS` | #43 5,000 BTC | 5,000 | +0 |
| `1DaCQDfStU..MBM9` | #44 5,000 BTC | 5,000 | +0 |
| `19z6WynrjH..1sRv` | #45 5,000 BTC | 5,000 | +0 |
| `16Jka2DrvE..RoGk` | #46 5,000 BTC | 5,000 | +0 |
| `1NQEV6T4av..WfhR` | #47 5,000 BTC | 5,000 | +0 |
| `1NJQZhzYac..LFMY` | #48 5,000 BTC | 5,000 | +0 |
| `12ytiN9oWQ..dGX1` | #49 5,000 BTC | 5,000 | +0 |
| `1Btud1pqAD..HYWC` | #50 4,900 BTC | 4,900 | +0 |
| `1BXZng4dcX..BSHo` | #51 4,900 BTC | 4,900 | +0 |
| `1BvNwfxEQw..sRXj` | #52 4,881 BTC | 4,881 | +0 |
| `bc1qudp285..e72e` | #53 4,854 BTC | 4,854 | +0 |
| `1Miy5sJZSa..DeJm` | #54 4,792 BTC | 4,792 | +0 |
| `bc1qncsa0q..klmf` | #55 4,741 BTC | 4,741 | +0 |
| `1Kq6hXXiSp..chjn` | #56 4,699 BTC | 4,699 | +0 |
| `3Pv6S8ZEcQ..zxcc` | #57 4,600 BTC | 4,600 | +0 |
| `16aEn4p6hK..1Z6n` | #58 4,503 BTC | 4,503 | +0 |
| `1MLiPwYjNA..buQ4` | #59 4,487 BTC | 4,487 | +0 |
| `18Hp8j2JMv..RFVY` | #60 4,333 BTC | 4,333 | +0 |
| `16eb495Tbi..4jed` | #61 4,322 BTC | 4,322 | +0 |
| `1JCrPqogEK..YZ8m` | #62 4,251 BTC | 4,251 | +0 |
| `124YoiaSaU..fwPj` | #63 4,166 BTC | 4,166 | +0 |
| `1GX7i8jG8D..4Uii` | #64 4,109 BTC | 4,109 | +0 |
| `1N5NqDWiLV..ChJs` | #65 4,049 BTC | 4,049 | +0 |
| `1VeMPNgEtQ..5k6S` | #66 4,000 BTC | 4,000 | +0 |
| `1ALXLVNj7y..7jyo` | #67 4,000 BTC | 4,000 | +0 |
| `1LwBdypLh3..Hqb7` | #68 4,000 BTC | 4,000 | +0 |
| `1DWB2HajYB..vCsj` | #69 3,997 BTC | 3,997 | +0 |
| `16J5dHdRbg..YJTe` | #70 3,734 BTC | 3,734 | +0 |
| `1GMFSWQQQh..ipVs` | #71 3,674 BTC | 3,674 | +0 |
| `14mPMrRm6T..eukR` | #72 3,600 BTC | 3,600 | +0 |
| `385VzfGx8g..EXW6` | #73 3,411 BTC | 3,411 | +0 |
| `bc1q6t69w9..3y8y` | #74 3,368 BTC | 3,368 | +0 |
| `1FvUkW8thc..odBx` | #75 3,350 BTC | 3,350 | +0 |
| `1Gn1GzVa88..4xW6` | #76 3,249 BTC | 3,249 | +0 |
| `1PTYXwamXX..Xhin` | #77 3,233 BTC | 3,233 | +0 |
| `16oKJMcUZk..quyU` | #78 3,215 BTC | 3,215 | +0 |
| `bc1q9kkkry..cyyf` | #79 3,196 BTC | 3,196 | +0 |
| `bc1q2at7ve..h4q4` | #80 3,150 BTC | 3,150 | +0 |
| `193zge613z..Sr6j` | #81 3,145 BTC | 3,145 | +0 |
| `1L9ipUywwE..rjvh` | #82 3,141 BTC | 3,141 | +0 |
| `bc1qlkj9jj..q3hr` | #83 3,086 BTC | 3,086 | +0 |
| `1EgH7EUfgj..dec3` | #84 3,082 BTC | 3,082 | +0 |
| `18jGeboNHt..42BG` | #85 3,069 BTC | 3,069 | +0 |
| `bc1q5xuq08..j2d4` | #86 3,037 BTC | 3,037 | +0 |
| `19HhmfxGsz..fZzB` | #87 3,000 BTC | 3,000 | +0 |
| `15DtovKcGF..yyj4` | #88 3,000 BTC | 3,000 | +0 |
| `1ArZGb5V24..739r` | #89 3,000 BTC | 3,000 | +0 |
| `1JjMoB212c..5cap` | #90 3,000 BTC | 3,000 | +0 |
| `1FDVbVJYKk..3zdj` | #91 3,000 BTC | 3,000 | +0 |
| `18QUDxjDZA..uRCc` | #92 3,000 BTC | 3,000 | +0 |
| `1MBPNZb1Ra..d61y` | #93 3,000 BTC | 3,000 | +0 |
| `1GUNPhjykr..Cs5j` | #94 3,000 BTC | 3,000 | +0 |
| `3J7Hkgtoqg..fEYX` | #95 3,000 BTC | 3,000 | +0 |
| `14kHu26yWk..pKum` | #96 3,000 BTC | 3,000 | +0 |
| `1DVTB9YKi4..nSmA` | #97 3,000 BTC | 3,000 | +0 |
| `1DnHx95d2t..TnTs` | #98 3,000 BTC | 3,000 | +0 |
| `15Exz1BAVa..4GvL` | #99 3,000 BTC | 3,000 | +0 |
| `1M6E6vPaYs..xBG4` | #100 3,000 BTC | 3,000 | +0 |

## Dormant coins that woke up (destinations)

Where long-dormant coins went on their first spend. A further move shows whether it was a key migration or a sale.

- Addresses: 1
- Balance: 3,900.91 BTC
- Ever spent from (script revealed): 0 of 1
- First spends since last run: 0
- Balance changes of 1 BTC or more since last run: 0

| Address | Label | BTC | Change since last run |
|---|---|---:|---:|
| `bc1qg7t6s7..0d98` | from 1812yXzG..NBNT (3,900.91 BTC, dormant 2020-05-24 to 2026-12-13, block 980,043) | 3,901 | +0 |


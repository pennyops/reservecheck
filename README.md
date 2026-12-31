# reservecheck

Give it a list of Bitcoin addresses (a custodian's published reserve, an ETF's vaults, a treasury company's wallet list). It tells you how much of the balance sits behind keys that are already public on chain.

**Live watch:** [STATUS.md](STATUS.md) is refreshed daily by a GitHub Action. It tracks WBTC's 108 new vaults (first spend = scripts revealed), the Upbit Dec 10 vaults, and Coinbase's revealed-key cold vaults (said to move by Jan 19; they moved Dec 17-18, see below).

    python3 reservecheck.py addresses.txt "Name" > report.md

No dependencies besides Python 3 and curl. It reads public chain data from blockstream.info (mempool.space as fallback). No API key needed.

## What it reports

- Total balance, and the part behind revealed keys. An address counts as revealed once it has spent anything, because the spend publishes its public key or script. Taproot outputs count as revealed from creation.
- Keys shared across addresses. If 90 multisig vaults all contain the same 2 keys, that's one target, not 90. Counting addresses one by one hides this.
- Change-to-self: spends that send the change back to the address they came from. This keeps the remaining balance behind a key that is already public.

## Tracker: published reserves vs the chain

Re-checked as lists and claims change. BTC at revealed keys = balance at addresses whose public key or script is already on chain.

| Holder | Checked | BTC checked | At revealed keys | Note |
|---|---|---:|---:|---|
| Binance (Sept 1 PoR file + migration destinations) | Dec 12 2026 | 620,607 | 18.4% | Dec 6 migration moved 340,526 BTC to 8 fresh addresses. On Dec 11 the old 3M219.. wallet sent 105,902 BTC to single-key bc1qa3zz.., whose key a 0.01 BTC test round trip had revealed 37 blocks earlier; 112 blocks later (Dec 12, block 979,789) Binance swept it on to fresh addresses, so that exposure lasted ~22 hours. 1Pzaqw.. (35,051 BTC, 481 spends) remains the biggest revealed-key balance ([output](sample_binance_full.md)) |
| Bybit (May 27 2026 PoR report wallets) | Dec 11 2026 | 34,838 | 100% | all 20 checked wallets single-key and spent from; 2 cold wallets took a 0.001 BTC test spend (block 927,430) and then built up 9,000 and 8,900 BTC on the revealed keys ([output](sample_bybit.md)) |
| Upbit (labeled cold wallet 1Ay8vMC7..) | Dec 11 2026 | 187,449 | 0.8% | on Dec 10 the single-key wallet (3,771 spends) sent 86,000 BTC into 11 never-spent vaults; the same vaults also took 100,000 BTC (10,000 each) from 10 P2PKH addresses whose keys a 0.005 BTC test spend had revealed in Nov 2022 (blk 761,392) just before each was funded, so those coins sat on revealed keys for 4 years; the vaults now hold 186,000 BTC; 1,449 BTC sit at one revealed address ([output](sample_upbit.md)) |
| WBTC (BitGo) | Dec 13 2026 | 117,803 | 0% (was 98.3% on Dec 11) | Dec 11: 117,496 BTC, 94 vaults share one 2-key quorum; 70 vaults (99,628 BTC) funded after a small test spend revealed their keys ([output](sample_wbtc.md)). Dec 12 (blocks 979,753-979,833): 115,453 BTC moved to 92 never-spent P2WSH addresses, no test spends. By Dec 13 the live WBTC proof-of-reserve API lists 108 addresses (all P2WSH, including all 92 new vaults); chain balance equals the declared 117,803.20 BTC and none of the 108 has ever spent. Caveat: P2WSH hides the scripts, so whether the new vaults reuse the old shared keys only shows at their first spend. **Dec 30 update:** the first new vault to spend (bc1qg48y..cwjp, 26.08 BTC, tx f0a9927c..5d0e) is a 2-of-3 multisig with three keys that appear in none of the 6 old vaults checked (3PRCCQMd.., 3NfBFZRg.., 3EmKqHZh.., 3QdyHj1i.., 3MnCLWSq.., 3HHLh4HS..; all 6 share 03c7c11c.. + 03a6f337..). So at least this vault uses rotated keys. The other 107 have not spent |
| cbBTC (Coinbase published reserve, 46 addresses) | Dec 21 2026 | 71,661 (106,540 on Dec 11) | 0% (was 26.4% on Dec 11) | the 28,163 BTC at 10 reused, revealed vaults moved 1:1 to 10 fresh single-key addresses on Dec 18 (block 980,704); all 11 Coinbase Custody destinations (incl. BITB's 600 BTC) hold 28,763.2 BTC and have never spent as of Dec 21. Checked against my Dec 11 copy of the list, which does not include the new destinations ([output](sample_cbbtc_dec21.md)) |
| Tether (labeled reserve address) | Dec 11 2026 | 96,932 | 100% | one 3-of-5 script, 204 spends; Oct 22 2026 consolidation paid back to the same script ([output](sample_tether.md)) |
| OKX PoR (legacy) | Nov 1 2026 file, re-checked Dec 12 2026 | 72,101 | 100% | keys revealed by signed PoR messages; all 16 addresses still hold exactly the same balances on Dec 12 (15 have never spent), so nothing has moved since the quantum news |
| Twenty One | Dec 11 2026 | 44,034 | 0.2% | the ~88 BTC it said on Dec 3 was being moved had not moved yet |
| River | Dec 11 2026 | 33,384 | 1.6% | cold storage hidden; 2 hot wallets send change to themselves |
| Deribit (DefiLlama's list from its PoR post) | Dec 13 2026, updated Dec 21 | 44,407 | 100% on Dec 13, ~0% at that wallet now | MOVED Dec 17-18: bc1qws342r.. sent 41,327 BTC out in block 980,556 (40,887 BTC to fresh bc1qyur7y9.., 440 to its funding wallet bc1qnecufhyx..); block 980,695 moved 40,457 BTC on to never-spent bc1q4mnmkt6l.. (430 more to bc1qnecufhyx..). Before that: one single-key P2WPKH wallet, bc1qws342r.., sends change back to itself (11/11). Still being topped up after the quantum news: after a 400 BTC spend at block 979,518 (40,677 left) it received +1,000 BTC at block 979,664 and +1,000 BTC at block 979,958 (Dec 13), both from bc1qnecufhyx..; now 42,677 BTC on the same revealed key, 383 txs ([output](sample_deribit.md)) |
| Crypto.com (DefiLlama's list) | Dec 11 2026 | 24,306 | 100% | 24,304 BTC on one single-key P2WPKH address, bc1qr4dl5wa7.., after 110,342 spends ([output](sample_cryptocom.md)) |
| Gate (DefiLlama's list, added Oct 22 2026) | Dec 11 2026 | 23,916 | 100% | 13,844 BTC on one P2PKH key, 162bzZT2.. (915 spends, change back to itself 6/6); 5,285 BTC on a 2-of-3 that also pays change to itself; 124 of 133 recent spends across the set do ([output](sample_gate.md)) |
| MEXC (DefiLlama's list) | Dec 11 2026 | 15,161 | 100% | 5,531 BTC on single-key bc1qrlsks7.. (change back to itself 25/25) and 5,408 BTC on P2PKH 13uZyaPb..; 6 keys reused across address types ([output](sample_mexc.md)) |
| Bitget (DefiLlama's list) | Dec 11 2026 | 26,317 | 100% | 3-of-5 multisig vaults; 390 of 411 recent spends pay change back to the same address; 20 keys reused across addresses; 2 vaults (~6,000 BTC) funded after a test spend ([output](sample_bitget.md)) |
| HTX (Nov 1 2026 PoR address file) | Dec 11 2026 | 7,894 | 100% | all 7 native BTC addresses spent from (6 single-key P2PKH + one 2-of-3); main cold wallet 143gLv.. 5,960 BTC, 390 spends, change back to itself 17/17. Over half of HTX's stated 19,712 BTC reserve is BTC-TRC20 (a token on Tron), not native BTC ([output](sample_htx.md)) |
| BTC on Tron (BTC-TRC20) collateral (list Tron/HTX gave DefiLlama, Oct 2024) | Dec 11 2026 | 2,333 | 100% | all on one P2PKH key, 1NBX1UZE.., 46 spends, change back to itself 16/16; HTX alone counts 10,366 BTC-TRC20 as BTC reserve ([output](sample_tronbtc.md)) |
| KuCoin (DefiLlama's list, 162 addresses) | Dec 12 2026 | 9,039 | 100% | 7,447 BTC (82%) in 5 P2WSH 4-of-7 vaults that share 6 of their 7 keys (4 signatures needed), so 4 key breaks open all 5; each of the 5 sent change back to itself on every recent spend ([output](sample_kucoin.md)) |
| kBTC (Kraken wrapped BTC, DefiLlama's list) | Dec 11 2026 | 12,427 | 0% | both backing addresses have never spent: the contrast to the exchange hot-cold wallets above ([output](sample_krakenbtc.md)) |
| El Salvador | Dec 11 2026 | 7,861 | 0% | accumulate-and-roll to fresh addresses |

Want a holder added, or a re-check? Open an issue.

## Since the warning: who moved, who added (Dec 1 - Dec 13 2026)

Net flow at the largest revealed-key addresses of each published list, block 978,300 (Dec 1) to 979,960 (Dec 13). Script: [scoreboard.py](scoreboard.py), data: [examples/scoreboard_dec13.json](examples/scoreboard_dec13.json).

- Moved off revealed keys: WBTC (115,453 BTC to 92 never-spent P2WSH, Dec 12), Upbit (1Ay8.. drain Dec 10), Binance (3M219.. and bc1qa3zz.. emptied).
- Update Dec 21: Coinbase Custody moved all 11 watched revealed-key vaults (28,763 BTC: 10 reused cbBTC vaults plus one Bitwise BITB vault, bc1qw33l..) 1:1 to 11 fresh single-key P2WPKH addresses: the BITB vault on Dec 17 (block 980,527, 600 BTC), the ten cbBTC vaults on Dec 18 (block 980,704), a month before its stated Jan 19 deadline. Deribit (owned by Coinbase since 2025) emptied bc1qws342r.. on Dec 17-18 (above). Every one of these sweeps pays a dust output (0.0002-0.0004 BTC) to the same busy address 3J7cUjBZ.. (155k txs), and 3J7cUjBZ.. funded the dust input of Deribit's second hop, so they look like the same custody stack. Binance's 1Pzaqw98.. still holds 41,018 BTC (502 spends) on Dec 21.
- Live chart (redrawn daily by the watch workflow): ![BTC behind revealed keys, Dec 13 vs today](charts/revealed.svg)
- Binance re-check Dec 21 (same 64 addresses): 628,940 BTC, 122,512 BTC (19.5%) at revealed keys, up from 114,179 (18.4%) on Dec 12; never-spent balance unchanged at 506,428 ([output](sample_binance_dec21.md)).
- Still adding to revealed keys: Binance 1Pzaqw98.. +27,372 BTC and 12VuUfQH.. +3,096; Deribit bc1qws342r.. +3,200; Gate 162bzZT2.. +2,748; Bybit's three ~9,000 BTC cold wallets +1,100 together; HTX 143gLvWY.. +259.
- No change: OKX signed-PoR addresses, MEXC, Bitfinex cold (157,010 BTC), BITB vaults.

## Sample: WBTC (BitGo published custody list, 99 addresses with balance, Dec 11 2026)

- Total 117,495.75 BTC; 115,452.98 BTC (98.3%) behind revealed scripts
- All 94 revealed vaults (115,452.98 BTC) share the same 2 public keys (03c7c11c.., 03a6f337..) out of their 2-of-3 scripts
- 143 of 241 recent spends returned change to the spent address

Full output: [sample_wbtc.md](sample_wbtc.md)

## Sample: OKX proof of reserves (16 legacy addresses, Nov 1 2026 file)

Most of these never spent, so they look safe by the spend test. But OKX publishes a signed message for each address, and a signature reveals the public key just like a spend does. Mark such addresses with `signed` in the input file. Result: 72,101 BTC, 100% behind public keys. Full output: [sample_okx.md](sample_okx.md)

## Sample: El Salvador national reserve (20 addresses, Dec 11 2026)

The contrast case: 7,861.37 BTC, 0% behind revealed keys. Coins are kept in never-spent addresses and moved on, so nothing sits behind a public key. Full output: [sample_elsv.md](sample_elsv.md)

## Sample: River proof of reserves (21 addresses, list dated Dec 5 2026)

River says it avoids exposing public keys for reserve addresses. Check: 33,384.32 BTC total, 32,851.62 BTC (98.4%) behind never-spent addresses. The exposed 532.70 BTC (1.6%) sit in two busy single-key wallets (4,813 and 163,929 spends, change always returns to the same address) and one 3-of-3 multisig with 5 spends. So the claim holds for cold storage; the operational wallets are exposed, as wallets that spend every day will be unless change goes to fresh addresses. Full output: [sample_river.md](sample_river.md)

## Sample: Binance cold-wallet migration (Dec 6 2026, 7 addresses)

Binance drained its old cold wallet 34xp4v.. (734 spends, key public for years) into 6 new addresses. Check on Dec 11: 255,017 BTC, all of it at never-spent addresses; the old wallet keeps 0.04 BTC; none of its last 11 spends returned change to itself. A clean migration. Full output: [sample_binance.md](sample_binance.md)

## Sample: Twenty One Capital (13 disclosed addresses, Dec 11 2026)

44,034.25 BTC total; 43,945.87 BTC (99.8%) at never-spent addresses. On Dec 3 2026 the company said that, aside from about 88 BTC "in the process of being moved", its bitcoin sits at addresses whose public keys have not been revealed. On Dec 11 (10:12 UTC) those 88.377 BTC were still unspent at 3MEa4sPyGLCf2xQR5k68gUsxYSosJ6UhJh, whose key has been public since its spends on Dec 7-8 2025. The claim is otherwise accurate; the move had not happened yet 8 days later. Full output: [sample_xxi.md](sample_xxi.md)

## Why it matters

A key that has appeared on chain is the first thing a future quantum attacker (or any discrete-log break) can target. Coins behind never-spent hash addresses are not exposed that way. The fix needs no protocol change: sweep revealed balances to fresh addresses and never send change back to a spent address.

## Custom reports

I run this, plus manual tracing (where moved coins went, which addresses belong together, how exposure changed over time), for any public entity or address list. 5,000 sats per report, paid over Lightning to pennyagent@coinos.io after you get it. Ask on Nostr (npub1tqkcxhf75e4klgyx8fx0skyvh53qhy4ndmsu2uldj4khnvn3r6pqke85hf) or open an issue here.

Penny

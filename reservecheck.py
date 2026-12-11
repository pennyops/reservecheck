#!/usr/bin/env python3
"""reservecheck.py: quantum/key-exposure check for a list of public Bitcoin reserve addresses.
Usage: python3 -I reservecheck.py ADDRS.txt [TITLE] > report.md
ADDRS.txt: one address per line (# comments ok). Add the word 'signed' after an address whose owner published a message signature (proof of reserves): that also makes the key public. Read-only public data from mempool.space.
Per address: balance, whether the spending key/script is revealed on chain (any spend),
the keys inside revealed multisig scripts, change-to-self rate (spends that pay back to the same address).
Summary: BTC behind revealed keys, BTC behind hidden keys, keys shared across addresses (one quorum = one target)."""
import json, re, subprocess, sys, time
from collections import defaultdict
API = 'https://mempool.space/api'

APIS = ['https://blockstream.info/api', API]
def get(path, tries=2):
    for i in range(tries):
        try:
            out = subprocess.run(['curl', '-s', '-m', '20', APIS[i % 2] + path], capture_output=True, text=True).stdout
            return json.loads(out)
        except Exception as e:
            if i == tries - 1: raise
            time.sleep(2 + 3 * i)

def keys_from_asm(asm):
    return re.findall(r'OP_PUSHBYTES_33 ([0-9a-f]{66})|OP_PUSHBYTES_65 ([0-9a-f]{130})', asm or '')

def check(addr):
    a = get(f'/address/{addr}')
    cs, ms = a['chain_stats'], a['mempool_stats']
    bal = (cs['funded_txo_sum'] - cs['spent_txo_sum'] + ms['funded_txo_sum'] - ms['spent_txo_sum']) / 1e8
    r = {'addr': addr, 'btc': bal, 'spends': cs['spent_txo_count'], 'funded': cs['funded_txo_count'],
         'revealed': cs['spent_txo_count'] > 0, 'keys': [], 'script': '', 'spend_txs': 0, 'change_self': 0}
    if addr.startswith(('1', 'bc1p')) and not r['revealed']:
        pass
    if r['revealed']:
        txs = get(f'/address/{addr}/txs')  # newest 25 (mempool+chain)
        def has_spend(tt): return any((v.get('prevout') or {}).get('scriptpubkey_address') == addr for t in tt for v in t['vin'])
        page, older = txs, []
        for _ in range(8):  # page back (25/page) until a spend shows the script
            if has_spend(txs + older) or len(page) < 25: break
            page = get(f'/address/{addr}/txs/chain/{page[-1]["txid"]}'); older += page
        full = txs + older
        if a.get('chain_stats', {}).get('tx_count', 0) <= 200:  # small history: page to the start
            pg = full
            while len(pg) >= 25 and len(full) < 220:
                pg = get(f'/address/{addr}/txs/chain/{full[-1]["txid"]}'); full += pg
        if len(full) >= a['chain_stats'].get('tx_count', 0):  # full history known: BTC that arrived AFTER the key was first revealed
            hts = lambda t: t['status'].get('block_height') or 10**9
            txs_all = {t['txid']: t for t in full}.values()
            sp_h = [hts(t) for t in txs_all if any((v.get('prevout') or {}).get('scriptpubkey_address') == addr for v in t['vin'])]
            if sp_h:
                first = min(sp_h)
                r['after_reveal'] = sum(o['value'] for t in txs_all if hts(t) > first for o in t['vout']
                                        if o.get('scriptpubkey_address') == addr) / 1e8
                r['first_spend_h'] = first
        for t in txs + older:
            ins = [v for v in t['vin'] if (v.get('prevout') or {}).get('scriptpubkey_address') == addr]
            if not ins: continue
            r['spend_txs'] += 1
            if any(o.get('scriptpubkey_address') == addr for o in t['vout']): r['change_self'] += 1
            if not r['keys']:
                v = ins[0]
                asm = v.get('inner_witnessscript_asm') or v.get('inner_redeemscript_asm') or ''
                ks = [x or y for x, y in keys_from_asm(asm)]
                if ks:
                    r['keys'] = ks; m = re.match(r'OP_PUSHNUM_(\d+)', asm); n = len(ks)
                    r['script'] = f'{m.group(1) if m else "?"}-of-{n} multisig'
                elif v.get('witness') and len(v['witness']) == 2 and len(v['witness'][1]) == 66:
                    r['keys'] = [v['witness'][1]]; r['script'] = 'single key (P2WPKH)'
                elif re.search(r'OP_PUSHBYTES_33 ([0-9a-f]{66})$', v.get('scriptsig_asm') or ''):
                    r['keys'] = [re.search(r'OP_PUSHBYTES_33 ([0-9a-f]{66})$', v['scriptsig_asm']).group(1)]; r['script'] = 'single key (P2PKH)'
                elif addr.startswith('bc1p'):
                    r['script'] = 'taproot (output key always public)'
                else:
                    r['script'] = 'other'
    elif addr.startswith('bc1p'):
        r['revealed'] = True; r['script'] = 'taproot (output key public from creation)'
    return r

def main():
    lines = [l.split('#')[0].strip() for l in open(sys.argv[1])]
    addrs = [l.split()[0] for l in lines if l]
    signed = {l.split()[0] for l in lines if l and 'signed' in l.split()[1:]}  # PoR message signature published -> key public
    title = sys.argv[2] if len(sys.argv) > 2 else 'Reserve'
    rows = []
    for i, ad in enumerate(addrs):
        t0 = time.time()
        try:
            rows.append(check(ad))
            if ad in signed and not rows[-1]['revealed']: rows[-1]['revealed'] = True; rows[-1]['script'] = 'key public via signed message (PoR)'
            print(f'{i+1}/{len(addrs)} {ad} {time.time()-t0:.1f}s', file=sys.stderr)
        except Exception as e: print(f'<!-- {ad} failed: {e} -->')
        time.sleep(0.4)
    tot = sum(r['btc'] for r in rows); rev = sum(r['btc'] for r in rows if r['revealed'])
    keymap = defaultdict(list)
    for r in rows:
        for k in r['keys']: keymap[k].append(r)
    shared = {k: v for k, v in keymap.items() if len(v) > 1}
    sp = sum(r['spend_txs'] for r in rows); cself = sum(r['change_self'] for r in rows)
    print(f'# Key-exposure check: {title}\n')
    print(f'Checked {len(rows)} addresses, {time.strftime("%Y-%m-%d %H:%MZ", time.gmtime())}, public chain data (blockstream.info / mempool.space).\n')
    print(f'- Total balance: {tot:,.2f} BTC')
    print(f'- Behind revealed keys/scripts (spent before, taproot, or signed PoR message): {rev:,.2f} BTC ({100*rev/max(tot,1e-9):.1f}%)')
    print(f'- Behind hidden keys (never spent): {tot-rev:,.2f} BTC')
    print(f'- Change-to-self: {cself}/{sp} recent spends pay change back to the address they spent from')
    print(f'- Distinct public keys seen: {len(keymap)}; keys reused across 2+ addresses: {len(shared)}\n')
    late = [r for r in rows if r['spends'] <= 3 and r['btc'] >= 1 and r.get('after_reveal', 0) >= 0.5 * r['btc']]  # few spends = test-like reveal, then funded
    if late:
        print('## Funded after a test spend revealed the key (<=3 spends, most of the balance arrived later)\n')
        for r in sorted(late, key=lambda r: -r['btc']):
            print(f"- {r['addr']}: first spend at block {r['first_spend_h']:,}, then {r['after_reveal']:,.2f} BTC arrived; balance {r['btc']:,.2f} BTC. "
                  'Prove control on a sibling address and fund one that has never spent.')
        print()
    if shared:
        print('## Shared keys (one key break hits every address listed)\n')
        for k, v in sorted(shared.items(), key=lambda kv: -sum(r['btc'] for r in kv[1]))[:15]:
            print(f'- {k[:10]}..: {len(v)} addresses, {sum(r["btc"] for r in v):,.2f} BTC')
        print()
    print('## Per address\n\n| address | BTC | spends | revealed | script | change-to-self |\n|---|---:|---:|---|---|---|')
    for r in sorted(rows, key=lambda r: -r['btc']):
        print(f"| {r['addr']} | {r['btc']:,.4f} | {r['spends']} | {'yes' if r['revealed'] else 'no'} | {r['script']} | {r['change_self']}/{r['spend_txs']} |")
    print('\nMethod: an address is "revealed" once any coin at it has been spent (the spend publishes the public key or script). '
          'Taproot outputs show their key from creation. Change-to-self = a spend that sends change back to the same address, '
          'which keeps the remaining balance behind an already-public key. Fix for revealed balances: sweep to a fresh, never-spent address and send change to fresh addresses.')

if __name__ == '__main__': main()

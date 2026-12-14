#!/usr/bin/env python3
"""Daily watch of published or traced custody address lists (runs in GitHub Actions).
For each list: total balance, how many addresses have ever spent (a first spend reveals the
script/public keys), and which ones changed since the last run. Writes STATUS.md and watch/state.json.
Data source: blockchain.info multiaddr (public, no key)."""
import json, os, sys, time, urllib.request, datetime

LISTS = [
    ('WBTC proof-of-reserve (108 P2WSH, live API list Dec 13 2026)', 'watch/wbtc_por_dec13.txt',
     'New vaults after the Dec 12 roll. The first spend from any of them shows whether they reuse the old shared keys.'),
    ('Upbit vaults (Dec 10 2026 drain destinations)', 'watch/upbit_vaults_dec10.txt',
     'Destinations of the Dec 10 Upbit move; none had spent when listed.'),
    ('Coinbase cold vaults with revealed keys', 'watch/coinbase_revealed.txt',
     'Coinbase says its cold wallets move to one-time keys by Jan 19 2027. A drop to ~0 here means these moved.'),
    ('Largest cold addresses with revealed keys', 'watch/revealed_giants.txt',
     'Single addresses holding thousands of BTC behind public keys. A drop to ~0 means the holder moved off the revealed key.'),
    ('Top 100 addresses dormant 5+ years (BitInfoCharts list, Dec 13 2026)', 'watch/dormant_top100.txt',
     'About 935k BTC that has not moved in 5+ years (Mt. Gox hack, seized coins, early miners, unknown). A first spend here is news.'),
    ('Dormant coins that woke up (destinations)', 'watch/dormant_wakeups.txt',
     'Where long-dormant coins went on their first spend. A further move shows whether it was a key migration or a sale.'),
]

def state(addrs):
    out = {}
    for i in range(0, len(addrs), 50):
        chunk = addrs[i:i + 50]
        for k in range(3):
            try:
                url = 'https://blockchain.info/multiaddr?n=0&active=' + '|'.join(chunk)
                with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'reservecheck-watch'}), timeout=60) as f:
                    for x in json.load(f)['addresses']:
                        out[x['address']] = {'bal': x['final_balance'] / 1e8, 'n_tx': x['n_tx'], 'sent': x['total_sent'] > 0}
                break
            except Exception:
                time.sleep(10 * (k + 1))
        time.sleep(3)
    return out

def main():
    prev = json.load(open('watch/state.json')) if os.path.exists('watch/state.json') else {}
    now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
    new, lines = {}, ['# Custody watch', '', f'Last run: {now}. Updated daily by `.github/workflows/watch.yml` (public chain data, blockchain.info).', '']
    for title, path, note in LISTS:
        rows = [l.strip().split(None, 1) for l in open(path) if l.strip() and not l.startswith('#')]
        A = [r[0] for r in rows]
        label = {r[0]: (r[1] if len(r) > 1 else '') for r in rows}
        S = state(A)
        if len(S) < len(A):
            lines += [f'## {title}', '', f'Fetch incomplete ({len(S)}/{len(A)}); keeping the previous numbers.', '']
            new[path] = prev.get(path, {})
            continue
        bal = sum(s['bal'] for s in S.values())
        spent = sorted(a for a, s in S.items() if s['sent'])
        old = prev.get(path, {})
        first = [a for a in spent if a in old and not old[a]['sent']]
        moved = [a for a in A if a in old and abs(S[a]['bal'] - old[a]['bal']) >= 1]
        lines += [f'## {title}', '', note, '',
                  f'- Addresses: {len(A)}', f'- Balance: {bal:,.2f} BTC',
                  f'- Ever spent from (script revealed): {len(spent)} of {len(A)}',
                  f'- First spends since last run: {len(first)}' + (''.join(f'\n  - `{a}`' for a in first)),
                  f'- Balance changes of 1 BTC or more since last run: {len(moved)}' +
                  ''.join(f'\n  - `{a}`: {old[a]["bal"]:,.2f} -> {S[a]["bal"]:,.2f}' for a in moved[:20]), '']
        if first or moved:
            ev = [f'- {now} | {title} | first spend `{a}`' for a in first]
            ev += [f'- {now} | {title} | `{a}` {label.get(a, "")}: {old[a]["bal"]:,.2f} -> {S[a]["bal"]:,.2f} BTC' for a in moved]
            hdr = '' if os.path.exists('EVENTS.md') else '# Custody watch events\n\nAppend-only log written by watch/watch.py when a watched address spends for the first time or its balance changes by 1 BTC or more.\n\n'
            open('EVENTS.md', 'a').write(hdr + '\n'.join(ev) + '\n')
        if any(label.values()):
            lines += ['| Address | Label | BTC | Change since last run |', '|---|---|---:|---:|']
            for a in sorted(A, key=lambda x: -S[x]['bal']):
                d = S[a]['bal'] - old[a]['bal'] if a in old else 0
                lines.append(f'| `{a[:10]}..{a[-4:]}` | {label[a]} | {S[a]["bal"]:,.0f} | {d:+,.0f} |')
            lines.append('')
        new[path] = S
    json.dump(new, open('watch/state.json', 'w'), indent=0, sort_keys=True)
    open('STATUS.md', 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))

if __name__ == '__main__':
    main()

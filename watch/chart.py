#!/usr/bin/env python3
"""Daily SVG chart of the biggest BTC balances behind revealed public keys (stdlib only).
Reads watch/state.json (written by watch.py) and watch/baseline_dec13.json; writes charts/revealed.svg."""
import json, datetime, os
from xml.sax.saxutils import escape
S = json.load(open('watch/state.json'))
B = json.load(open('watch/baseline_dec13.json'))
lab = {}
for l in open('watch/revealed_giants.txt'):
    if l.strip() and not l.startswith('#'):
        a, n = l.strip().split(None, 1); lab[a] = n
rows = []
for a, n in lab.items():
    if a in S.get('watch/revealed_giants.txt', {}):
        rows.append((n, B.get(a, 0), S['watch/revealed_giants.txt'][a]['bal']))
cb = S.get('watch/coinbase_revealed.txt', {})
if cb:
    rows.append(('Coinbase cold vaults (11, revealed)', B.get('COINBASE11', 0), sum(v['bal'] for v in cb.values())))
rows.sort(key=lambda r: -max(r[1], r[2]))
W, LH, top, left, right = 1100, 36, 110, 330, 190
H = top + LH * len(rows) + 80
mx = max(max(r[1], r[2]) for r in rows) or 1
sc = (W - left - right) / mx
day = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="DejaVu Sans,Arial,sans-serif">',
     f'<rect width="{W}" height="{H}" fill="#fff"/>',
     f'<text x="24" y="36" font-size="22" font-weight="bold" fill="#111">BTC behind already-revealed public keys: Dec 13 vs {day}</text>',
     '<text x="24" y="62" font-size="14" fill="#444">Largest single addresses that have spent before (public key on chain). Updated daily from blockchain.info.</text>',
     '<rect x="24" y="76" width="14" height="14" fill="#c8c8c8"/><text x="44" y="88" font-size="13">Dec 13</text>',
     '<rect x="110" y="76" width="14" height="14" fill="#e07b20"/><text x="130" y="88" font-size="13">today, still there</text>',
     '<rect x="270" y="76" width="14" height="14" fill="#2e9e5b"/><text x="290" y="88" font-size="13">today, moved off the exposed key (under 5% left)</text>']
for i, (n, b0, b1) in enumerate(rows):
    y = top + i * LH
    gone = b0 > 0 and b1 < 0.05 * b0
    o.append(f'<text x="24" y="{y+19}" font-size="13" fill="#111">{escape(n if len(n) <= 42 else n[:40] + chr(8230))}</text>')
    o.append(f'<rect x="{left}" y="{y+2}" width="{b0*sc:.1f}" height="10" fill="#c8c8c8"/>')
    o.append(f'<rect x="{left}" y="{y+14}" width="{max(b1*sc,2):.1f}" height="14" fill="{"#2e9e5b" if gone else "#e07b20"}"/>')
    d = b1 - b0
    t = f'{b1:,.0f} BTC' + ('' if abs(d) < 50 else f' ({d:+,.0f})')
    o.append(f'<text x="{left+max(b0,b1)*sc+8:.1f}" y="{y+24}" font-size="12" fill="#111">{t}</text>')
t0, t1 = sum(r[1] for r in rows), sum(r[2] for r in rows)
y = top + LH * len(rows) + 22
o.append(f'<text x="24" y="{y}" font-size="15" font-weight="bold" fill="#111">Total: {t0:,.0f} BTC on Dec 13 &#8594; {t1:,.0f} BTC today ({t1-t0:+,.0f})</text>')
o.append(f'<text x="24" y="{y+24}" font-size="12" fill="#555">Labels: published PoR lists or explorer tags (tags can be wrong). github.com/pennyops/reservecheck</text>')
o.append('</svg>')
os.makedirs('charts', exist_ok=True)
open('charts/revealed.svg', 'w').write('\n'.join(o) + '\n')
print('chart rows', len(rows), round(t0), round(t1))

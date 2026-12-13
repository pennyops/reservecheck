"""scoreboard.py (s886): per published custodian list, BTC now at revealed vs hidden keys, and for each big revealed
address (>=300 BTC now or listed) the net change since block H0 (Dec 2 2026 quantum warning ~978,300).
Output JSON to argv[1]. Uses blockchain.info multiaddr only."""
import json, subprocess, sys, time, re, glob
def state(addrs):
    out = {}
    addrs = list(dict.fromkeys(addrs))
    for i in range(0, len(addrs), 50):
        chunk = addrs[i:i + 50]
        for k in range(3):
            r = subprocess.run(['curl', '-s', '-m', '40', 'https://blockchain.info/multiaddr?n=0&active=' + '|'.join(chunk)], capture_output=True, text=True).stdout
            try:
                for x in json.loads(r)['addresses']:
                    out[x['address']] = {'bal': x['final_balance'] / 1e8, 'n_tx': x['n_tx'], 'sent': x['total_sent'] > 0}
                break
            except Exception: time.sleep(5 * (k + 1))
        time.sleep(2)
    return out
H0 = 978300
import os
R = os.environ.get('LISTS_DIR', '.') + '/'  # directory holding the address list files
LISTS = {'Binance PoR Sep26': 'binance_por_sep26_btc.txt', 'Bybit PoR May26': 'bybit_por_may26.txt',
         'OKX signed PoR': 'okx_p2pkh_signed.txt', 'Deribit': 'deribit_btc_cexbook.txt', 'Crypto.com': 'cryptoCom_btc_cexbook.txt',
         'Gate': 'gateIo_btc_cexbook.txt', 'KuCoin': 'kucoin_btc_cexbook.txt', 'HTX': 'htx_btc.txt', 'Bitget': 'bitget_btc_cexbook.txt',
         'MEXC': 'mexcCex_btc_cexbook.txt', 'Kraken': 'kraken_btc_cexbook.txt', 'Bitfinex': 'bitfinex_btc_cexbook.txt',
         'WBTC old list': 'wbtc_addrs.txt', 'WBTC new list': 'examples_wbtc_dec13.txt', 'cbBTC': 'cbbtc_addrs.txt',
         'BITB': 'bitb_vaults.txt', 'El Salvador': 'elsv_addrs.txt'}
def hist(a):
    for k in range(3):
        r = subprocess.run(['curl', '-s', '-m', '40', f'https://blockchain.info/multiaddr?n=100&active={a}'], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(5 * (k + 1))
out = {}
for name, f in LISTS.items():
    A = [x for x in re.findall(r'\b(?:1|3|bc1)[a-zA-HJ-NP-Z0-9]{20,90}\b', open(R + f).read())]
    A = list(dict.fromkeys(A))
    S = state(A)
    tot = sum(s['bal'] for s in S.values()); rev = sum(s['bal'] for s in S.values() if s['sent'] or s.get('p2tr'))
    big = []
    for a, s in sorted(S.items(), key=lambda kv: -kv[1]['bal']):
        if not s['sent'] or s['bal'] < 300 or s['n_tx'] > 3000: continue
        if len(big) >= 6: break
        d = hist(a)
        if not d: continue
        txs = d['txs']; recent = [t for t in txs if (t.get('block_height') or 10**9) >= H0]
        trunc = len(txs) == 100 and all((t.get('block_height') or 10**9) >= H0 for t in txs)
        big.append(dict(addr=a, bal=s['bal'], n_tx=s['n_tx'], txs_since=len(recent), net_since=round(sum(t['result'] for t in recent) / 1e8, 2),
                        inflow_since=round(sum(t['result'] for t in recent if t['result'] > 0) / 1e8, 2), trunc=trunc))
        time.sleep(2)
    out[name] = dict(n=len(A), fetched=len(S), total=round(tot, 2), revealed=round(rev, 2), pct=round(100 * rev / tot, 1) if tot else None, big=big)
    print(name, len(S), '/', len(A), round(tot), 'BTC', out[name]['pct'], '% revealed;', [(b['addr'][:10], round(b['bal']), b['net_since'], b['txs_since']) for b in big], flush=True)
    json.dump(out, open(sys.argv[1], 'w'), indent=1)

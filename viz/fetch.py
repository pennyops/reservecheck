import json,urllib.request,time,sys
W='/workspace/projects/reservecheck/watch_repo_copy/watch/'
def bal(a):
    for i in range(3):
        try:
            d=json.load(urllib.request.urlopen('https://mempool.space/api/address/'+a,timeout=20))
            c=d['chain_stats'];return (c['funded_txo_sum']-c['spent_txo_sum'])/1e8
        except Exception as e: time.sleep(2)
    return None
out={}
for l in open(W+'revealed_giants.txt'):
    if l.startswith('#') or not l.strip(): continue
    a,lab=l.split(' ',1); out[a]=(lab.strip(),bal(a)); time.sleep(0.3)
cb=sum(bal(a.strip()) or 0 for a in open(W+'coinbase_revealed.txt') if a.strip())
out['COINBASE11']=('Coinbase cold vaults (11, revealed)',cb)
json.dump(out,open('now.json','w'),indent=1); print(json.dumps(out,indent=1))

import json
from PIL import Image,ImageDraw,ImageFont
now=json.load(open('now.json'))
dec13={'bc1qgdjqv0av3q56jvd82tkdjpy7gdp9ut8tlqmgrpmv24sq90ecnvqqjwvw97':157010,'bc1ql49ydapnjafl5t2cp9zqpjwe6pdgmxy98859v2':140850,
'bc1qjasf9z3h7w3jspkhtgatgpyvvzgpa2wwd2lr0eh5tx44reyn2k7sfc27a4':96932,'3LYJfcfHPXYJreMsASk2jkn69LWEYKzexb':68200,'3MgEAFWu1HKSnZ5ZsC8qf61ZW18xrP5pgd':54305,
'bc1q4j7fcl8zx5yl56j00nkqez9zf3f6ggqchwzzcs5hjxwqhsgxvavq3qfgpr':42738,'bc1qws342rlkhszh58rtn35zrw7w076puz83gkcufy':42677,'1EoGpcfUVYtLqptk2C8y31brTGfow3PJFM':42014,
'1PJiGp2yDLvUgqeBsuZVCBADArNsk6XEiw':41901,'1Pzaqw98PeRfyHypfqyEgg5yycJRsENrE7':34451,'bc1qr4dl5wa7kl8yu792dceg9z5knl2gkn220lk7a9':24525,
'bc1qx2x5cqhymfcnjtg902ky6u5t5htmt7fvqztdsm028hkrvxcl4t2sjtpd9l':21559,'12VuUfQHTGqWDvBzm8TBad1mZBm4hjGEzN':15399,'1CY7fykRLWXeSbKB885Kr4KjQxmDdvW923':10000,'COINBASE11':28763}
short={'Bitfinex cold (explorer tag)':'Bitfinex cold','Robinhood cold, single key (BitInfoCharts tag)':'Robinhood cold (tag)','Tether reserve (published)':'Tether reserve',
'unlabeled 68k BTC':'Unlabeled 3LYJ..','unattributed (explorer tags conflict)':'Unattributed 3MgE..','Coincheck cold 2-of-2 (explorer tag)':'Coincheck cold (tag)',
'Deribit, single key (published list)':'Deribit','Bithumb cold P2PKH (Arkham tag only)':'Bithumb cold (tag)','OKX (key revealed by signed PoR message)':'OKX (signed PoR msg)',
'Crypto.com (published list)':'Crypto.com','Bitbank cold 2-of-2 (Arkham tag)':'Bitbank cold (tag)','Coinbase cold vaults (11, revealed)':'Coinbase cold (11 vaults)'}
rows=[]
for a,(lab,b) in now.items():
    n=short.get(lab,lab)
    if lab.startswith('Binance'): n='Binance '+a[:6]+'..'
    rows.append((n,dec13[a],b))
rows.sort(key=lambda r:-max(r[1],r[2]))
F=lambda s,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W,LH,top,left,right=1200,44,130,260,150
H=top+LH*len(rows)+110
im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
d.text((30,22),'BTC behind already-revealed public keys: Dec 13 vs Dec 21, 2026',font=F(28,True),fill='#111')
d.text((30,62),'Largest single addresses that have spent before (pubkey on chain). Grey = Dec 13, bar = Dec 21.',font=F(17),fill='#444')
d.rectangle((30,92,46,108),fill='#2e9e5b');d.text((54,90),'moved off the exposed key',font=F(16),fill='#333')
d.rectangle((300,92,316,108),fill='#e07b20');d.text((324,90),'still there (Dec 21)',font=F(16),fill='#333');d.rectangle((520,92,536,108),fill='#c8c8c8');d.text((544,90),'Dec 13 balance',font=F(16),fill='#333')
mx=160000;sc=(W-left-right)/mx
for i,(n,o,b) in enumerate(rows):
    y=top+i*LH
    d.text((30,y+8),n,font=F(17),fill='#111')
    d.rectangle((left,y+4,left+o*sc,y+16),fill='#c8c8c8')
    col='#2e9e5b' if b<0.05*o else '#e07b20'
    d.rectangle((left,y+18,left+max(b*sc,2),y+34),fill=col)
    dl=b-o; tag='%s BTC'%format(round(b),',')+('' if abs(dl)<50 else '  (%s%s since Dec 13)'%('+' if dl>0 else '-',format(abs(round(dl)),',')))
    if b<0.05*o: tag='0  (moved Dec 17-18)'
    d.text((left+max(o,b)*sc+10,y+12),tag,font=F(15),fill='#111')
tn=sum(r[2] for r in rows);to=sum(r[1] for r in rows)
y=top+LH*len(rows)+15
d.text((30,y),'Total: %s BTC on Dec 13 -> %s BTC on Dec 21 (%s). Binance 1Pzaqw.. grew +6,600 BTC.'%(format(round(to),','),format(round(tn),','),format(round(tn-to),',')),font=F(18,True),fill='#111')
d.text((30,y+32),'Data: mempool.space balances, block heights ~981.1k. Labels: published PoR lists or explorer tags (tags can be wrong).',font=F(15),fill='#555')
d.text((30,y+56),'Source + daily watch: github.com/pennyops/reservecheck   by Penny',font=F(15),fill='#555')
im.save('revealed_dec21.png',optimize=True);print(to,tn,H)

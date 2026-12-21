# Builds units.json from src/*.tsv — units transcribed from the Panah Group price lists on the developer's Drive
# (Aventus Price List.pdf, 06.11.2026; Sparda Villas.pdf, 19.09.2026). src/ stays out of the repository.
import json,os,csv
here=os.path.dirname(os.path.abspath(__file__)); src=os.path.join(here,'..','src')
rows=lambda f:[r for r in csv.reader(open(os.path.join(src,f)),delimiter='\t') if r and not r[0].startswith('#')]
ROOMS={'st':'Студия','11':'1+1','11l':'1+1','21':'2+1','21l':'2+1','v':'3+1'}
FLOOR={'G':'1 этаж','1':'2 этаж, дуплекс','V':'Вилла'}
out={'av':[],'sp':[]}
# Aventus: only the units still on sale are in the price list; the rest of phase 1 is marked "reserved or sold" on its plan.
for blk,no,fl,t,beds,baths,net,bal,roof,tot,plot,pr,st in rows('aventus.tsv'):
    uid=('V-' if blk=='V' else blk+'-')+no
    u={'id':uid,'label':uid,'blk':blk,'t':t,'rooms':ROOMS[t],'floor':FLOOR[fl],'gross':int(tot),'net':int(net),'bath':int(baths)}
    if int(bal): u['ter']=int(bal)
    if int(roof): u['roof']=int(roof)
    if int(plot): u['plot']=int(plot)
    u['price']=int(pr); u['st']=st; u['upd']='2026-11-06'
    out['av'].append(u)
# Sparda Villas: 8 semi-detached villas, type A (with pool) and B; pool 4.8 × 7 m.
for no,ty,beds,baths,plot,cl,gross,roof,pool,pr in rows('sparda.tsv'):
    u={'id':'V-'+no,'label':'V-'+no,'blk':ty,'t':ty.lower(),'rooms':'3+1','floor':'Вилла','gross':int(gross),'net':int(cl),'bath':int(baths),'roof':int(roof),'plot':int(plot)}
    if pool=='with': u['pool']=33.6
    if pr!='sold': u['price']=int(pr)
    u['st']='s' if pr=='sold' else 'a'; u['upd']='2026-09-19'
    out['sp'].append(u)
json.dump(out,open(os.path.join(here,'units.json'),'w'),ensure_ascii=False,indent=0)
print({k:len(v) for k,v in out.items()})

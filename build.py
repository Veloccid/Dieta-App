#!/usr/bin/env python3
"""Costruisce l'app: controlla i menu in settimane/*.json, calcola totali e spesa,
scrive index.html (da src/app.html) e i PDF. Uso: python3 build.py AAAA-MM-GG.N
Se un controllo fallisce si ferma e non scrive niente."""
import json,glob,math,sys,html,os,datetime as dt,collections
from alimenti import A,VIETATI,LEGUMI
os.chdir(os.path.dirname(os.path.abspath(__file__)))
GG=['Lunedì','Martedì','Mercoledì','Giovedì','Venerdì','Sabato','Domenica']
MESI=['','gennaio','febbraio','marzo','aprile','maggio','giugno','luglio','agosto','settembre','ottobre','novembre','dicembre']
LIBERA=(1000,35,120)   # stima della cena libera: kcal, proteine, carboidrati
n=lambda x:f'{x:,.0f}'.replace(',','.')
def qta(k,g):
    a=A[k]
    if a['pezzo']:
        s,p,w=a['pezzo']; c=round(g/w)
        assert abs(c*w-g)<1,(k,g,'non è un multiplo del pezzo')
        return f'{c} {s if c==1 else p}'
    if k=='latte': return f'{g} ml'
    if k=='olio': return f'{g} g ({"1 cucchiaio" if g<=10 else "1 cucchiaio e mezzo"})'
    return f'{g} g'
def arr(g,s): return int(math.ceil(g/s)*s)
def spesa(gs):
    t=collections.Counter()
    for d in gs:
        for p in d['pasti']:
            for k,g in p['items']: t[k]+=g
    out=[]
    for k,a in A.items():
        if k not in t: continue
        g=t[k]
        if a['pezzo']:
            s,p,w=a['pezzo']; c=round(g/w)
            q=str(c)
            if k=='misurino': q=f'{c} misurini'
            if k=='uova': q=f'{c} (confezione da {6 if c<=6 else 10 if c<=10 else 12})'
        elif k=='latte': q=f'{arr(g,500)/1000:g} litri'.replace('.',',') if g>1000 else '1 litro'
        elif a['fmt']:
            w,s,p=a['fmt']; c=math.ceil(g/w); q=f'{c} {s if c==1 else p}'
        elif k in LEGUMI: q='1 scatola piccola'
        elif k=='olio': q=f'{arr(g,50)} g'
        else:
            v=arr(g,50 if g<500 else 100); q=f'{v} g' if v<1000 else f'{v/1000:g} kg'.replace('.',',')
        out.append(dict(k=k,nome=a['nome'].split(', sciacquat')[0],q=q,cat=a['cat'],disp=a['disp']))
    return out
def carica(f):
    s=json.load(open(f)); err=[]; leg=0; uova=0
    low=json.dumps(s,ensure_ascii=False).lower().replace('cacioricotta','').replace('senza cipolla','')
    for v in VIETATI:
        if v in low: err.append(f'parola vietata: {v}')
    for d in s['giorni']:
        D=dt.date.fromisoformat(d['data']); d['giorno']=GG[D.weekday()]; d['num']=f'{D.day} {MESI[D.month]}'
        tk=tp=tc=0; mis=0
        for p in d['pasti']:
            k=sum(A[i]['k']*g/100 for i,g in p['items']); pr=sum(A[i]['p']*g/100 for i,g in p['items']); c=sum(A[i]['c']*g/100 for i,g in p['items'])
            if p.get('libera'): k,pr,c=p.get('stima',LIBERA)
            p['tot']=[round(k),round(pr),round(c)]; tk+=k;tp+=pr;tc+=c
            L=[i for i,_ in p['items'] if i in LEGUMI]
            if L:
                leg+=1
                if p['quando']!='Pranzo': err.append(f"{d['data']}: legumi fuori dal pranzo")
                if len(L)>1: err.append(f"{d['data']}: due legumi insieme")
                if d['giorno']=='Venerdì': err.append('legumi il venerdì')
            for i,g in p['items']:
                if A[i]['max'] and g>A[i]['max']: err.append(f"{d['data']} {p['quando']}: {i} {g} g > {A[i]['max']}")
                if i=='misurino': mis+=1
                if i=='uova': uova+=g/60
            p['righe']=[[A[i]['nome'],qta(i,g)] for i,g in p['items']]
        d['tot']=[round(tk,-1),round(tp),round(tc)]
        pane=sum(g for p in d['pasti'] for i,g in p['items'] if i=='pane')
        if pane>(180 if d['tipo']=='lungo' else 160): err.append(f"{d['data']}: pane {pane} g, troppo in un giorno")
        if mis>2: err.append(f"{d['data']}: {mis} misurini (max 2)")
        if not 130<=tp<=175: err.append(f"{d['data']}: proteine {tp:.0f} g fuori da 130-175")
        if abs(tk-d['kcal'])>d['kcal']*.07: err.append(f"{d['data']}: {tk:.0f} kcal contro {d['kcal']} previste")
        print(f"{d['data']} {d['giorno']:10s} kcal {tk:5.0f}/{d['kcal']}  P {tp:4.0f}  C {tc:4.0f} ({tc/80:.1f} g/kg)")
    if leg>3: err.append(f'{leg} pasti con legumi (max 3)')
    if uova>10: err.append(f'{uova:.0f} uova (max 10)')
    s['spesa']=spesa(s['giorni']); s['pdf']=f"pdf/menu-{s['inizio']}.pdf"
    a,b=dt.date.fromisoformat(s['inizio']),dt.date.fromisoformat(s['fine'])
    s['periodo']=f'{a.day}-{b.day} {MESI[b.month]}' if a.month==b.month else f'{a.day} {MESI[a.month]} - {b.day} {MESI[b.month]}'
    print('uova',uova,'legumi',leg)
    if err: print('\n'.join('ERRORE '+e for e in err)); sys.exit(1)
    return s
if __name__=='__main__':
    S=[carica(f) for f in sorted(glob.glob('settimane/*.json'))]
    if len(sys.argv)<2: sys.exit('Controlli ok. Per pubblicare: python3 build.py AAAA-MM-GG.N')
    t=open('src/app.html').read()
    assert '/*DATI*/' in t and '__VERSIONE__' in t
    open('index.html','w').write(t.replace('/*DATI*/',json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')).replace('__VERSIONE__',sys.argv[1]))
    from pdf import stampa
    for s in S:
        if not os.path.exists(s['pdf']) or s['fine']>=dt.date.today().isoformat(): stampa(s)
    print('ok',sys.argv[1])

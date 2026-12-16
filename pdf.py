"""PDF da frigo: pagina 1 menu, pagina 2 spesa. Si stampa in A4 verticale, fronte e retro."""
import html,os
from playwright.sync_api import sync_playwright
e=html.escape
CSS='''@font-face{font-family:Pac;src:url(FONTS/pacifico-latin-400-normal.woff2)}@font-face{font-family:Beb;src:url(FONTS/bebas-neue-latin-400-normal.woff2)}
@font-face{font-family:In;src:url(FONTS/inter-latin-400-normal.woff2)}@font-face{font-family:In;font-weight:700;src:url(FONTS/inter-latin-700-normal.woff2)}
@page{size:A4 portrait;margin:9mm 10mm}*{box-sizing:border-box;margin:0;padding:0}html{--f:9pt}body{font:var(--f,9pt)/1.27 In;color:#111}
.pg{height:278mm;overflow:hidden;display:flex;flex-direction:column}.pg+.pg{break-before:page}
header{display:flex;align-items:baseline;gap:14px;margin-bottom:2mm}header .l{font:22pt/1.2 Pac;color:#1E7A4C}header h1{font:20pt/1 Beb;letter-spacing:.04em}header p{margin-left:auto;font-size:9pt}
.d{flex:1 1 auto;border-top:1.4pt solid #111;padding:1.3mm 0 .8mm}.h{display:flex;gap:3mm;align-items:baseline;margin-bottom:.6mm}.h b{font:400 15pt/1 Beb;letter-spacing:.04em}.h span:last-child{margin-left:auto;font-size:8.4pt}
.m{display:grid;grid-template-columns:30mm 1fr;padding:.35mm 0}.m>b{font-weight:700}.q{font-weight:700}
.cols{columns:2;column-gap:9mm;font-size:10pt;flex:1}.cols h2{font:14pt/1 Beb;letter-spacing:.06em;border-bottom:1.4pt solid #111;padding:0 0 1mm;margin:0 0 1mm;break-after:avoid}
.r{display:flex;gap:2mm;align-items:center;padding:.85mm 0;border-bottom:.4pt solid #ccc;break-inside:avoid}.r i{width:3.5mm;height:3.5mm;border:1pt solid #111;border-radius:.7mm;flex-shrink:0}.r b{margin-left:auto;text-align:right;white-space:nowrap}
.box{break-inside:avoid;margin-top:4mm}.box ul{padding-left:4mm}.box li{margin:.8mm 0}footer{font-size:6.8pt;color:#333;margin-top:1.5mm}'''
def riga(p):
    if p.get('libera'): t='<span class="q">Cena libera con dolce.</span> Niente alcol né gassate, poi 10-15 minuti a piedi.'
    else:
        corpo=e(', '.join(voce(a,q) for a,q in p['righe']))
        t=f'<span class="q">{e(p["nome"])}.</span> {corpo[0].upper()+corpo[1:]}' if p['quando'] in('Pranzo','Cena') else corpo[0].upper()+corpo[1:]
    return f'<div class="m"><b>{e(p["quando"])}</b><div>{t}</div></div>'
def voce(a,q):
    if a.startswith('Gallette'): return q+' di riso'
    if a.startswith('Proteine'): return q+' di proteine'
    if a.split()[0] in('Uova','Banane','Arance','Mandarini','Gel'): return q
    return f'{corto(a)} {q}'
def corto(a):
    for x in (' greco delattosato',' delattosato',' compatto, al naturale',' al naturale',' stagionato',' (anche surgelati)',' (surgelate)',' ancora sode',' (basmati o carnaroli)',' istantanea',' bianco a lievito madre',' di riso semplici',' in scatola, sciacquate',' in scatola, sciacquati',' di solo pomodoro',' 100%',' extravergine',', almeno 70%',' di fragole o arance',' senza polioli (25 g di carboidrati)',' o Grana',' in polvere'): a=a.replace(x,'')
    return a.replace('Cioccolato fondente','fondente').replace("Fiocchi d'avena",'avena').replace('Pasta di riso o di mais','pasta di riso o mais').lower().replace('parmigiano','Parmigiano').replace('pecorino','Pecorino').replace('emmenthal','Emmenthal')
def pagina(s):
    R=''.join(f'<div class="d"><div class="h"><b>{d["giorno"]} {int(d["data"][8:])}</b><span>{e(d["corsa"])}</span><span>~{int(d["tot"][0])} kcal · {d["tot"][1]} g proteine</span></div>'+''.join(riga(p) for p in d['pasti'])+'</div>' for d in s['giorni'])
    for x in (' (1 cucchiaio e mezzo)',' (1 cucchiaio)'): R=R.replace(x,'')
    sp=''
    for c in ('Frigo','Frutta e verdura','Dispensa'):
        sp+=f'<h2{"" if c=="Frigo" else " style=margin-top:4mm"}>{c}</h2>'+''.join(f'<div class="r"><i></i><span>{e(v["nome"])}</span><b>{e(v["q"])}</b></div>' for v in s['spesa'] if v['cat']==c)
    fonti='Fonti: Gibson e Shepherd 2010; Halmos 2014; Monash University FODMAP (porzioni); Loponen e Gänzle 2018 (pane); Jäger 2017 (proteine); Burke 2011 (carboidrati); Res 2012 (proteine serali). Calorie stimate.'
    return f'''<style>{CSS.replace("FONTS","file://"+os.path.abspath("fonts"))}</style>
<div class="pg"><header><span class="l">Velocci</span><h1>Menu {e(s["periodo"])}</h1><p>Pesi a crudo, legumi sgocciolati. Mai cipolla, aglio nel piatto, kiwi.</p></header>
{R}<footer>{fonti}</footer></div>
<div class="pg"><header><span class="l">Velocci</span><h1>Spesa {e(s["periodo"])}</h1><p>Da fare entro {e(s["spesa_entro"])}.</p></header>
<div class="cols">{sp}<div class="box"><h2>Sempre in casa</h2>Sale, aceto, limoni, tamari, rosmarino, basilico, caffè, tisane, 1 testa d’aglio (intero nell’olio, poi via).</div>
<div class="box"><h2>Prepara in anticipo</h2><ul>{"".join(f"<li>{e(a)}</li>" for a in s["anticipo"])}</ul></div>
<div class="box"><h2>Le regole</h2><ul><li>Niente alcol né gassate fino al 14 marzo.</li><li>Dolce solo nella cena libera. Ogni giorno 20 g di fondente dopo pranzo.</li><li>Il pranzo dopo la corsa non si salta.</li><li>Dopo una serata si torna al menu, senza compensare.</li></ul></div></div></div>'''
def stampa(s):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page()
        open('/tmp/menu.html','w').write('<meta charset=utf8>'+pagina(s)); pg.goto('file:///tmp/menu.html'); pg.evaluate('document.fonts.ready')
        pg.emulate_media(media='print'); pg.set_viewport_size({'width':718,'height':1050})
        for f in (10.2,9.8,9.4,9,8.7,8.4):
            pg.evaluate("f=>document.documentElement.style.setProperty('--f',f+'pt')",f)
            over=pg.evaluate("[...document.querySelectorAll('.pg')].map(x=>[x.scrollHeight-x.clientHeight,x.scrollWidth-x.clientWidth])")
            if not any(v>2 for o in over for v in o): break
        if any(v>2 for o in over for v in o): raise SystemExit(f'ERRORE il PDF non entra nella pagina: {over}')
        pg.pdf(path=s['pdf'],prefer_css_page_size=True,print_background=True); b.close()
    print('pdf',s['pdf'],f,'pt')

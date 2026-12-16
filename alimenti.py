"""Alimenti ammessi. kcal, P, C sono per 100 g (medie tabelle CREA/USDA, arrotondate).
max = tetto in grammi per pasto (soglie Monash o regola di Davide). pezzo = peso di un'unità.
fmt = confezione per la spesa: (grammi per confezione, singolare, plurale) oppure None."""
def F(nome,cat,k,p,c,max=None,fmt=None,pezzo=None,disp=False):
    return dict(nome=nome,cat=cat,k=k,p=p,c=c,max=max,fmt=fmt,pezzo=pezzo,disp=disp)
FRIGO,VERDE,SECCO='Frigo','Frutta e verdura','Dispensa'
A={
'yogurt':F('Yogurt greco delattosato',FRIGO,65,10,4,fmt=(170,'vasetto da 170 g','vasetti da 170 g')),
'latte':F('Latte delattosato',FRIGO,46,3.4,5,fmt=(1000,'litro','litri')),
'uova':F('Uova',FRIGO,130,10.8,.5,pezzo=('uovo','uova',60)),
'tofu':F('Tofu compatto, al naturale',FRIGO,130,14,2,max=170),
'tempeh':F('Tempeh al naturale',FRIGO,190,19,8,max=170),
'feta':F('Feta',FRIGO,264,14,1,max=50),
'cacioricotta':F('Cacioricotta',FRIGO,210,19,3,max=80),
'parmigiano':F('Parmigiano o Grana',FRIGO,392,33,0,max=40),
'pecorino':F('Pecorino stagionato',FRIGO,387,26,0,max=40),
'emmenthal':F('Emmenthal stagionato',FRIGO,380,28,0,max=40),
'mirtilli':F('Mirtilli (anche surgelati)',VERDE,57,.7,12,max=60),
'fragole':F('Fragole (surgelate)',VERDE,32,.7,7.7,max=65),
'banana':F('Banane ancora sode',VERDE,89,1.1,23,max=100,pezzo=('banana','banane',100)),
'arancia':F('Arance',VERDE,47,.9,12,max=130,pezzo=('arancia','arance',130)),
'mandarini':F('Mandarini',VERDE,53,.8,13,max=90,pezzo=('mandarino','mandarini',70)),
'carote':F('Carote',VERDE,41,.9,8),
'zucchine':F('Zucchine',VERDE,17,1.2,3,max=65),
'spinaci':F('Spinaci (anche surgelati)',VERDE,23,2.9,2,max=150),
'bietole':F('Bietole',VERDE,19,1.8,3,max=150),
'radicchio':F('Radicchio',VERDE,23,1.4,3,max=80),
'insalata':F('Lattuga',VERDE,15,1.4,2.5),
'rucola':F('Rucola',VERDE,25,2.6,2.5),
'cetrioli':F('Cetrioli',VERDE,15,.7,3,max=75),
'pomodorini':F('Pomodorini',VERDE,18,.9,3.9,max=45),
'peperone':F('Peperone rosso',VERDE,30,1,6,max=43),
'fagiolini':F('Fagiolini (anche surgelati)',VERDE,31,1.8,5,max=75),
'patate':F('Patate',VERDE,77,2,17),
'riso':F('Riso (basmati o carnaroli)',SECCO,350,7,79,disp=True),
'pastamais':F('Pasta di riso o di mais',SECCO,355,7,78,fmt=(500,'pacco da 500 g','pacchi da 500 g'),disp=True),
'quinoa':F('Quinoa',SECCO,368,14,60,max=60,disp=True),
'polenta':F('Polenta istantanea',SECCO,360,8,77,disp=True),
'avena':F('Fiocchi d\'avena',SECCO,372,13,60,max=52,disp=True),
'pane':F('Pane bianco a lievito madre',SECCO,270,9,53,max=109),
'gallette':F('Gallette di riso semplici',SECCO,387,8,81,pezzo=('galletta','gallette',8),disp=True),
'lenticchie':F('Lenticchie in scatola, sciacquate',SECCO,116,9,15,max=40),
'piselli':F('Piselli in scatola, sciacquati',SECCO,70,5,9,max=40),
'passata':F('Passata di solo pomodoro',SECCO,35,1.4,6,max=100,fmt=(700,'bottiglia','bottiglie')),
'misurino':F('Proteine in polvere',SECCO,392,76,0,max=25,pezzo=('misurino','misurini',25),disp=True),
'arachidi':F('Burro di arachidi 100%',SECCO,600,25,14,max=32,disp=True),
'noci':F('Noci',SECCO,654,15,10,max=30,disp=True),
'olive':F('Olive',SECCO,145,1,2,disp=True),
'olio':F('Olio extravergine',SECCO,900,0,0,disp=True),
'fondente':F('Cioccolato fondente, almeno 70%',SECCO,580,8,35,max=30,fmt=(100,'tavoletta','tavolette'),disp=True),
'marmellata':F('Marmellata di fragole o arance',SECCO,250,.5,60,max=40,disp=True),
'gel':F('Gel senza polioli (25 g di carboidrati)',SECCO,400,0,100,pezzo=('gel','gel',25),disp=True),
}
# Parole che non devono comparire MAI in un menu o in una spesa
VIETATI=['kiwi','cipoll','scalogno','porro','ricotta','mozzarella','stracchino','miele','agave','maltitolo','sorbitolo','xilitolo','funghi','carciof','cavolfior','hummus']
LEGUMI={'lenticchie','piselli'}

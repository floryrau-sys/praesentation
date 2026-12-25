import maps,math,json
from maps import svg,EU,W,H,pj
OUT='/home/user/praesentation/img/'
T='#3bb4a8';PK='#f08aa8';YL='#f5c84c';OR='#f39b4e';BL='#6fa8dc';GR='#ece8dc'
def save(n,s): open(OUT+n,'w').write(s)
save('eu_staaten.svg',svg({k:T for k in EU},num={k:i+1 for i,k in enumerate(EU)}))
save('eu_stumm.svg',svg({}))
save('eu_stumm_eu.svg',svg({k:T for k in EU}))
yrs=[('1957 Gründer',['BEL','DEU','FRA','ITA','LUX','NLD'],'#1f6f8b'),('1973',['DNK','IRL'],'#3bb4a8'),('1981',['GRC'],'#8fd3c7'),('1986',['ESP','PRT'],'#f5c84c'),
('1995',['AUT','FIN','SWE'],'#f39b4e'),('2004',['CYP','CZE','EST','HUN','LVA','LTU','MLT','POL','SVK','SVN'],'#f08aa8'),('2007',['BGR','ROU'],'#b07cc6'),('2013',['HRV'],'#7a4fa0')]
f={};leg=[]
for t,ks,c in yrs:
    for k in ks:f[k]=c
    leg.append((c,t))
f['GBR']='#c9c4b5';leg.append(('#c9c4b5','Großbritannien: 1973–2020'))
for k in ['ALB','BIH','GEO','MDA','MNE','MKD','SRB','UKR','TUR']:f[k]='#d9e8d0'
leg.append(('#d9e8d0','Beitrittskandidaten'))
save('eu_erweiterung.svg',svg(f,legend=leg,title='Beitritt zur EU'))
sch=['AUT','BEL','BGR','HRV','CZE','DNK','EST','FIN','FRA','DEU','GRC','HUN','ITA','LVA','LTU','LUX','MLT','NLD','POL','PRT','ROU','SVK','SVN','ESP','SWE','ISL','NOR','CHE','LIE']
assert len(sch)==29
f={k:T for k in sch};f['IRL']=PK;f['CYP']=PK
save('eu_schengen.svg',svg(f,legend=[(T,'Schengen-Raum (29 Staaten)'),(PK,'EU, aber nicht Schengen')],title='Schengen-Raum 2026'))
euro=['AUT','BEL','BGR','HRV','CYP','EST','FIN','FRA','DEU','GRC','IRL','ITA','LVA','LTU','LUX','MLT','NLD','PRT','SVK','SVN','ESP'];assert len(euro)==21
f={k:YL for k in euro}
for k in set(EU)-set(euro):f[k]=BL
save('eu_euro.svg',svg(f,legend=[(YL,'Euro (21 Staaten)'),(BL,'EU, eigene Währung')],title='Eurozone 2026'))
bip={'LUX':239,'IRL':237,'NLD':134,'DNK':127,'AUT':117,'DEU':115,'BEL':115,'SWE':110,'MLT':110,'FIN':101,'FRA':98,'ITA':96,'ESP':92,'CYP':93,'CZE':91,'SVN':91,'LTU':87,'POL':81,'PRT':81,'ROU':79,'EST':79,'HRV':78,'HUN':76,'SVK':75,'LVA':71,'BGR':68,'GRC':68}
assert len(bip)==27
def cl(v): return '#1a7f4b' if v>=125 else '#69b87a' if v>=100 else '#f5c84c' if v>=85 else '#f39b4e' if v>=75 else '#e0525e'
save('eu_reich_arm.svg',svg({k:cl(v) for k,v in bip.items()},legend=[('#1a7f4b','über 125 (sehr reich)'),('#69b87a','100 bis 125'),('#f5c84c','85 bis 100'),('#f39b4e','75 bis 85'),('#e0525e','unter 75 (ärmer)')],title='Wirtschaftskraft je EW (EU = 100)'))
# Lieferwege nach Eisenach
ex,ey=pj(10.32,50.98)
src=[(2.35,48.85,'Frankreich'),(-3.7,40.4,'Spanien'),(19.0,50.3,'Polen'),(14.4,50.1,'Tschechien'),(19.0,47.5,'Ungarn'),(9.2,45.5,'Italien'),(4.9,52.3,'Niederlande'),(15.3,47.1,'Österreich')]
ar=['<defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0,0L10,5L0,10Z" fill="#d62f6a"/></marker></defs>']
txt=[]
for lo,la,n in src:
    x,y=pj(lo,la);dx,dy=ex-x,ey-y;d=math.hypot(dx,dy);x2,y2=ex-dx/d*22,ey-dy/d*22
    mx,my=(x+x2)/2-dy*0.12,(y+y2)/2+dx*0.12
    ar.append(f'<path d="M{x:.0f},{y:.0f}Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}" fill="none" stroke="#d62f6a" stroke-width="5" marker-end="url(#a)" stroke-linecap="round"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#d62f6a"/>')
    txt.append((round(x),round(y-14) if n=='Niederlande' else round(y+30),n,20))
ar.append(f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="14" fill="#f5c84c" stroke="#16357a" stroke-width="4"/>')
txt.append((round(ex),round(ey-24),'Eisenach',24))
save('eu_lieferwege.svg',svg({k:'#d9eee9' for k in EU},extra=''.join(ar),txt=txt))
def pct(lo,la): x,y=pj(lo,la); return [round(x/W*100,2),round(y/H*100,2)]
json.dump({'ratio':round(W/H,3),'bruessel':pct(4.35,50.85),'eisenach':pct(10.32,50.98),'cottbus':pct(14.33,51.76),'schleiz':pct(11.81,50.58)},open('/home/user/eu/pos.json','w'))
print(open('/home/user/eu/pos.json').read())

import json,math
from shapely.geometry import shape,box,MultiPolygon,Polygon
from shapely.ops import transform
D=json.load(open('/home/user/eu/ne50.geojson'))['features']
L0,P0=math.radians(12),math.radians(52)
def laea(lon,lat):
    l,p=math.radians(lon),math.radians(lat)
    k=math.sqrt(2/(1+math.sin(P0)*math.sin(p)+math.cos(P0)*math.cos(p)*math.cos(l-L0)))
    return k*math.cos(p)*math.sin(l-L0), -k*(math.cos(P0)*math.sin(p)-math.sin(P0)*math.cos(p)*math.cos(l-L0))
# frame
PTS=[laea(*p) for p in [(-11,52),(-10,37),(26,70.3),(30,70),(34.8,34.5),(36,41),(14.5,34.6),(25,34.6)]]
X0=min(p[0] for p in PTS);X1=max(p[0] for p in PTS);Y0=min(p[1] for p in PTS);Y1=max(p[1] for p in PTS)
S=1200/(X1-X0); W=1200; H=round((Y1-Y0)*S)
def pj(x,y,z=None):
    a,b=laea(x,y); return ((a-X0)*S,(b-Y0)*S)
FR=box(-5,-5,W+5,H+5)
C={}
for f in D:
    iso=f['properties']['ADM0_A3']
    g=shape(f['geometry'])
    if g.bounds[2]<-40 or g.bounds[0]>75 or g.bounds[3]<25: continue
    g=g.intersection(box(-40,25,75,85))
    if g.is_empty: continue
    g=transform(pj,g).intersection(FR)
    if not g.is_empty: C[iso]=g
def path(g):
    ps=g.geoms if hasattr(g,'geoms') else [g]; o=[]
    for p in ps:
        if not isinstance(p,Polygon): continue
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords); o.append('M'+'L'.join(f'{x:.1f},{y:.1f}' for x,y in c)+'Z')
    return ''.join(o)
P={k:path(g) for k,g in C.items()}
LBL={'MLT':(0,0),'CYP':(0,0),'LUX':(0,0),'HRV':(-8,-14),'SVN':(-6,-4),'BEL':(-6,0),'NLD':(0,4),'DNK':(-6,6),'GRC':(-12,-10),'PRT':(0,0),'SWE':(-12,40),'FIN':(0,30),'ITA':(10,-30),'FRA':(10,0),'NOR':(-40,60)}
def lab(iso):
    g=C[iso]
    if isinstance(g,MultiPolygon): g=max(g.geoms,key=lambda p:p.area)
    p=g.representative_point(); dx,dy=LBL.get(iso,(0,0)); return p.x+dx,p.y+dy
EU=['BEL','BGR','DNK','DEU','EST','FIN','FRA','GRC','IRL','ITA','HRV','LVA','LTU','LUX','MLT','NLD','AUT','POL','PRT','ROU','SWE','SVK','SVN','ESP','CZE','HUN','CYP']
def svg(fill,num=None,legend=None,title=None,txt=None,extra=''):
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',f'<rect width="{W}" height="{H}" fill="#cfe3f0"/>']
    for iso,d in P.items():
        o.append(f'<path d="{d}" fill="{fill.get(iso,"#ece8dc")}" stroke="#8a8a8a" stroke-width="0.7" stroke-linejoin="round" fill-rule="evenodd"/>')
    for iso in ['MLT','LUX','CYP']:
        if iso in fill and fill[iso] not in('#ece8dc','#d9eee9'):
            x,y=lab(iso); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{fill[iso]}" stroke="#555" stroke-width="1"/>')
    o.append(extra)
    for iso,n in (num or {}).items():
        x,y=lab(iso)
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="#fff" stroke="#16357a" stroke-width="2.6"/><text x="{x:.1f}" y="{y+5.5:.1f}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="15" fill="#16357a">{n}</text>')
    for x,y,t,s in (txt or []):
        o.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial" font-weight="700" font-size="{s}" fill="#16357a" stroke="#fff" stroke-width="4" paint-order="stroke">{t}</text>')
    if legend:
        x0,y0=14,170; h=24*len(legend)+18+(26 if title else 0)
        o.append(f'<rect x="{x0}" y="{y0}" width="285" height="{h}" rx="8" fill="#fff" fill-opacity="0.94" stroke="#999"/>')
        y=y0+26
        if title: o.append(f'<text x="{x0+12}" y="{y}" font-family="Arial" font-weight="700" font-size="17" fill="#222">{title}</text>'); y+=26
        for col,t in legend:
            o.append(f'<rect x="{x0+12}" y="{y-14}" width="24" height="17" fill="{col}" stroke="#777"/><text x="{x0+44}" y="{y}" font-family="Arial" font-size="16" fill="#222">{t}</text>'); y+=24
    o.append('</svg>'); return '\n'.join(o)
if __name__=='__main__':
    print(W,H)
    open('/tmp/test.svg','w').write(svg({k:'#3bb4a8' for k in EU},num={k:i+1 for i,k in enumerate(EU)}))

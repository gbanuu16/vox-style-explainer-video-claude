import json,collections,sys,os
A=json.load(open('.vox/audit.json'))
cam={round(t,1):(s,x) for t,s,x in A['cam']}
def camat(t): return cam.get(round(round(t/0.2)*0.2,1),(1,0))
# zona pemateri pada framing 100% — dari .vox/zones.json (scripts/zones.sh), default = pemateri di tengah frame
Z=json.load(open('.vox/zones.json')) if os.path.exists('.vox/zones.json') else {}
HEAD=tuple(Z.get('head',(790,190,1100,570))); BODY=tuple(Z.get('body',(600,540,1300,720)))
FX,FY=map(float,Z.get('face',(950,420)))
if not Z: print('PERINGATAN: .vox/zones.json belum ada — memakai zona default (pemateri di tengah). Jalankan scripts/zones.sh.')
def tf(b,s,x): return (FX+(b[0]-FX)*s+x, FY+(b[1]-FY)*s, FX+(b[2]-FX)*s+x, FY+(b[3]-FY)*s)
def ov(a,b):
    w=min(a[2],b[2])-max(a[0],b[0]); h=min(a[3],b[3])-max(a[1],b[1])
    return (w,h) if w>8 and h>8 and w*h>400 else None
sub={round(t,1):v for t,v in A['comps'].get('subs',[])}; chp={round(t,1):v for t,v in A['comps'].get('chapters',[])}
LOGO=('wm-logo',1806,18,1888,100,0)
iss=collections.defaultdict(list)
OK_PAIRS=set(tuple(p) for p in Z.get('ok_pairs',[]))   # pasangan tumpuk yang DISENGAJA (coret di atas ikon, jari menekan tombol)
def okpair(a,b): return a.endswith('sp') or b.endswith('sp') or (a,b) in OK_PAIRS or (b,a) in OK_PAIRS
for cid,fr in A['comps'].items():
    if not cid.endswith('-th'): continue
    for t,vis in fr:
        s,x=camat(t); k=round(round(t/0.2)*0.2,1)
        others=[('SUB:'+v[0],)+tuple(v[1:]) for v in sub.get(k,[])]+[('CH:'+v[0],)+tuple(v[1:]) for v in chp.get(k,[])]+[LOGO]
        for i,a in enumerate(vis):
            b=a[1:5]
            for nm,box in (('WAJAH',HEAD),('BADAN',BODY)):
                o=ov(b,tf(box,s,x))
                if o: iss[(cid,a[0],nm)].append((t,o))
            for c in vis[i+1:]:
                if a[5] or c[5] or okpair(a[0],c[0]): continue
                o=ov(b,c[1:5])
                if o: iss[(cid,a[0],c[0])].append((t,o))
            for c in others:
                if a[5] or (x < -100 and (c[0].startswith('SUB') or c[0]=='wm-logo' or c[0].startswith('CH'))): continue   # saat split: subtitle pindah kiri, logo/label disembunyikan (di index.html)
                o=ov(b,c[1:5])
                if o: iss[(cid,a[0],c[0].split(':')[0] if c[0].startswith('SUB') else c[0])].append((t,o))
rows=[]
for (cid,a,b),v in iss.items():
    ts=[t for t,_ in v]; mx=max(o[0]*o[1] for _,o in v)
    if len(ts)<2: continue   # < 0.4 dtk: transisi masuk/keluar
    rows.append((cid,ts[0],ts[-1],len(ts)*0.2,a,b,max(o for _,o in v)))
rows.sort(key=lambda r:r[1])
for r in rows: print(f"{r[0]} {r[1]:7.1f}-{r[2]:7.1f} ({r[3]:4.1f}s) {r[4]:>12} x {r[5]:<14} {r[6]}")
print(len(rows),'masalah')

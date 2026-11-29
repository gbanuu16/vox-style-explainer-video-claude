#!/usr/bin/env python3
"""Tahap 4b — jump cut jadi dissolve halus (8 frame) tanpa mengubah durasi/sinkron. Jalankan dari folder proyek SETELAH master.py:
   cd <proyek> && python3 $S/smooth.py     (cadangan master tajam: assets/th_hard.mp4)"""
import json,subprocess,os,shutil,concurrent.futures as cf
c=json.load(open('.vox/clips.json'));cuts=json.load(open('.vox/cuts.json'))
def cnt(a):
    ci,t0,t1=a[:3]
    r=subprocess.run(['ffmpeg','-v','error','-i',c[ci-1]['path'],'-an','-vf',f'trim={t0}:{t1},setpts=PTS-STARTPTS,fps=30,scale=64:36','-f','framemd5','-'],capture_output=True,text=True).stdout
    return sum(1 for l in r.split('\n') if l and not l.startswith('#'))
with cf.ThreadPoolExecutor(8) as ex: n=list(ex.map(cnt,cuts))
T=0;st=[]
for k in n: st.append(T);T+=k
json.dump(dict(frames=n,start=st),open('.vox/segframes.json','w'))
N=8
sf=json.load(open('.vox/segframes.json'))
mk='.vox/smoothed.txt'   # master sudah di-smooth? (mtime th.mp4 tercatat) -> pakai cadangan tajam; master baru -> cadangkan
if not (os.path.exists(mk) and open(mk).read()==str(os.path.getmtime('assets/th.mp4')) and os.path.exists('assets/th_hard.mp4')):
    shutil.copy('assets/th.mp4','assets/th_hard.mp4')
inp=['-i','assets/th_hard.mp4'];srcs={}
def src(ci):
    if ci not in srcs: srcs[ci]=len(srcs)+1; inp.extend(['-i',c[ci-1]['path']])
    return srcs[ci]
f=[];ov=[];plan=[]
W=f"(N+1)/{N+1}";S=f"({W})*({W})*(3-2*({W}))"   # smoothstep, bobot klip baru
mt=[]  # split master
for i in range(1,len(cuts)):
    A=cuts[i-1];B=cuts[i];F=sf['start'][i]
    if A[2]+N/30+.08<=c[A[0]-1]['duration']:
        k=src(A[0]);mode='tail';a0=F
        f.append(f'[{k}:v]trim={A[2]}:{A[2]+N/30+.2},setpts=PTS-STARTPTS,fps=30,trim=end_frame={N},format=yuv420p,setpts=PTS-STARTPTS[x{i}]')
        old,new=f'x{i}',f'm{i}'
    elif B[1]-N/30-.08>=0:
        k=src(B[0]);mode='pre';a0=F-N
        f.append(f'[{k}:v]trim={B[1]-N/30-.2}:{B[1]},setpts=PTS-STARTPTS,fps=30,reverse,trim=end_frame={N},reverse,format=yuv420p,setpts=PTS-STARTPTS[x{i}]')
        old,new=f'm{i}',f'x{i}'
    else:
        mode='hold';a0=F
        f.append(f'[h{i}]trim=start_frame=0:end_frame=1,setpts=PTS-STARTPTS,loop=loop={N-1}:size=1,setpts=N/30/TB[x{i}]')
        old,new=f'x{i}',f'm{i}'
    plan.append((i,F,mode,a0));mt.append((i,a0,mode,F))
# master pieces
outs=['base']+[f'm{i}' for i,*_ in mt]+[f'h{i}' for i,_,m,_ in mt if m=='hold']
f.insert(0,f'[0:v]split={len(outs)}'+''.join(f'[{o}]' for o in outs))
for i,a0,mode,F in mt:
    f.append(f'[m{i}]trim=start_frame={a0}:end_frame={a0+N},setpts=PTS-STARTPTS[mm{i}]')
for i,a0,mode,F in mt:
    if mode=='hold': f[[j for j,x in enumerate(f) if x.startswith(f'[h{i}]')][0]]=f'[h{i}]trim=start_frame={F-1}:end_frame={F},setpts=PTS-STARTPTS,loop=loop={N-1}:size=1,setpts=N/30/TB[x{i}]'
    A_,B_=(f'x{i}',f'mm{i}') if mode in('tail','hold') else (f'mm{i}',f'x{i}')
    f.append(f'[{A_}][{B_}]blend=all_expr=\'A*(1-{S})+B*{S}\',setpts=PTS-STARTPTS+{a0}/30/TB[p{i}]')
cur='base'
for i,a0,mode,F in mt:
    f.append(f'[{cur}][p{i}]overlay=eof_action=pass:repeatlast=0[o{i}]');cur=f'o{i}'
f.append(f'[{cur}]format=yuv420p[ov]')
open('.vox/smooth_fc.txt','w').write(';\n'.join(f))
for p in plan: print(p)
subprocess.run(['ffmpeg','-v','error','-stats','-y',*inp,'-/filter_complex','.vox/smooth_fc.txt','-map','[ov]','-map','0:a','-c:v','libx264','-preset','medium','-crf','16','-profile:v','high','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-g','30','-c:a','copy','-movflags','+faststart','assets/th.mp4'],check=True)
open(mk,'w').write(str(os.path.getmtime('assets/th.mp4')))
print('== dissolve di', len(plan), 'potongan -> assets/th.mp4')

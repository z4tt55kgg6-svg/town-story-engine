"""stills.py <clip> <out> [beats]: one still per shot (62% through), contact sheet."""
import sys,os,json,subprocess
from concurrent.futures import ThreadPoolExecutor
R='/home/user/cocajolaoffical/town-story-engine';B=R+'/bounce'
clip,out=sys.argv[1:3];os.makedirs(out,exist_ok=True)
src=open(B+'/render/blender_render.py',encoding='utf8').read()
i=src.index('bpy.ops.render.render(animation=True)')
src=src[:i]+'''
for _f in [int(v) for v in opt("--list","1").split(",")]:
    scene.frame_set(_f); scene.render.filepath=os.path.join(outdir,"%04d.png"%_f); bpy.ops.render.render(write_still=True)
print("RENDERED")
'''
code='import sys\n__file__=%r\nsys.path.insert(0,%r)\n'%(B+'/render/blender_render.py',B+'/render')+src.replace('from __future__','#')
rs=out+'/_r.py';open(rs,'w').write(code)
sys.path[:0]=[B+'/core',B+'/moves',B+'/camera',B+'/tools',R]
import importlib.util
sp=importlib.util.spec_from_file_location('story',clip+'/story.py');st=importlib.util.module_from_spec(sp);sp.loader.exec_module(st)
import anim
want=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else range(len(st.SEGMENTS))
jobs=[]
for i in want:
    os.environ['SEG']=str(i);s=st.build(i);n=int(round(s.duration*24));c=sorted(set(x[0] for x in s.cuts))+[s.duration]
    fr=[min(n,max(1,int((a+.62*(b-a))*24)+1)) for a,b in zip(c,c[1:])]
    if i==0: fr=[3]+fr
    bk=out+'/b%02d.json'%i;anim.save(s.bake(24),bk);jobs.append((i,bk,fr))
def go(j):
    i,bk,fr=j;d=out+'/b%02d'%i;os.makedirs(d,exist_ok=True)
    r=subprocess.run(['blender','-b','--python',rs,'--',bk,d,'--res','270x480','--samples','4','--list',','.join(map(str,fr))],capture_output=True,text=True)
    if 'RENDERED' not in r.stdout: print(i,'FAIL rc',r.returncode,r.stdout[-600:],r.stderr[-1500:],flush=True)
    else: print(i,'ok',flush=True)
with ThreadPoolExecutor(1) as ex: list(ex.map(go,jobs))
from PIL import Image,ImageDraw
im=[(i,f,out+'/b%02d/%04d.png'%(i,f)) for i,_,fr in jobs for f in fr if os.path.exists(out+'/b%02d/%04d.png'%(i,f))]
W=8
for k in range(0,len(im),24):
    c=im[k:k+24];sh=Image.new('RGB',(W*216,-(-len(c)//W)*384))
    for q,(i,f,p) in enumerate(c):
        a=Image.open(p).convert('RGB').resize((216,384));ImageDraw.Draw(a).text((4,4),'b%d f%d'%(i,f),fill='red');sh.paste(a,(q%W*216,q//W*384))
    sh.save(out+'/sheet%d.jpg'%(k//24))

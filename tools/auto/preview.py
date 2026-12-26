"""Render every segment of a clip (3 tries each), then join + captions + sound."""
import os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
clip,res,samples,quality,jobs=sys.argv[1:6]
R='/home/user/cocajolaoffical/town-story-engine';B=R+'/bounce'
sys.path.insert(0,B+'/tools')
import plan_story
segs=plan_story.load(clip)[1]
def go(i):
    out='%s/segs/%d'%(clip,i)
    mark=out+'/finished'
    if os.path.exists(mark) and os.path.getmtime(mark)>os.path.getmtime(clip+'/plan.json'):
        print('segment',i,'already done',flush=True); return True
    cmd=[sys.executable,B+'/run.py',clip+'/story.py','--fps','24','--res',res,'--samples',samples,'--quality',quality,'--sheet-only','--out',out]
    for k in range(3):
        r=subprocess.run(cmd,env=dict(os.environ,SEG=str(i)),capture_output=True,text=True,cwd=R)
        ok='done ->' in r.stdout
        print('segment',i,'ok' if ok else 'FAILED try %d'%(k+1),flush=True)
        if ok:
            open(mark,'w').close(); return True
    print(r.stdout[-1500:],r.stderr[-1500:],flush=True); return False
with ThreadPoolExecutor(int(jobs)) as ex: res_=list(ex.map(go,range(len(segs))))
if not all(res_): sys.exit('some segments failed')
subprocess.run([sys.executable,B+'/tools/story_render.py',clip,'--only-post'],check=True,cwd=R)

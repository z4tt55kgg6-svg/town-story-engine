import json,copy
R='/home/user/cocajolaoffical/town-story-engine/bounce/clips/'
sh=json.load(open(R+'no_mirrors/plan.json'))['beats']
cast={"leo":"red","copy":"red","kid":"theo","kidcopy":"theo","mia":"mia","mom":"mom","momcopy":"mom","mayor":"mayor",
"nora":"nora","kai":"kai","zoe":"zoe","lunch":"lunchlady","teacher":"teacher","principal":"principal",
"tess":"tess","skye":"skye","remy":"remy","rosa":"rosa","milo":"milo"}
B=[]
FR=[0,-8.8,0,-1.0]                       # inside the wall mirror
def D(who,do,at=0,**k): return dict(who=who,do=do,at=at,**k)
def F(who,f,at=0): return D(who,"face",at,face=f)
def H(who,at=0,**k): return D(who,"hold",at,item=k.pop("item","hand_mirror"),**k)
def P(who,at,pose,face=None,**k):
    d=D(who,"pose",at,pose=pose,**k)
    if face:d["face"]=face
    return d
def V(on,at=0,az=0,size="medium",**k):
    d=dict(at=at,on=on,size=size,az=az,height=k.pop("height","chest"));d.update(k)
    if isinstance(on,list): d["world_az"]=True
    return d
def W(on,at=0,az=0,**k): return V(on,at,az,world_az=True,**k)
def beat(text,set,place,do,shots,**k): B.append(dict(text=text,set=set,place=place,do=do,shots=shots,**k))
def old(i,text=None,**k):
    b=copy.deepcopy(sh[i]); b["text"]=text or b["text"]; b.update(k); B.append(b); return b
UP={"arms.swing":[168,168],"arms.raise":[-35,-35]}
HOF={"arms.swing":[140,140],"arms.twist":[34,34],"head.nod":18}
L1=dict(life=[1,1]); L0=dict(life=[0,0])
old(0);old(1);old(2)
beat("Zoe peeked into a puddle.","school_front",{"zoe":[0,-1.8,0]},
 [F("zoe","happy"),P("zoe","w1",{"torso.pitch":18,"head.nod":2,"arms.swing":[-15,-15]},"shock",keep=True)],
 [V(["zoe","prop:puddle"],0,18),V("zoe","w3",-20)],props=[{"prop":"puddle","pos":[0,1.6,0.05]}],sfx=[["sparkle","w4",.5]],**L1)
beat("Now she walks to school backwards.","school_front",{"zoe":[-4,0.5,90]},
 [F("zoe","smug"),D("zoe","backwards",0,dist=8,dur=1.75)],[V("zoe",0,-45,follow=True)],**L1)
beat("The lunch lady stared at a shiny tray.","cafeteria",{"lunch":[0,-1,0]},
 [H("lunch",0,item="tray",face="happy"),D("lunch","look","w3",nod=16),F("lunch","shock","w6")],
 [V("lunch",0,20),V("lunch","w5",-15,size="close")],sfx=[["sparkle","w6",.5]],**L0)
beat("Now she serves dessert first.","cafeteria",{"lunch":[-2.2,-.5,-42],"nora":[2.2,-.5,42]},
 [F("lunch","smug"),F("nora","joy"),D("lunch","give","w3",to="nora",item="cookie",yaws=[-42,42])],
 [V(["lunch","nora"],0,-8)],**L0)
beat("Nobody complained.","cafeteria",{"nora":[2.2,0,12],"kai":[-2.2,0,-12]},
 [F("nora","joy"),F("kai","joy"),D("nora","eat",0,item="cookie"),D("kai","eat",0,item="cookie")],[V(["nora","kai"],0,0)],**L0)
beat("There are two things to know about reflections.","bedroom",{"kid":[3.8,-5.4,35],"kidcopy":FR},
 [F("kid","sus"),F("kidcopy","smug"),D("kid","point","w2",xy=[0,-6],face="sus"),P("kidcopy","w3",{"arms.swing":[72,80],"arms.twist":[62,58]},"evil",keep=True)],
 [V(["kid","kidcopy"],0,6),V("kidcopy","w4",0)])
beat("One, they do everything backwards.","school_front",{"kidcopy":[-3,1.4,90],"zoe":[-8.4,-.6,90]},
 [F("kidcopy","smug"),F("zoe","smug"),D("kidcopy","backwards",0,dist=8,dur=1.68),D("zoe","backwards",0,dist=8,dur=1.68)],
 [V("kidcopy",0,-40,follow=True)],**L1)
b=old(12,"Two, if they ever see a mirror, they get sucked back in.")
b["place"]={"kidcopy":[0,-3.2,0]}
b["do"]=[F("kidcopy","smug"),D("kidcopy","shock","w6"),P("kidcopy","w7",{"arms.swing":[95,95]},"scream",keep=True),
 D("kidcopy","backwards","w8",dist=5.6,dur=.6),D("kidcopy","sink","w10-0.1",to=-1.0,dur=.2),D("kidcopy","vanish","w11+0.15")]
b["shots"]=[V("kidcopy",0,20),V("kidcopy","w7",-8)];b["sfx"]=[["whoosh","w9",.8]]
beat("I'm Leo, and I've never seen my own face.","school_hall",{"leo":[0,0,0]},
 [D("leo","wave",0,face="happy"),P("leo","w5",HOF,"worried",keep=True)],[V("leo",0,-18),V("leo","w4",15,size="close")],**L1)
beat("My best friend Mia says it's fine.","school_hall",{"leo":[2.3,0,30],"mia":[-2.3,0,-30]},
 [F("leo","worried"),F("mia","happy"),D("mia","wave","w3",face="talk")],[V(["leo","mia"],0,0)],**L1)
beat("But she waited way too long to say it.","school_hall",{"leo":[2.3,0,35],"mia":[-2.3,0,-10]},
 [F("leo","sus"),F("mia","worried"),D("mia","look","w2",turn=-50),D("leo","look","w4",turn=20)],
 [W("mia",0,-10),W("leo","w4",10)],**L1)
old(4,"Then I found a mirror in my bedroom.");old(5);old(6);old(7);old(8);old(9,life=[1,0]);b=old(10)
b["do"]=[d for d in b["do"] if d["do"]!="turn"]
for d in b["do"]:
    if d["do"]=="give": d.update(at="w3+0.2",yaws=[-42,42])
beat("Then it showed my mom the mirror.","bedroom",{"copy":[4.2,-5.6,35],"mom":[-2.9,-5.2,-50],"momcopy":FR},
 [F("copy","smug"),F("mom","happy"),F("momcopy","evil"),D("copy","point","w2",xy=[0,-6.5],face="smug"),D("mom","shock","w6")],
 [V(["copy","momcopy","mom"],0,0)],sfx=[["sparkle","w6",.5]])
beat("Her reflection climbed out,","bedroom",{"mom":[3.4,-4.6,25],"momcopy":FR},
 [F("mom","shock"),F("momcopy","evil"),D("momcopy","sink","w1",to=0,dur=.25),D("momcopy","run","w1",to=[-1.4,-4.8],stop=True)],
 [V(["mom","momcopy"],0,8)],sfx=[["whoosh","w1",.7]])
beat("and my real mom was stuck inside.","bedroom",{"mom":FR,"momcopy":[-3.2,-4.4,-15]},
 [F("mom","terror"),F("momcopy","smug"),P("mom","w4",{"arms.swing":[95,95]},"scream",keep=True)],
 [V(["momcopy","mom"],0,-5),W("mom","w4",0)],sfx=[["thud","w5",.5]])
bang=[P("mom",.05+.17*k,{"larm.swing":120 if k%2 else 80,"rarm.swing":80 if k%2 else 120,"arms.raise":[4,4]},"scream",keep=True,dur=.1) for k in range(6)]
for d in bang:d.pop("dur")
beat("She was banging on the glass,","bedroom",{"mom":FR},bang,[W("mom",0,-12)],
 sfx=[["thud",.1+.17*k,.45] for k in range(5)])
beat("and I couldn't hear a thing.","bedroom",{"mom":FR,"leo":[3.6,-5.2,40]},
 [D(**{**d}) if 0 else d for d in copy.deepcopy(bang)]+[F("leo","worried"),P("leo","w2",{"rarm.swing":118,"rarm.twist":42,"head.tilt":12},"sus",keep=True)],
 [V(["leo","mom"],0,6)])
beat("I had to get her out, fast.","bedroom",{"mom":FR,"leo":[2.8,-4.2,10]},
 [F("mom","cry"),F("leo","angry"),P("leo","w0",{"arms.raise":[30,30],"arms.swing":[20,20]},"angry"),D("leo","run","w6+0.3",to=[7,3],stop=False)],
 [V("leo",0,12)],sfx=[["whoosh","w6",.6]])
beat("So I ran to my teacher for help.","school_hall",{"leo":[5.6,.6,90],"teacher":[-3.8,0,-60]},
 [F("leo","scream"),F("teacher","neutral"),D("leo","run",0,to=[2.6,.6],stop=True),D("leo","turn","w5",yaw=50)],[V("leo",0,56,follow=True),V(["leo","teacher"],"w6",0)],**L0)
beat("She nodded, and walked away backwards.","school_hall",{"leo":[3,.6,60],"teacher":[-1.6,0,-60]},
 [F("teacher","blank"),F("leo","worried"),D("teacher","nod",.05),F("teacher","smug","w2"),D("teacher","backwards","w3",dist=5,dur=1.2),D("leo","shock","w5")],
 [W("teacher",0,-25),V("teacher","w3",25,follow=True)],**L0)
beat("I ran to the principal.","school_hall",{"leo":[5.6,.6,90],"principal":[-3.6,0,-60]},
 [F("leo","scream"),F("principal","neutral"),D("leo","run",0,to=[2.8,.6],stop=True),D("leo","turn","w3",yaw=50)],[V("leo",0,40,follow=True),V(["leo","principal"],"w4+0.05",-10)],**L0)
beat("He walked away backwards too!","school_hall",{"leo":[3,.6,60],"principal":[-1.6,0,-60]},
 [F("principal","smug"),F("leo","shock"),D("principal","backwards","w1",dist=5,dur=1.2),P("leo","w4",UP,"scream")],
 [V(["leo","principal"],0,-6)],**L0)
nine=["teacher","principal","lunch","nora","kai","tess","skye","remy","rosa"]
pl={"leo":[0,3.2,0]};do=[F("leo","shock"),D("leo","look",.1,turn=60),D("leo","look","w3",turn=-60),P("leo","w5",UP,"scream",keep=True)]
for k,n in enumerate(nine):
    pl[n]=[(k-4)*2.9-3.2,-4.4 if k%2 else -.9,90]
    do+= [F(n,"smug" if k%3 else "evil"),D(n,"backwards",0,dist=7,dur=2.44)]
beat("I counted nine reflections in one hallway.","school_hall",pl,do,[W("leo",0,0),W("leo","w3",8,size="wide",height="high")],**L0)
beat("Only one person could save us.","school_hall",{"leo":[0,0,0]},
 [P("leo",0,{"rarm.swing":118,"rarm.twist":42,"head.tilt":12},"worried",keep=True),P("leo","w4",{"rarm.swing":172,"rarm.raise":-10},"joy",keep=True)],
 [V("leo",0,20),V("leo","w4",-10,size="close")],sfx=[["ding","w4",.5]],**L1)
beat("The mayor!","school_front",{"mayor":[0,.5,0]},
 [P("mayor",0,{"arms.raise":[26,26],"arms.twist":[22,22]},"grin",keep=True)],[V("mayor",0,15,height="ground")],sfx=[["sparkle",.05,.6]],**L1)
b=old(3,"He made the rule himself.");b["do"][1]["at"]="w0";b["shots"][1]["at"]="w2";b["signs"][0]["show"]="w1"
beat("I told him everything.","school_front",{"leo":[2.4,.5,48],"mayor":[-2.4,.5,-48]},
 [H("leo",0,face="scream",arm="down"),F("leo","scream"),F("mayor","neutral"),P("leo","w1",{"larm.swing":120,"larm.raise":25},"scream",keep=True),D("mayor","nod","w2")],
 [V(["leo","mayor"],0,0)],**L1)
beat("He smiled, and he took my mirror.","school_front",{"leo":[2.2,.5,42],"mayor":[-2.2,.5,-42]},
 [F("mayor","happy"),F("leo","happy"),D("leo","give","w4",to="mayor",item="hand_mirror",yaws=[42,-42]),D("mayor","look","w5",turn=-45),F("mayor","smug","w5")],
 [W("mayor",0,-10),V(["leo","mayor"],"w2",10)],**L1)
beat("Then he waved goodbye, and walked away backwards.","school_front",{"leo":[4.4,.5,50],"mayor":[-.6,.5,-50]},
 [H("mayor",0,arm="down"),F("leo","happy"),D("mayor","wave","w1",side="l",face="smug"),D("mayor","backwards","w5",dist=6,dur=1.3),D("leo","shock","w7")],
 [W("mayor",0,-15),V(["leo","mayor"],"w4",8)],**L1)
beat("That's when I realized","school_front",{"leo":[0,.5,0]},[F("leo","blank"),D("leo","shock","w3")],
 [V("leo",0,15,size="close",punch="w3")],sfx=[["rise",0,.5]],**L1)
beat("why nobody is allowed to own mirrors.","school_front",{"mayor":[0,.5,-20]},
 [H("mayor",0,arm="down"),F("mayor","smug"),D("mayor","look","w3",turn=-40),F("mayor","evil","w4")],[V("mayor",0,20)],**L1)
beat("The mayor was a reflection too!","school_front",{"mayor":[0,.5,0]},
 [F("mayor","evil"),P("mayor","w2",UP,"evil",keep=True)],[V("mayor",0,-18,height="ground",punch="w4")],sfx=[["thud","w4",.6]],**L1)
beat("He pointed right at me.","school_front",{"leo":[3,1,55],"mayor":[-3,.5,-55]},
 [F("leo","terror"),D("mayor","point","w1",xy=[3,1.5],face="furious"),D("leo","shock","w3")],[V(["leo","mayor"],0,-6)],**L1)
beat("Every reflection in town started running.","school_front",{"leo":[-1,1.6,-90],"teacher":[-8,1.6,90],"principal":[-12,-1.6,90],"kai":[-16,1.6,90],"lunch":[-20,-1.6,90]},
 [F("leo","scream"),D("leo","run",0,to=[18,1.6],stop=False)]+[x for n in("teacher","principal","kai","lunch") for x in(F(n,"evil"),D(n,"backwards",.05,dist=17,dur=1.7,run=True))],
 [V("teacher",0,-35,follow=True),V("leo","w4",38,follow=True)],**L0)
fp={"teacher":[-6,1.8,90],"kai":[-12.8,-1.2,90],"principal":[-19.6,1.8,90]}
do=[]
for k,n in enumerate(fp): do+=[F(n,"evil"),D(n,"backwards",0,dist=9,dur=.95+.1*k,run=True),D(n,"fall_back",1.0+.1*k)]
beat("They were running backwards, so they kept falling over.","school_front",fp,do,
 [V("teacher",0,-35,follow=True),V("teacher",.95,-50,height="high",size="medium",pose_at=1.5,kick=1.15)],**L0)
beat("But there were too many of them.","school_front",{"leo":[0,2.2,0],"teacher":[-3.6,.6,-60],"principal":[3.6,.6,60],"kai":[-6.6,-.8,-55],"nora":[6.6,-.8,55],"skye":[-2,-2.6,-15],"remy":[2,-2.6,15],"rosa":[-9.5,.8,-70],"tess":[9.5,.8,70]},
 [F("leo","terror"),D("leo","look",.1,turn=28),D("leo","look",.7,turn=-28)]+[F(n,"evil") for n in("teacher","principal","kai","nora","skye","remy","rosa","tess")],
 [W("leo",0,0,size="medium")],**L0)
beat("Then Mia grabbed my hand.","school_front",{"leo":[1.35,.5,0],"mia":[-5,.5,-90]},
 [F("leo","terror"),D("mia","run",0,to=[-1.35,.5],stop=True),D("mia","turn","w2",yaw=-5),P("mia","w2+0.4",{"rarm.raise":38},"angry",keep=True),P("leo","w2+0.4",{"larm.raise":38},"shock",keep=True)],
 [W("leo",0,0),V(["leo","mia"],"w2+0.25",0)],contacts=[["mia","leo","w1","end"]],**L0)
beat("She was holding a tiny mirror.","school_front",{"mia":[0,.5,0]},[H("mia",.05,face="smug")],[V("mia",0,25)],sfx=[["sparkle","w5",.6]],life=[1,0])
beat("She'd been hiding it for years!","school_front",{"leo":[2.4,.5,40],"mia":[-2.4,.5,-15]},
 [H("mia",0,face="grin"),F("leo","shock"),F("leo","sus","w4"),P("mia","w3",{"larm.raise":43,"larm.twist":-26,"head.tilt":12},"grin",keep=True)],[V(["leo","mia"],0,0)],**L1)
beat("I held it up.","school_front",{"leo":[0,.5,-20]},[H("leo",.08,face="angry")],[V("leo",0,-15,height="ground")],sfx=[["whoosh",.05,.6]],**L1)
def poof(text,who,at,az):
    beat(text,"school_front",{"leo":[2.8,.5,65],who:[-2.8,.5,-60]},
     [H("leo",0,face="angry"),D(who,"shock",0),F(who,"scream",.05),D(who,"vanish",at+"+0.15")],[V(["leo",who],0,az)],**L1)
poof("Poof! My teacher.","teacher","w1",0);poof("Poof! The principal.","principal","w1",14);poof("Poof! The other me.","copy","w1",-12)
beat("The mayor covered his eyes.","school_front",{"mayor":[0,.5,0]},[F("mayor","terror"),P("mayor","w2",HOF,"terror",keep=True)],[V("mayor",0,12)],**L1)
beat("So I yelled, \"Nice hat!\"","school_front",{"leo":[0,.5,-15]},
 [F("leo","smug"),H("leo",0,arm="down"),P("leo","w2",{"larm.swing":130,"larm.raise":12,"head.nod":-8},"scream",keep=True)],[V("leo",0,-12,size="close",punch="w3")],**L1)
beat("And he looked. Poof!","school_front",{"leo":[2.8,.5,60],"mayor":[-2.8,.5,-45]},
 [H("leo",0,face="smug"),P("mayor",0,HOF,"terror",keep=True),P("mayor","w1",{"arms.swing":[5,5],"arms.twist":[0,0],"head.nod":-6},"happy",keep=True),F("mayor","scream","w2+0.3"),D("mayor","vanish","w3")],
 [V(["leo","mayor"],0,0)],**L1)
rp={"teacher":[-5,0,-8],"principal":[5,0,8],"zoe":[0,1,0]}
beat("All the real people came back.","school_front",rp,[x for k,n in enumerate(rp) for x in(F(n,"joy"),D(n,"unturkey",.12+.18*k),D(n,"hop",.45+.18*k))],[V(["teacher","zoe","principal"],0,0)],**L0)
beat("Even the real mayor.","school_front",{"mayor":[0,.5,0]},[F("mayor","joy"),D("mayor","unturkey",.12),P("mayor","w2",UP,"joy",keep=True)],[V("mayor",0,15)],**L1)
beat("He high-fived me!","school_front",{"leo":[1.5,.5,60],"mayor":[-1.5,.5,-60]},[F("leo","joy"),F("mayor","joy"),D("mayor","high_five","w1+0.1",to="leo",face="joy")],[V(["leo","mayor"],0,0)],**L1)
beat("My mom hugged me","driveway",{"mom":[-1.1,2,-60],"leo":[1.1,2,60]},[D("mom","hug","w2",to="leo",face="love")],[V(["mom","leo"],0,0)])
beat("and gave me a whole pizza.","driveway",{"mom":[-2.5,2,-42],"leo":[2.5,2,42]},
 [F("mom","happy"),F("leo","joy"),D("mom","give","w4+0.1",to="leo",item="pizza_whole",yaws=[-42,42])],[V(["mom","leo"],0,-8)])
ev={"leo":[0,1.8,0],"mia":[-5,.6,-5],"nora":[5,.6,5],"zoe":[-10,-.4,-10],"kai":[10,-.4,10]}
beat("Now everybody in this town is allowed to own mirrors.","school_front",ev,[x for k,n in enumerate(ev) for x in(H(n,.05*k,face="joy"),D(n,"look",.5+.1*k,turn=12))],
 [V(["leo","mia"],0,0),V(["leo","nora"],"w5",0)],sfx=[["sparkle","w9",.6]],**L0)
beat("Last night, I waved at mine.","bedroom",{"leo":[3.4,-5.4,50],"copy":FR},[F("leo","happy"),F("copy","neutral"),D("leo","wave","w3",face="happy")],[V(["leo","copy"],0,8)])
beat("It waved back.","bedroom",{"copy":FR},[D("copy","wave",0,face="happy")],[W("copy",0,0)])
beat("Then it winked.","bedroom",{"copy":FR},[F("copy","happy"),F("copy","wink","w2-0.05"),D("copy","look","w2",turn=8)],[W("copy",0,0,size="close",punch="w2")],sfx=[["ding","w2",.7]])
json.dump({"cast":cast,"beats":B},open(R+'no_mirrors_long/plan.json','w'),indent=1,ensure_ascii=False)
a=' '.join(b["text"] for b in B).split();s=open(R+'no_mirrors_long/script.txt').read().split()
print(len(B),len(a),len(s),a==s,[ (x,y) for x,y in zip(a,s) if x!=y][:4])

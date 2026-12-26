import json,re
R='/home/user/cocajolaoffical/town-story-engine/bounce/clips/never_yawn/'
cast={"leo":"red","mia":"mia","mom":"mom","mayor":"mayor","zoe":"zoe","teacher":"grandma","prin":"principal","driver":"fogg","nora":"nora","kai":"kai","tess":"tess","skye":"skye","remy":"remy","milo":"milo"}
src=open('/tmp/claude-0/s/248884015669/scratchpad/longplan.py').read()
exec(src[src.index('def D('):src.index('def old(')].replace('B.append','B_.append'));B_=[]
L1=dict(life=[1,1]);L0=dict(life=[0,0]);U=6.6
YP={"arms.swing":[165,150],"arms.raise":[-28,-28],"head.nod":-14}
UP={"arms.swing":[168,168],"arms.raise":[-35,-35]}
THINK={"rarm.swing":118,"rarm.twist":42,"head.tilt":12}
MOUTH={"arms.swing":[112,112],"arms.twist":[38,38],"head.nod":4}
def Y(w,at=0): return [P(w,at,YP,"yawn",keep=True)]
def SK(w,at,to=U,dur=.7,**k): return [D(w,"sink",at,to=to,dur=dur,**k)]
def WH(at,g=.7): return ["whoosh",at,g]
hall="school_hall";front="school_front"
def b(*a,**k):
    for x in L1: k.setdefault(x,L0[x] if a[1]==hall else L1[x])
    beat(*a,**k)
# hook
b("In this town, if you yawn,",hall,{"kai":[2,.4,8],"tess":[-2.6,.4,-8]},[F("kai","shock")]+Y("tess")+SK("tess",.12,dur=.7)+Y("kai","w4"),[V(["kai","tess"],0,0),V("kai","w4",12)],sfx=[WH(.1,.8)])
b("the floor swallows you forever.",hall,{"kai":[0,0,0],"tess":[4.2,-1.4,40]},Y("kai")+SK("kai","w1",dur=.8)+[F("kai","terror","w1"),F("tess","scream","w2")],[V(["kai","tess"],0,8)],sfx=[WH("w1")])
b("No screaming, no goodbye.",hall,{"skye":[1.8,0,10],"remy":[-2.6,0,-10]},Y("skye")+SK("skye","w0+0.35",dur=.6)+[F("remy","shock","w1"),D("remy","wave","w2",face="worried")],[V(["skye","remy"],0,0)],sfx=[WH(.35)])
b("Just gone.",hall,{"remy":[0,0,0]},[F("remy","terror"),D("remy","look",0,nod=18)],[V("remy",0,14,size="close")],sfx=[["thud","w1",.5]])
b("Zoe yawned in math class.",hall,{"zoe":[0,-2,0]},[F("zoe","sleep")]+Y("zoe","w1")+SK("zoe","w3+0.1",dur=.6),[V("zoe",0,20),V("zoe","w2",-14)],props=[dict(prop="school_desk",name="desk",pos=[0,.2,0])],sfx=[WH("w3+0.1")])
b("Now her desk is empty.",hall,{"nora":[3.6,-1.6,40]},[F("nora","shock"),D("nora","point","w1",xy=[0,-1],face="shock")],[V(["nora","prop:desk"],0,0)],props=[dict(prop="school_desk",name="desk",pos=[-.6,-.4,0])])
b("The bus driver yawned at a red light.",front,{"driver":[0,1.6,0]},[F("driver","sleep")]+Y("driver","w3")+SK("driver","w6",dur=.6),[V("driver",0,16),V("driver","w4",0)],bus="w1",sfx=[WH("w6")],signs=[dict(text="RED LIGHT",pos=[0,.6,7.2],size=.8,show="w5",color="#ef4444")])
b("Now the bus drives itself.",front,{"nora":[2.4,1.6,20],"kai":[-2.4,1.6,-20]},[F("nora","shock"),F("kai","shock"),D("nora","hop","w2")],[V(["nora","kai"],0,8)],bus="w2")
b("It's actually faster.",front,{"nora":[2.6,1.6,15],"kai":[-2.6,1.6,-15]},[F("nora","joy"),F("kai","joy"),P("nora","w1",UP,"joy",keep=True),D("kai","hop","w1")],[V(["nora","kai"],0,0)],bus="w0")
# rules
b("There are two things to know about yawns.",hall,{"mia":[0,0,0]},[F("mia","sus"),P("mia","w2",{"rarm.swing":172,"rarm.raise":-10},"talk",keep=True)],[V("mia",0,-14)],signs=[dict(text="2 RULES",over="mia",z=7.4,show="w2")])
b("One, they're contagious.",hall,{"kai":[2.4,0,30],"nora":[-2.4,0,-30]},[F("nora","sus")]+Y("kai",.05)+[F("nora","worried","w2")],[V(["kai","nora"],0,0)])
b("If you see one, you'll do one.",hall,{"kai":[2.4,0,30],"nora":[-2.4,0,-30]},Y("kai")+[F("nora","worried")]+Y("nora","w4"),[V(["kai","nora"],0,-6),W("nora","w4",-12)])
b("Two, if the person who made you yawn goes down too,",hall,{"kai":[2.6,0,30],"nora":[-2.6,0,-20,U]},Y("kai",.2)+SK("kai","w8",dur=.55)+[F("kai","terror","w8")],[V("kai",0,15),V("kai","w6",-15)],sfx=[WH("w8")])
b("the floor spits you back out.",hall,{"nora":[0,0,0,U]},[F("nora","joy"),D("nora","pop","w2")],[V("nora",0,10,pose_at=1.4)])
# me
b("I'm Leo, and I'm the sleepiest kid in the whole town.",hall,{"leo":[0,0,0]},[D("leo","wave",0,face="happy"),F("leo","sleep","w5"),P("leo","w5",{"head.nod":20,"torso.pitch":8},"sleep",keep=True)],[V("leo",0,-16),V("leo","w5",14,size="close")],life=[1,1])
b("I once fell asleep while I was running.",front,{"leo":[-7,1,-90]},[F("leo","sleep"),D("leo","run",0,to=[8,1],stop=False),D("leo","fall","w6+0.3",face="sleep")],[V("leo",0,48,follow=True)],life=[0,0])
b("My best friend Mia pokes me every ten seconds.",hall,{"leo":[1.5,0,20],"mia":[-1.5,0,-55]},[F("leo","sleep"),F("mia","happy"),P("mia","w4",{"rarm.swing":88},"smug",keep=True),P("leo","w4+0.15",{"torso.pitch":-8},"shock",keep=True),P("mia","w6",{"rarm.swing":45},"smug",keep=True),P("mia","w7",{"rarm.swing":88},"grin",keep=True),F("leo","pain","w7+0.1")],[V(["leo","mia"],0,0)],contacts=[["mia","leo",0,"end"]],sfx=[["punch_light","w4",.5],["punch_light","w7",.5]])
b("It hurts, but I'm alive.",hall,{"leo":[0,0,0]},[P("leo",0,{"rarm.swing":70,"rarm.twist":60},"pain",keep=True),P("leo","w3",UP,"joy",keep=True)],[V("leo",0,-12)])
# principal
b("Then our school got a new principal.",front,{"prin":[0,1,0]},[F("prin","blank"),P("prin","w5",{"arms.raise":[24,24],"arms.twist":[20,20]},"smug",keep=True)],[V("prin",0,14,height="ground")],sfx=[["thud","w5",.6]],life=[1,0])
row={"milo":[4.6,-1,160],"skye":[1.6,-1,175],"remy":[-1.6,-1,-175],"tess":[-4.6,-1,-160]}
b("He called everybody to the hallway for a speech.",hall,{"prin":[-4,-2.2,-50],"leo":[6.4,1,90],"mia":[10,.2,90],"kai":[13.4,1.4,90]},[P("prin","w1",{"larm.swing":150,"larm.raise":15},"talk",keep=True)]+[D(n,"walk",.1,to=[x,y],stop=True) for n,x,y in(("leo",1,1),("mia",4.4,.2),("kai",7.8,1.4))],[W("prin",0,-20),V("leo","w4",-40,follow=True)])
mic=dict(prop="microphone",name="microphone",pos=[1.5,1.1,0])
b("It was about carpet.",hall,{"prin":[0,-.6,0]},[H("prin",.05,item="carpet_sample",face="talk"),F("prin","love","w3")],[V("prin",0,16)],sfx=[["sparkle","w3",.5]])
b("He talked about carpet for two hours!",hall,{"prin":[0,-.6,0]},[H("prin",0,item="carpet_sample",face="talk"),D("prin","look","w1",turn=25),D("prin","look","w4",turn=-25)],[V("prin",0,24)],signs=[dict(text="2 HOURS",over="prin",z=7.4,show="w5",color="#ef4444")])
r={"milo":[4.8,0,8],"skye":[0,0,0],"remy":[-4.8,0,-8]}
b("A kid in the front yawned.",hall,{"milo":[2.2,0,8],"skye":[-2.6,0,20]},[F("milo","sleep"),F("skye","blank")]+Y("milo","w5-0.15")+[F("skye","sus","w5")],[V(["milo","skye"],0,0)])
b("Then the kid next to him yawned.",hall,{"milo":[2.2,0,8],"skye":[-2.6,0,20]},Y("milo")+SK("milo","w2")+[F("skye","worried")]+Y("skye","w6-0.1"),[V(["milo","skye"],0,0),W("skye","w4",-8)],sfx=[WH("w2")])
b("Then the whole row was gone!",hall,r,sum([Y(n,.05*k)+SK(n,.4+.16*k,dur=.5) for k,n in enumerate(r)],[]),[V(["milo","skye","remy"],0,0,height="high")],sfx=[WH(.4+.16*k,.6) for k in range(3)])
# mom
b("My mom ran in to save me.",hall,{"mom":[-6.5,1,-90],"leo":[3,-1.6,40]},[F("mom","worried"),F("leo","sleep"),D("mom","run",0,to=[-.6,1],stop=True),F("leo","joy","w5")],[V("mom",0,45,follow=True)])
b("She grabbed my hand and said,",hall,{"mom":[-1.6,1,-10],"leo":[1.6,1,10]},[F("mom","worried"),F("leo","worried"),P("mom","w1",{"rarm.raise":38},"talk",keep=True),P("leo","w1",{"larm.raise":38},"shock",keep=True)],[V(["leo","mom"],0,0)],contacts=[["mom","leo",0,"end"]])
b("\"Leo, don't look at them!\"",hall,{"mom":[0,1,0]},[F("mom","scream"),P("mom","w1",{"larm.swing":120,"larm.raise":20},"scream",keep=True)],[V("mom",0,-14,size="close",punch="w1")])
b("But she looked.",hall,{"mom":[2.4,1,30],"kai":[-2.6,-.4,-15]},Y("kai")+[F("mom","worried"),D("mom","look","w2",turn=-45),F("mom","shock","w2")],[V(["mom","kai"],0,0)])
b("She yawned, and she sank right through the floor.",hall,{"mom":[-1.8,1,-10],"leo":[2.8,1,45]},[F("leo","terror")]+Y("mom",.05)+SK("mom","w4",dur=.9)+[F("mom","terror","w4"),P("leo","w4",{"arms.swing":[85,85]},"scream",keep=True)],[W("mom",0,-10),V(["leo","mom"],"w3",0)],sfx=[WH("w4")])
b("All that was left was her slice of pizza.",hall,{"leo":[1.5,-.6,25]},[F("leo","cry"),D("leo","look","w2",turn=-20,nod=20),F("leo","sob","w7")],[V(["leo","prop:pizza"],0,0),V("leo","w5",-10,size="close")],props=[dict(prop="pizza_slice",name="pizza",pos=[-.7,1.4,.05],scale=1.7,yaw=20)])
b("I had to get her back.",hall,{"leo":[0,0,0]},[F("leo","cry"),P("leo","w2",{"arms.raise":[30,30],"arms.swing":[20,20]},"angry",keep=True)],[V("leo",0,12,height="ground")])
b("So I ran to my teacher for help.",hall,{"leo":[7.2,.6,90],"teacher":[-2.4,0,-60]},[F("leo","scream"),F("teacher","happy"),D("leo","run",0,to=[2.6,.6],stop=True),D("leo","turn","w6",yaw=50)],[V("leo",0,52,follow=True),V(["leo","teacher"],"w6",0)])
b("She said, \"Don't worry, I drank nine coffees.\"",hall,{"teacher":[0,0,0]},[H("teacher",0,item="mug",face="talk"),F("teacher","grin","w6")],[V("teacher",0,18)],signs=[dict(text="9 COFFEES",over="teacher",z=7.4,show="w6",color="#facc15")])
b("Then she yawned.",hall,{"teacher":[-2.4,0,-15],"leo":[2.4,0,40]},[F("teacher","worried"),F("leo","worried")]+Y("teacher","w2")+[F("leo","terror","w2+0.2")],[V(["leo","teacher"],0,0)])
b("Gone!",hall,{"teacher":[-2.4,0,-15],"leo":[2.4,0,40]},Y("teacher")+[F("leo","scream")]+SK("teacher",0,dur=.4),[V(["leo","teacher"],0,0)],sfx=[WH(0,.8)])
b("I ran outside to get the mayor.",front,{"leo":[6.5,1,90]},[F("leo","scream"),D("leo","run",0,to=[-2.4,1],stop=False)],[V("leo",0,50,follow=True)])
b("He was already yawning. Gone!",front,{"mayor":[-2.4,1,-15],"leo":[2.4,1,40]},Y("mayor")+[F("leo","shock")]+SK("mayor","w4",dur=.4)+[P("leo","w4",UP,"scream",keep=True)],[W("mayor",0,-10),V(["leo","mayor"],"w3-0.1",0)],sfx=[WH("w4",.8)])
b("Soon there were only three people left.",hall,{"leo":[0,1,0]},[F("leo","worried"),D("leo","look",.2,turn=50),D("leo","look","w4",turn=-50)],[V("leo",0,0,height="high")],signs=[dict(text="3 LEFT",over="leo",z=7.4,show="w4",color="#ef4444")])
b("Me, Mia, and the principal.",hall,{"leo":[4.4,.6,8],"mia":[0,.6,0],"prin":[-4.4,.6,-8]},[F("leo","worried"),F("mia","worried"),F("prin","smug"),D("leo","wave",0,face="worried"),D("prin","look","w4",turn=30)],[V(["leo","mia"],0,0),W("prin","w3",-10)])
b("And he was still talking about carpet!",hall,{"prin":[-2.6,0,-25],"leo":[2.6,0,35]},[H("prin",0,item="carpet_sample",face="talk"),F("leo","pain"),P("leo","w3",{"arms.swing":[150,150],"arms.raise":[-12,-12]},"pain",keep=True)],[V(["leo","prin"],0,0)])
# mia
b("Then Mia's eyes got heavy.",hall,{"mia":[0,1,0]},[F("mia","worried"),F("mia","sleep","w3"),P("mia","w3",{"head.nod":18},"sleep",keep=True)],[V("mia",0,12,size="close")])
b("She poked me one last time, and she yawned.",hall,{"leo":[1.5,1,20],"mia":[-1.5,1,-50]},[F("leo","sad"),F("mia","sad"),P("mia","w1",{"rarm.swing":88},"sad",keep=True),F("leo","teary","w3")]+Y("mia","w8-0.1"),[V(["leo","mia"],0,0)],contacts=[["mia","leo",0,"end"]],sfx=[["punch_light","w1",.4]])
b("I grabbed her hand, but the floor pulled harder.",hall,{"leo":[1.6,1,10],"mia":[-1.6,1,-10]},[P("leo",0,{"larm.raise":38},"scream",keep=True),P("mia",0,{"rarm.raise":38},"terror",keep=True)]+SK("mia","w3",to=1.6,dur=.3)+SK("mia","w7",dur=.55)+[P("leo","w7",{"larm.raise":10,"larm.swing":60,"head.nod":14},"cry",keep=True)],[V(["leo","mia"],0,0)],contacts=[["leo","mia",0,"end"]],sfx=[WH("w7")])
b("That's when I realized the principal had never yawned.",hall,{"leo":[4,1,0],"prin":[-3.5,-1,0]},[F("leo","blank"),D("leo","shock","w3"),F("prin","smug")],[V("leo",0,12,size="close",punch="w3"),W("prin","w4+0.1",-10)] ,sfx=[["rise",0,.5]])
b("Not even once.",hall,{"prin":[0,0,0]},[F("prin","smug"),F("prin","evil","w2")],[V("prin",0,0,size="close")])
b("He wasn't boring by accident.",hall,{"prin":[0,0,0]},[H("prin",0,item="carpet_sample",face="smug"),F("prin","evil","w2")],[V("prin",0,20,height="ground")])
b("He wanted the whole town for himself!",hall,{"prin":[0,0,0]},[F("prin","evil"),P("prin","w3",UP,"evil",keep=True)],[V("prin",0,15,height="ground",punch="w3")],sfx=[["thud","w3",.6]])
b("He walked up to me and smiled.",hall,{"prin":[-7,.6,-90],"leo":[2.6,.6,40]},[F("prin","evil"),F("leo","terror"),D("prin","walk",0,to=[-2.4,.6],stop=True),D("prin","turn","w5",yaw=-35),F("prin","grin","w6")],[V("prin",0,45,follow=True),V(["leo","prin"],"w5",0)])
b("\"Chapter two,\" he said.",hall,{"prin":[0,.6,0]},[F("prin","talk"),P("prin",.1,{"rarm.swing":172,"rarm.raise":-10},"talk",keep=True),F("prin","smug","w2")],[V("prin",0,14,size="close")])
b("\"Beige carpet.\"",hall,{"prin":[0,.6,0]},[H("prin",0,item="carpet_sample",face="evil")],[V("prin",0,18,punch="w1")],sfx=[["thud","w1",.6]])
b("My knees started shaking.",hall,{"leo":[0,1,0]},[F("leo","worried")]+[P("leo",.1+.16*k,{"torso.roll":4 if k%2 else -4,"arms.raise":[14,14]},"worried",keep=True) for k in range(7)],[V("leo",0,0)])
b("My eyes were closing.",hall,{"leo":[0,1,0]},[F("leo","worried"),P("leo","w2",{"head.nod":14},"sleep",keep=True)],[V("leo",0,12,size="close")])
b("But then I remembered.",hall,{"leo":[0,1,0]},[F("leo","sleep"),D("leo","shock","w3-0.1")],[V("leo",0,-12,size="close",punch="w3")],sfx=[["ding","w3",.7]])
b("Yawns are contagious!",hall,{"leo":[0,1,0]},[F("leo","shock"),P("leo","w2",{"rarm.swing":172,"rarm.raise":-10},"grin",keep=True)],[V("leo",0,10)],signs=[dict(text="RULE 1",over="leo",z=7.4,show="w2")])
b("So I stopped fighting it.",hall,{"leo":[0,1,0]},[F("leo","smug"),P("leo","w2",{"arms.raise":[30,30],"arms.twist":[20,20]},"smug",keep=True)],[V("leo",0,-14,height="ground")])
b("I looked right at him,",hall,{"leo":[2.5,1,48],"prin":[-2.5,1,-48]},[F("leo","smug"),F("prin","sus","w2")],[V(["leo","prin"],0,0)])
b("and I did the biggest yawn in history.",hall,{"leo":[0,1,0]},Y("leo","w2")+[D("leo","alive","w5")],[V("leo",0,12),V("leo","w4",0,size="close",punch="w5")],sfx=[["rise","w2",.7]])
b("I started sinking.",hall,{"leo":[2.5,1,40],"prin":[-2.5,1,-40]},Y("leo")+[F("prin","shock")]+SK("leo","w1",to=.8,dur=.5),[V(["leo","prin"],0,0)],sfx=[WH("w1",.6)])
b("My knees! My belly! My neck!",hall,{"leo":[2.5,1,40,.8],"prin":[-2.5,1,-40]},Y("leo")+[F("prin","worried")]+SK("leo","w1",to=1.4,dur=.2)+SK("leo","w3",to=2.6,dur=.2)+SK("leo","w5",to=3.6,dur=.2),[W("leo",0,8),V(["leo","prin"],"w4",0)],sfx=[["thud","w1",.5],["thud","w3",.5],["thud","w5",.5]])
b("He covered his mouth.",hall,{"prin":[0,1,0]},[F("prin","terror"),P("prin","w1",MOUTH,"terror",keep=True)],[V("prin",0,12)])
b("He shook his head.",hall,{"prin":[0,1,0]},[P("prin",0,MOUTH,"worried",keep=True)]+[P("prin",.08+.15*k,dict(MOUTH,**{"head.turn":26 if k%2 else -26}),"terror",keep=True) for k in range(5)],[V("prin",0,-10,size="close")])
b("And then he yawned.",hall,{"prin":[0,1,0]},[P("prin",0,MOUTH,"worried",keep=True)]+Y("prin","w3-0.15"),[V("prin",0,10,punch="w3")],sfx=[["rise",0,.6]])
b("Down he went!",hall,{"prin":[0,1,0]},Y("prin")+[F("prin","scream",.1)]+SK("prin",.05,dur=.5),[V("prin",0,-12,height="high",pose_at=.05)],sfx=[WH(.05,.9),["thud","w2",.7]])
b("And pop! The floor spat me out.",hall,{"leo":[0,1,0,U]},[F("leo","joy"),D("leo","pop","w1"),P("leo","w4",UP,"joy",keep=True)],[V("leo",0,10,pose_at=1.5)])
b("Pop! Mia. Pop! My teacher.",hall,{"mia":[2.4,1,8,U],"teacher":[-2.4,1,-8,U]},[F("mia","joy"),F("teacher","joy"),D("mia","pop",0),D("teacher","pop","w2")],[V(["mia","teacher"],0,0,pose_at=1.4)])
b("Pop! My mom, and she still wanted her pizza.",hall,{"mom":[0,1,0,U]},[F("mom","joy"),D("mom","pop",0),D("mom","eat","w5",item="pizza_slice")],[V("mom",0,12,pose_at=.7),V("mom","w4",-10,size="close")])
b("Now the principal lives under our school.",hall,{"prin":[0,1,0,3.5],"leo":[4,.2,55],"mia":[-4,.2,-55]},[F("prin","cry"),D("prin","look","w3",turn=30),F("leo","smug"),F("mia","grin")],[V(["leo","prin"],0,0,height="high"),W("prin","w4",0)])
b("And if you put your ear on the floor,",hall,{"leo":[0,1,-35]},[F("leo","sus"),P("leo","w3",{"torso.pitch":38,"head.tilt":28,"rarm.swing":125,"rarm.twist":40},"sus",keep=True)],[W("leo",0,0)])
b("you can still hear him talking about carpet.",hall,{"mia":[2.2,1,20],"leo":[-2.2,1,-20]},[F("mia","sus"),F("leo","pain"),D("mia","look",0,nod=22),D("leo","look",0,nod=22),D("mia","look","w5",turn=-25),F("mia","joy","w5"),F("leo","joy","w6")],[V(["mia","leo"],0,0)],props=[dict(prop="carpet_sample",name="carpet",pos=[0,-.6,0])],signs=[dict(text="BEIGE...",pos=[0,-1,7.6],show="w5",color="#e8d3ad",size=.8)])
b("Did you just yawn?",hall,{"leo":[0,1,0]},[F("leo","sus"),D("leo","point","w1",xy=[0,9],face="sus"),F("leo","shock","w3")],[V("leo",0,0,size="close",punch="w3")])

def ins(after,fn):
    global B_
    i=[k for k,x in enumerate(B_) if x["text"].endswith(after)];assert len(i)==1,(after,i)
    keep=B_[i[0]+1:];del B_[i[0]+1:];fn();B_.extend(keep)
def A():
    b("I ran for the door, but the principal was already standing there.",hall,{"leo":[7,.8,90],"prin":[-3.2,.4,-35]},[F("leo","scream"),F("prin","smug"),D("leo","run",0,to=[2.4,.8],stop=True),D("leo","turn","w5",yaw=45),D("leo","shock","w7")],[V("leo",0,50,follow=True),V(["leo","prin"],"w6",0)])
    b('"Nobody leaves," he said.',hall,{"prin":[0,.6,0]},[P("prin",0,{"rarm.swing":95},"evil",keep=True)],[V("prin",0,12,height="ground")],sfx=[["thud",0,.6]])
    b('"We haven\'t even talked about rugs."',hall,{"prin":[0,.6,0]},[H("prin",0,item="carpet_sample",face="grin"),F("prin","love","w5")],[V("prin",0,18)])
def Bb():
    b("I ran to the cafeteria.","cafeteria",{"leo":[6,.6,90]},[F("leo","scream"),D("leo","run",0,to=[-2,.6],stop=False)],[V("leo",0,50,follow=True)],life=[0,0])
    b("The lunch lady was jumping up and down,","cafeteria",{"lunch":[0,0,0]},[F("lunch","grin"),D("lunch","hop",.05),D("lunch","hop","w3"),D("lunch","hop","w6")],[V("lunch",0,12)],life=[0,0],sfx=[["boing","w3",.4]])
    b("so the floor couldn't catch her. Smart!","cafeteria",{"lunch":[-2.3,0,-15],"leo":[2.3,.4,35]},[F("lunch","grin"),F("leo","sus"),D("lunch","hop",.1),D("lunch","hop","w3"),P("leo","w6",UP,"joy",keep=True)],[V(["leo","lunch"],0,0)],life=[0,0])
    b("Then she yawned in the air. Gone!","cafeteria",{"lunch":[-2.3,0,-15],"leo":[2.3,.4,35]},[F("lunch","worried"),D("lunch","hop","w1"),F("lunch","yawn","w2"),F("leo","shock","w2")]+Y("lunch","w4")+SK("lunch","w6",dur=.4)+[P("leo","w6",UP,"scream",keep=True)],[V(["leo","lunch"],0,0)],life=[0,0],sfx=[WH("w6",.8)])
def C():
    b("Mia had a plan.",hall,{"mia":[0,.6,0]},[F("mia","sus"),P("mia","w2",{"rarm.swing":172,"rarm.raise":-10},"grin",keep=True)],[V("mia",0,14)],sfx=[["ding","w3",.5]])
    b('"Think of something exciting," she said.',hall,{"mia":[-2.3,.6,-35],"leo":[2.3,.6,30]},[F("mia","talk"),F("leo","sleep"),D("leo","nod","w3")],[V(["leo","mia"],0,0)])
    b("So I thought about my birthday.",hall,{"leo":[0,.6,0]},[P("leo",0,THINK,"happy",keep=True),P("leo","w5",UP,"joy",keep=True)],[V("leo",0,-12)],signs=[dict(text="BIRTHDAY!",over="leo",z=7.4,show="w5-0.1")])
    b("I thought about skateboards.",front,{"leo":[1,.4,0]},[P("leo",0,{"rarm.swing":40,"larm.raise":25},"joy",keep=True),D("leo","hop","w3")],[W("leo",0,-6)],props=[dict(prop="skateboard",name="skateboard",pos=[.7,3,.05],yaw=75,scale=1.2)],life=[0,0])
    b("I thought about pizza.",front,{"leo":[1,.4,0]},[F("leo","love"),P("leo",0,{"arms.swing":[50,50]},"love",keep=True)],[W("leo",0,-6,height="high")],props=[dict(prop="pizza_whole",name="pizza",pos=[1,3.2,.05],scale=1.5)],life=[0,0])
    b("Then I thought about my bed.","bedroom",{"leo":[-4.2,-1.5,60]},[D("leo","sleep",0,on="bed")],[W("leo",0,-35,height="high")])
    b("Big mistake! I almost yawned.",hall,{"leo":[1.5,.6,20],"mia":[-1.5,.6,-50]},Y("leo",.1)+[F("mia","scream"),P("mia","w2",{"rarm.swing":88},"scream",keep=True),P("leo","w3",{"torso.pitch":-8,"arms.swing":[0,0],"arms.raise":[8,8],"head.nod":0},"shock",keep=True)],[V(["leo","mia"],0,0)],contacts=[["mia","leo",0,"end"]],sfx=[["punch_light","w3",.6]])
def E_():
    b("Every night, he stood in the dark and practiced being boring.","school_hall_night",{"prin":[0,.4,0]},[H("prin",0,item="carpet_sample",face="talk"),D("prin","look","w2",turn=22),F("prin","evil","w7")],[V("prin",0,18),V("prin","w7",24,size="close")],life=[0,0])
ins("whole row was gone!",A);ins("already yawning. Gone!",Bb);ins("still talking about carpet!",C);ins("whole town for himself!",E_)
cast["lunch"]="lunchlady"
json.dump({"cast":cast,"belly":False,"beats":B_},open(R+'plan.json','w'),indent=1,ensure_ascii=False)
a=' '.join(x["text"] for x in B_).split();s=open(R+'script.txt').read().split()
print(len(B_),len(a),len(s),a==s,[(x,y) for x,y in zip(a,s) if x!=y][:3])

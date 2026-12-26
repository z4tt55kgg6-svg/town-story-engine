import json
R='/home/user/cocajolaoffical/town-story-engine/bounce/clips/crush_sign/'
cast=dict(leo="red",mia="mia",jax="jax",mom="mom",doc="doctor",grandma="grandma",lunch="lunchlady",prin="principal",kai="kai",nora="nora",tess="tess",zoe="zoe",dex="dex",skye="skye",remy="remy",teacher="teacher",mayor="mayor")
src=open('/tmp/claude-0/s/248884015669/scratchpad/longplan.py').read()
exec(src[src.index('def D('):src.index('def old(')].replace('B.append','B_.append'));B_=[]
hall="school_hall";front="school_front";bed="bedroom";din="dining_room";drive="driveway";caf="cafeteria"
UP={"arms.swing":[168,168],"arms.raise":[-35,-35]}
ONE={"rarm.swing":172,"rarm.raise":-10}
PHP={"rarm.swing":72,"rarm.twist":18,"rarm.raise":-4,"head.nod":12}
PINK="#f472b6";RED="#ef4444";YEL="#facc15"
def PH(w,at=0,face=None): return [H(w,at,item="phone"),P(w,at,PHP,face,keep=True)]
def T(text,who=None,at=0,color=PINK,z=7.4,**k):
    d=dict(text=text,z=z,show=at,color=color)
    if who:d["over"]=who
    if at==0 and "quiet" not in k:d["quiet"]=True
    if "until" in k:d["hide"]=k.pop("until")
    d.update(k);return d
def Q(who="leo",**k): return T("???",who,follow=True,**k)
def b(text,set,place,do,shots,**k):
    k.setdefault("life",[1,1] if set==front else [0,0]);beat(text,set,place,do,shots,**k)
# hook
b("In this town, the name of your crush",hall,{"zoe":[6,.6,90]},[F("zoe","terror"),D("zoe","run",0,to=[0,.6],stop=True),D("zoe","turn","w5",yaw=0),F("zoe","blushing","w6")],[V("zoe",0,-48,follow=True)],signs=[T("KAI","zoe",size=1.1,follow=True,yaw=38)],sfx=[["whoosh",0,.5]])
b("floats above your head.",hall,{"zoe":[2.3,.6,25],"kai":[-2.3,.6,-25]},[F("zoe","blushing"),F("kai","shock"),D("kai","look","w1",turn=-20),P("zoe","w1",{"arms.swing":[150,150],"arms.raise":[-12,-12]},"terror",keep=True)],[V(["zoe","kai"],0,0)],signs=[T("KAI","zoe")])
b("Everybody can see it.",hall,{"zoe":[0,1.2,0],"tess":[4.2,-1,25],"remy":[-4.2,-1,-25]},[F("zoe","blushing"),F("tess","joy"),F("remy","joy"),D("tess","point","w1",xy=[0,1],face="joy"),D("remy","point","w2",xy=[0,1],face="joy")],[V(["tess","zoe","remy"],0,0)],signs=[T("KAI","zoe",z=7.9)],life=[0,2])
b("You can't turn it off.",hall,{"zoe":[0,.6,0]},[F("zoe","angry"),D("zoe","hop",.05),P("zoe",.1,UP,"scream",keep=True),D("zoe","hop","w3")],[V("zoe",0,-12)],signs=[T("KAI","zoe",z=7.9,move=[[0,0,0,0],["w1",0,0,.7],["w2",0,0,0],["w3",0,0,.7],["w4",0,0,0]])],sfx=[["boing","w1",.4]])
# examples
b("Tess wears three hats.",hall,{"tess":[0,.6,0]},[F("tess","smug"),F("tess","grin","w2")],[V("tess",0,10)],signs=[T("REMY","tess",z=7.4,size=.8,move=[[0,0,0,0],["w2",0,0,0],["w3",0,0,.6],["w3+0.3",0,0,1.2]])],
  props=[dict(prop="party_hat",name="hats",scale=.6,pos=[0,.6,5.0],path=[[0,0,.6,0,5.0,0]]),dict(prop="party_hat",name="hats",scale=.6,pos=[0,.6,5.6],show="w2",path=[["w2",0,.6,0,8,0],["w2+0.2",0,.6,0,5.6,0]]),dict(prop="party_hat",name="hats",scale=.6,pos=[0,.6,6.2],show="w3",path=[["w3",0,.6,0,9,0],["w3+0.2",0,.6,0,6.2,0]])],sfx=[["boing","w2",.4],["boing","w3",.4]])
b("The sign just goes higher.",hall,{"tess":[0,.6,0]},[F("tess","smug"),D("tess","look","w3",nod=-20),F("tess","pain","w4")],[V("tess",0,-8,size="wide")],signs=[T("REMY","tess",z=8.6,size=.9,move=[[0,0,0,0],["w3",0,0,0],["w4+0.3",0,0,2.4]])],
  props=[dict(prop="party_hat",name="hats",scale=.6,pos=[0,.6,z]) for z in (5.0,5.6,6.2)],sfx=[["rise","w3",.4]])
b("Dex told the whole school he doesn't have a crush.",hall,{"dex":[0,.6,0]},[F("dex","smug"),D("dex","point","w1",xy=[0,9],face="talk"),P("dex","w6",{"arms.raise":[32,32],"arms.twist":[25,25],"head.turn":14},"smug",keep=True)],[V("dex",0,14,size="close")],life=[0,0])
b("His sign said, \"The lunch lady.\"",caf,{"dex":[2.5,.6,12],"lunch":[-2.7,.2,-12]},[F("dex","smug"),F("lunch","happy"),D("lunch","wave","w4",face="love"),D("dex","shock","w4")],[V(["dex","lunch"],0,0)],signs=[T("LUNCH LADY","dex","w3",size=.6,z=7.6)])
b("Even my grandma has one.",din,{"grandma":[0,3.4,0]},[F("grandma","happy"),F("grandma","wink","w3")],[V("grandma",0,-12)],signs=[T("MAYOR","grandma","w3",size=.8)])
b("It's not my grandpa. We don't talk about it.",din,{"grandma":[2.3,3.4,20],"leo":[-2.3,3.4,-10]},[F("grandma","blushing"),F("leo","shock"),D("leo","look","w1",turn=-30),F("leo","sus","w4"),D("leo","look","w5",turn=25),F("grandma","smug","w5")],[V(["grandma","leo"],0,0),V("leo","w4",10,size="close")],signs=[T("MAYOR","grandma",size=.75,until="w4")])
# rules
b("There are two rules. One, the sign is never wrong.",hall,{"mia":[0,.6,0]},[F("mia","talk"),P("mia","w4",ONE,"talk",keep=True)],[V("mia",0,-12)],signs=[T("2 RULES","mia","w2",color=YEL,size=.8,until="w4"),T("NEVER WRONG","mia","w7",color=YEL,size=.55)])
b("Two, the only person who can't see it is you.",hall,{"skye":[0,.6,0]},[F("skye","sus"),D("skye","look","w1",nod=-24),D("skye","look","w4",turn=35),F("skye","worried","w6"),D("skye","point","w8",xy=[0,9],face="sus")],[V("skye",0,12)],signs=[T("???","skye")])
b("So if everyone's staring at you, that's bad.",hall,{"skye":[0,1.4,0],"nora":[3.9,-.8,-35],"milo":[-3.9,-.8,35]},[F("skye","terror"),F("nora","shock"),F("milo","grin")],[V(["nora","skye","milo"],0,0),V("skye","w6",0,size="close")],signs=[T("???","skye",z=7.9,until="w6")],life=[0,2])
# monday
b("I'm Leo, and on Monday,",hall,{"leo":[0,.6,0]},[D("leo","wave",0,face="happy")],[V("leo",0,-14)],signs=[Q()])
b("everyone was staring at me.",hall,{"leo":[0,1.4,0],"tess":[3.9,-.8,-35],"dex":[-3.9,-.8,35]},[F("leo","happy"),F("tess","shock"),F("dex","shock"),F("leo","worried","w3"),D("leo","look","w3",turn=30)],[V(["tess","leo","dex"],0,0)],signs=[Q(z=7.9)],life=[0,2])
b("I walked down the hallway. People gasped.",hall,{"leo":[6.5,.6,90],"zoe":[2.2,-2.2,-15],"kai":[7.4,-2.2,-15]},[F("leo","worried"),D("leo","walk",0,to=[-1.5,.6]),F("zoe","shock"),F("kai","shock"),D("zoe","shock","w5")],[V("leo",0,-48,follow=True)],signs=[Q(yaw=38)])
b("Somebody dropped their phone.",hall,{"remy":[0,.6,0]},[H("remy",0,item="phone",until="w1"),P("remy",0,PHP,"shock",keep=True),P("remy","w1",{"rarm.swing":40,"larm.swing":25},"terror",keep=True)],[V("remy",0,10)],props=[dict(prop="phone_loose",name="phone",pos=[-1,2,.1],show="w1",path=[["w1",-1,2.6,0,2.6,0],["w1+0.3",-1,2.9,20,.2,-60],["w1+0.42",-1,3,30,.7,-80],["w1+0.55",-1,3.1,35,.1,-90]])],sfx=[["thud","w1+0.3",.6]])
b("A teacher said, \"Oh, honey. No.\"",hall,{"teacher":[-2.3,.6,-30],"leo":[2.3,.6,30]},[F("teacher","sad"),F("leo","worried"),D("teacher","look","w5",turn=25),F("teacher","pain","w5"),F("leo","shock","w5")],[V(["leo","teacher"],0,0)],signs=[Q()])
b("I ran to my best friend Mia.",hall,{"leo":[7,.6,90],"mia":[-3.4,.6,-50]},[F("leo","worried"),F("mia","happy"),D("leo","run",0,to=[1.6,.6],stop=True),D("leo","turn","w4",yaw=35),F("mia","shock","w5")],[V("leo",0,-48,follow=True),V(["leo","mia"],"w5",0)],signs=[Q(yaw=38)])
b("I said, \"What does it say?\"",hall,{"leo":[0,.6,0]},[F("leo","worried"),P("leo","w2",{"arms.swing":[165,165],"arms.raise":[-5,-5]},"scream",keep=True)],[W("leo",0,-14)],signs=[Q()])
b("She looked up. She turned red.",hall,{"mia":[0,.6,0]},[F("mia","sus"),D("mia","look",.05,nod=-26),F("mia","shock","w2"),D("mia","look","w3",nod=6),F("mia","blushing","w4")],[V("mia",0,12,size="close")],sfx=[["sparkle","w5",.5]])
b("She said, \"It says nothing. It's blank. Bye.\"",hall,{"mia":[-1.6,.6,-35],"leo":[2.6,.6,35]},[F("mia","blushing"),F("leo","sus"),F("mia","grin","w4"),D("mia","run","w7-0.1",to=[-11,.6],stop=False),F("leo","shock","w7")],[V(["leo","mia"],0,0),V("leo","w7",-10)],signs=[Q()],sfx=[["whoosh","w7",.5]])
# asking
b("So I asked Jax. He laughed so hard he fell over.",front,{"leo":[2.6,1,35],"jax":[-1.6,1,-20]},[F("leo","worried"),F("jax","sus"),D("jax","look","w3",nod=-18),P("jax","w5",{"arms.swing":[35,35],"torso.pitch":14},"joy",keep=True),D("jax","fall_back","w9",face="joy")],[V(["leo","jax"],0,0)],signs=[Q()])
b("I asked my mom. She started planning a wedding!",drive,{"mom":[-2.4,2,-15],"leo":[2.4,2,20]},[F("leo","worried"),F("mom","sus"),F("mom","love","w4"),P("mom","w5",UP,"joy",keep=True),F("leo","terror","w7")],[V(["leo","mom"],0,0),V(["leo","mom"],"w4",0,size="wide")],signs=[Q(until="w4")],props=[dict(prop="wedding_arch",name="wedding",pos=[0,-1.2,0],show="w4+0.2")],sfx=[["sparkle","w7",.6]])
b("I asked my doctor. He said, \"It's not serious,",'doctor_office',{"doc":[-2.3,1,-25],"leo":[2.3,1,25]},[F("doc","sus"),F("leo","worried"),D("doc","look","w3",nod=-14),F("doc","talk","w5")],[V(["leo","doc"],0,0)],signs=[Q()])
b("but it's very obvious.\"",'doctor_office',{"doc":[0,1,0]},[F("doc","talk"),F("doc","grin","w3")],[V("doc",0,10,size="close",punch="w3")])
b("Nobody would tell me. So I had to solve it myself.",hall,{"leo":[0,.6,0]},[F("leo","sad"),F("leo","sus","w5"),P("leo","w8",{"rarm.swing":95,"rarm.twist":70,"larm.swing":20},"smug",keep=True)],[V("leo",0,-14),V("leo","w4",12,size="close")],signs=[Q(until="w4")])
b("Mirrors don't show the sign.",bed,{"leo":[0,1,0]},[H("leo",0,item="hand_mirror",face="sus"),F("leo","angry","w4")],[V("leo",0,22)],signs=[Q()])
b("Photos don't show it either.",hall,{"leo":[0,.6,0]},[H("leo",0,item="phone"),P("leo",.05,{"rarm.swing":150,"rarm.raise":14,"head.tilt":8},"grin",keep=True),F("leo","angry","w3")],[V("leo",0,-12)],signs=[Q()],not_shown=dict(photos="a selfie on his phone"))
b("So I made a list of everyone I know,",hall,{"leo":[0,.6,0]},[H("leo",0,item="map_paper",face="sus"),F("leo","smug","w5")],[V("leo",0,-34)],signs=[Q()])
b("and I walked past them, one by one.",hall,{"leo":[6.5,.8,90],"skye":[6,-2.2,-15],"dex":[2.2,-2.2,-15]},[F("leo","sus"),D("leo","walk",0,to=[-1.8,.8],stop=False),F("skye","sus"),F("dex","sus")],[V("leo",0,-48,follow=True)],signs=[Q(yaw=38)])
b("If people screamed, I was close.",hall,{"zoe":[4.3,-.9,-15],"remy":[-4.3,-.9,15],"leo":[0,1.3,0]},[F("leo","sus"),F("zoe","blank"),F("remy","blank"),P("zoe","w2",UP,"scream",keep=True),P("remy","w2+0.1",UP,"scream",keep=True),D("leo","hop","w2"),F("leo","shock","w2")],[V(["zoe","leo","remy"],0,0)],signs=[Q(z=7.9)],life=[0,0])
b("Kai? Nothing.",hall,{"kai":[2,.4,-15],"leo":[-2,.6,25]},[F("leo","sus"),F("kai","blank"),D("leo","look",.05,turn=20),F("leo","blank","w1")],[V(["kai","leo"],0,0)],signs=[Q()])
b("Nora? Nothing.",hall,{"nora":[-2,.4,15],"leo":[2,.6,-25]},[F("leo","sus"),F("nora","blank"),D("leo","look",.05,turn=-20),F("leo","blank","w1")],[V(["leo","nora"],0,0)],signs=[Q()])
b("The principal? Somebody screamed,",hall,{"prin":[-2.1,.4,10],"leo":[2.1,.6,-25]},[F("leo","sus"),F("prin","angry"),D("leo","hop","w2"),F("leo","terror","w2")],[V(["leo","prin"],0,0,punch="w2")],signs=[Q()])
b("but he was just behind me.",hall,{"leo":[1.3,1.8,-10],"prin":[-1.6,-1.2,15]},[F("leo","terror"),F("prin","evil"),D("leo","look","w4",turn=-35),F("leo","grin","w4")],[V(["leo","prin"],0,0)],signs=[Q()])
# mia
b("Then I walked past Mia.",hall,{"leo":[6,.6,90],"mia":[2.6,-1.9,-15]},[F("leo","sus"),D("leo","walk",0,to=[0,.6]),F("mia","worried")],[V("leo",0,-48,follow=True)],signs=[Q(yaw=38)])
b("The whole hallway went, \"Ooooooh!\"",hall,{"tess":[4.3,-.4,-10],"dex":[0,.8,0],"zoe":[-4.3,-.4,10]},[F("tess","joy"),F("dex","joy"),F("zoe","joy"),P("tess","w3",UP,"joy",keep=True),P("dex","w4",UP,"scream",keep=True),P("zoe","w3+0.1",UP,"joy",keep=True)],[V(["tess","dex","zoe"],0,0)],life=[0,2])
b("Oh no. It was Mia.",hall,{"leo":[2,.6,25],"mia":[-2,.6,-25]},[F("leo","terror"),F("mia","terror"),D("leo","look","w2",turn=20)],[V("leo",0,-10,size="close"),V(["leo","mia"],"w2",0)],signs=[T("MIA!","leo","w4",size=1)])
b("It was always Mia!",hall,{"leo":[0,.6,0]},[F("leo","shock"),P("leo","w2",{"arms.swing":[150,150],"arms.raise":[-12,-12]},"love",keep=True)],[V("leo",0,12)],signs=[T("MIA!","leo",size=1.1)],sfx=[["sparkle","w3",.6]])
b("And that's when I finally looked above her head.",hall,{"leo":[2,.6,-35],"mia":[-2,.6,10]},[F("leo","love"),F("mia","blushing"),D("leo","look","w5",nod=-24),F("leo","sus","w7")],[W("leo",0,-14),V("leo","w5",12,size="close")])
b("I'd never looked before. I thought it would be weird.",hall,{"leo":[0,.6,0]},[F("leo","worried"),D("leo","look","w1",nod=16),P("leo","w5",{"rarm.swing":168,"rarm.raise":-22,"head.tilt":8},"grin",keep=True)],[V("leo",0,-12),V("leo","w4",14)])
b("Her sign had one word on it.",hall,{"mia":[0,.6,0]},[F("mia","worried"),D("mia","look","w3",turn=18)],[V("mia",0,0,size="close"),V("mia","w3",0,height="ground")],signs=[T("...","mia","w3",z=7.6)])
b("\"Jax.\"",hall,{"mia":[0,.6,0]},[F("mia","blank")],[V("mia",0,0,punch=.1)],signs=[T("JAX","mia",z=7.6,color=RED,size=1.1,pole=[1.15,9],quiet=False,move=[[0,0,-1.5,0]])],sfx=[["thud",0,.8]])
b("I went home. I lay down on my bed.",bed,{"leo":[-4.2,-1.5,60]},[D("leo","sleep",0,on="bed")],[V({"x":-7.3,"y":-2.5},0,-20,height="high",world_az=True)])
b("I told my mom to cancel the wedding.",drive,{"mom":[-2.4,2,-20],"leo":[2.4,2,20]},[F("leo","cry"),F("mom","joy"),F("mom","sob","w5"),D("mom","shock","w5")],[V(["leo","mom"],0,0,size="wide")],props=[dict(prop="wedding_arch",name="wedding",pos=[0,-1.2,0],hide="w7+0.2")],sfx=[["whoosh","w7+0.2",.5]])
# morning
b("But the next morning, Mia was waiting outside my house.",drive,{"mia":[0,2,0]},[F("mia","worried"),D("mia","look","w4",turn=30),D("mia","wave","w7",face="happy")],[V("mia",0,-14),V("mia","w5",10)],signs=[T("JAX","mia",z=7.6,color=RED,pole=[1.15,9],move=[[0,0,-1.5,0]])])
b("She said, \"You never asked me about my sign.\"",drive,{"mia":[-2.2,2,-35],"leo":[2.2,2,35]},[F("mia","sus"),F("leo","sad"),F("mia","talk","w2"),D("mia","point","w8-0.2",xy=[-2.2,9],face="talk")],[V(["leo","mia"],0,0)],signs=[T("JAX","mia",z=7.6,color=RED,pole=[-1.15,9],move=[[0,0,-1.5,0]]),T("MIA","leo")])
b("I said, \"I can read. It says Jax.\"",drive,{"leo":[0,2,0]},[F("leo","sad"),F("leo","angry","w2"),P("leo","w5",{"rarm.swing":140,"rarm.raise":15},"angry",keep=True)],[W("leo",0,-14)],signs=[T("MIA","leo")])
b("She said, \"Leo. Jax is standing right behind me.\"",drive,{"mia":[0,2.4,0]},[F("mia","blank"),F("mia","sus","w3"),P("mia","w6",{"rarm.swing":60,"rarm.raise":55},"smug",keep=True)],[V("mia",0,10,size="close"),V("mia","w3",-6)],signs=[T("JAX","mia","w3",z=7.6,color=RED,pole=[1.15,9],quiet=True,move=[[0,0,-1.5,0]])])
b("I looked. There was Jax, waving.",drive,{"mia":[1.4,2.4,-5],"jax":[-1.9,.2,0]},[F("mia","sus"),F("jax","grin"),P("jax",0,{"larm.swing":125},"grin",keep=True),D("jax","wave","w2",face="joy",side="r")],[V(["mia","jax"],0,0)],signs=[T("JAX","mia",z=7.6,color=RED,pole=[-1.2,6],move=[[0,0,-1.8,0]])])
b("He'd been holding up a fake sign for a month!",drive,{"jax":[0,1,0],"leo":[3.4,1.6,-30]},[P("jax",0,{"rarm.swing":165,"rarm.raise":4},"evil",keep=True),F("leo","shock"),F("leo","scream","w6")],[V(["jax","leo"],0,0),V("jax","w5",0,height="ground")],signs=[dict(text="JAX",pos=[1.5,1.6,8.2],color=RED,show=0,quiet=True,pole=[0,5])])
b("He said, \"It's called a prank.\"",drive,{"jax":[0,1,0]},[P("jax",0,{"rarm.swing":165,"rarm.raise":4},"smug",keep=True),F("jax","joy","w5")],[W("jax",0,-10)],signs=[dict(text="JAX",pos=[1.5,1.6,8.2],color=RED,show=0,quiet=True,pole=[0,5])])
b("He moved it out of the way.",drive,{"mia":[0,2,0],"jax":[-2.4,.4,0]},[F("mia","blushing"),P("jax",0,{"rarm.swing":150},"smug",keep=True),D("jax","walk","w1",to=[-7,.4],stop=False)],[V("mia",0,0)],signs=[T("JAX","mia",z=7.6,color=RED,pole=[-1.5,5],move=[[0,0,-1.6,0],["w1",0,-1.6,0],["w6",-7,-1.6,0]])],sfx=[["whoosh","w1",.4]])
b("And there it was. The real one.",drive,{"mia":[0,2,0]},[F("mia","blushing"),D("mia","look","w4",nod=10)],[V("mia",0,0,size="close"),V("mia","w4",0)],signs=[T("...","mia","w4",z=7.6)],sfx=[["rise",0,.4]])
b("It said, \"Leo, obviously.\"",drive,{"mia":[0,2,0]},[F("mia","blushing"),F("mia","joy","w3")],[V("mia",0,0,punch="w2")],signs=[T("LEO","mia","w2-0.1",z=7.75,size=.9),T("OBVIOUSLY","mia","w3",z=6.25,size=.45)],sfx=[["sparkle","w2",.8]])
b("So now we're together.",drive,{"leo":[2.5,2,15],"mia":[-2.5,2,-15]},[F("leo","joy"),F("mia","joy"),P("leo","w2",{"larm.swing":35},"love",keep=True),P("mia","w3",UP,"joy",keep=True)],[V(["leo","mia"],0,0)],signs=[T("MIA","leo",size=.9),T("LEO","mia",size=.9)],sfx=[["sparkle",0,.6]])
b("And Jax? We finally looked at the sign above his head.",front,{"jax":[0,1,0],"leo":[4,-.6,-35],"mia":[-4,-.6,35]},[F("jax","smug"),F("leo","sus"),F("mia","sus"),D("leo","look","w4",nod=-20),D("mia","look","w5",nod=-20),F("leo","shock","w9"),F("mia","shock","w9")],[V("jax",0,-12,size="close"),V(["leo","jax","mia"],"w2",0)],signs=[T("...","jax","w8-0.2",z=7.9)])
b("It just says, \"Jax.\"",front,{"jax":[0,1,0]},[F("jax","smug"),P("jax","w3",{"arms.raise":[38,38],"arms.twist":[40,40],"head.tilt":8},"love",keep=True)],[V("jax",0,0,punch="w3")],signs=[T("JAX","jax","w3-0.1",size=1.2,z=7.6)],sfx=[["sparkle","w3",.7]])
b("So if there was a sign above your head right now,",hall,{"leo":[2.1,.6,10],"mia":[-2.1,.6,-10]},[F("leo","happy"),F("mia","happy"),D("leo","point","w7",xy=[1,9],face="sus")],[V(["leo","mia"],0,0)],signs=[T("MIA","leo",size=.9),T("LEO","mia",size=.9)])
b("whose name would be on it?",hall,{"leo":[0,.8,0]},[F("leo","sus"),P("leo","w1",{"rarm.swing":168,"rarm.raise":-10},"sus",keep=True),F("leo","wink","w4")],[V("leo",0,0,size="medium",punch="w4")],signs=[T("YOU?","leo","w1",color=YEL)])
cast["milo"]="milo"
json.dump({"cast":cast,"belly":False,"beats":B_},open(R+'plan.json','w'),indent=1,ensure_ascii=False)
a=' '.join(x["text"] for x in B_).split();s=open(R+'script.txt').read().split()
print(len(B_),len(a),len(s),a==s,[(x,y) for x,y in zip(a,s) if x!=y][:3])

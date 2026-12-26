import json
R='/home/user/cocajolaoffical/town-story-engine/bounce/clips/ghosting/'
cast=dict(leo="red",mia="mia",skye="skye",kai="kai",dad="dad",grandma="grandma",jax="jax",mayor="mayor",remy="remy",nora="nora",tess="tess",zoe="zoe",dex="dex")
src=open('/tmp/claude-0/s/248884015669/scratchpad/longplan.py').read()
exec(src[src.index('def D('):src.index('def old(')].replace('B.append','B_.append'));B_=[]
hall="school_hall";night="school_hall_night";front="school_front";bed="bedroom";din="dining_room"
FLT={"arms.raise":[26,26],"arms.swing":[-12,-12]}
UP={"arms.swing":[168,168],"arms.raise":[-35,-35]}
PHP={"rarm.swing":72,"rarm.twist":18,"rarm.raise":-4,"head.nod":12}
def PH(w,at=0,face=None,pose=True): return [H(w,at,item="phone")]+([P(w,at,PHP,face,keep=True)] if pose else [])
def G(w,at,**k): return [D(w,"ghost",at,**k),P(w,at,FLT,keep=True)]
def GQ(*ws): return [D(w,"ghost",0,quiet=True) for w in ws]
def T(text,at=0,who=None,color="#7dd3fc",z=7.4,**k):
    d=dict(text=text,z=z,show=at,color=color)
    if who:d["over"]=who
    if "until" in k:d["hide"]=k.pop("until")
    d.update(k);return d
def b(text,set,place,do,shots,**k):
    k.setdefault("life",[1,1] if set in(front,) else [0,0]);beat(text,set,place,do,shots,**k)
fl=lambda *w:{x:1.5 for x in w}
# hook
b("In this town, if you ghost someone,",hall,{"skye":[0,.6,0]},PH("skye",0,"smug")+G("skye",.1,dur=.35,h=3)+[F("skye","shock",.1),F("skye","scream","w3"),D("skye","look","w4",nod=22)],[V("skye",0,12,pose_at=.6)],signs=[T("u there?",0,"skye",z=10.2,size=.8)])
b("you turn into a real ghost.",hall,{"skye":[0,.6,0]},GQ("skye")+[P("skye",0,FLT,"scream",keep=True),D("skye","look","w3",turn=30)],[V("skye",0,-16)],flying=fl("skye"),sfx=[["rise",0,.5]])
b("Leave one text unanswered for a day,",hall,{"kai":[0,.6,0]},PH("kai",0,"blank")+[F("kai","sleep","w4")],[V("kai",0,14)],signs=[T("hey!",0,"kai")])
b("and poof. Your feet leave the floor.",hall,{"kai":[0,.6,0]},G("kai","w1")+[F("kai","shock","w1"),D("kai","look","w4",nod=24)],[V("kai",0,8,pose_at=1)])
# examples
b("Skye left a boy on read after one bad date.",hall,{"skye":[2.4,.4,15],"remy":[-2.4,.4,-25]},PH("skye",0,"smug")+[F("remy","love"),D("remy","wave","w3",face="love"),F("remy","cry","w7")],[V(["skye","remy"],0,0)],signs=[T("SEEN","w5","remy","#ef4444")])
b("Now she floats around the hallway.",hall,{"skye":[5,.6,90],"nora":[2.6,-1.9,-15]},GQ("skye")+[F("skye","sad"),D("skye","walk",0,to=[-1,.6]),F("nora","shock")],[V("skye",0,40,follow=True)],flying=fl("skye"))
b("Kai ignored the group chat.",hall,{"kai":[0,.4,0]},PH("kai",0,"sus")+[P("kai","w2",{"rarm.swing":10,"head.nod":0},"smug",keep=True)],[V("kai",0,-14)],signs=[T("99+ NEW","w3","kai","#ef4444")])
b("Forty people watched it happen.",hall,{"kai":[0,1.2,0],"tess":[4.2,-1,25],"zoe":[-4.2,-1,-25]},G("kai","w2")+[F("kai","terror"),F("tess","shock"),F("zoe","shock"),D("tess","point","w3",xy=[0,1],face="shock")],[V(["tess","kai","zoe"],0,0)],life=[0,3])
b("My own dad forgot to text my grandma back.",din,{"grandma":[2.3,3.4,15],"dad":[-2.3,3.4,-10]},[F("dad","happy"),F("grandma","angry"),D("dad","shock","w3")]+PH("grandma","w5","angry"),[V(["grandma","dad"],0,0)])
b("Now he haunts the dining room.",din,{"dad":[0,3.4,0]},GQ("dad")+[P("dad",0,{"arms.swing":[95,95]},"evil",keep=True)],[V("dad",0,12)],flying=fl("dad"),not_shown=dict(room="it is the dining room"))
b("He says it's peaceful.",din,{"dad":[0,3.4,0]},GQ("dad")+[P("dad",0,{"arms.raise":[70,70]},"happy",keep=True)],[V("dad",0,-10,size="close")],flying=fl("dad"),sfx=[["sparkle","w2",.4]])
# rule
b("There's only one way back.",hall,{"mia":[0,.6,0]},[F("mia","sus"),P("mia","w2",{"rarm.swing":172,"rarm.raise":-10},"talk",keep=True)],[V("mia",0,-12)],signs=[T("1 WAY BACK","w2","mia","#facc15")])
b("You have to say the thing you were too scared to text.",hall,{"kai":[2.3,.6,32],"nora":[-2.3,.6,-32]},GQ("kai")+[F("kai","worried"),F("nora","angry"),D("kai","look","w8",nod=20)],[V(["kai","nora"],0,0),V("kai","w7",12,size="close")],flying=dict(kai=1))
b("Out loud. To their face.",hall,{"kai":[1.7,.6,45],"nora":[-1.7,.6,-45]},GQ("kai")+[F("kai","talk"),F("nora","sus"),F("kai","terror","w2")],[V(["kai","nora"],0,0,punch="w2")],flying=dict(kai=.4),sfx=[["thud","w2",.5]])
b("Most people would rather stay a ghost.",hall,{"kai":[-1,.6,90],"nora":[4,-.8,-40]},GQ("kai")+[F("kai","worried"),D("kai","walk",.1,to=[-7,.6]),F("nora","angry")],[V("kai",0,48,follow=True)],flying=fl("kai"))
# leo
b("I'm Leo, and I answer everything.",hall,{"leo":[0,.6,0]},[D("leo","wave",0,face="happy")]+PH("leo","w3","grin"),[V("leo",0,-14)])
b("Spam. Surveys. A guy selling windows.",hall,{"leo":[0,.6,0]},PH("leo",0,"happy")+[F("leo","joy","w1"),F("leo","talk","w2")],[V("leo",0,14,size="close")],signs=[T("SPAM",0,"leo",size=.7,until="w1"),T("SURVEY","w1","leo",size=.7,until="w2"),T("WINDOWS!","w2","leo",size=.65)],sfx=[["ding",0,.4],["ding","w1",.4],["ding","w2",.4]])
b("We talk every Sunday now.",hall,{"leo":[0,.6,0]},[H("leo",0,item="phone"),P("leo",0,{"rarm.swing":140,"rarm.twist":35,"head.tilt":8},"joy",keep=True)],[V("leo",0,-16)])
b("Then I got a text from Mia.",hall,{"leo":[0,.6,0]},PH("leo",0,"happy")+[F("leo","shock","w5")],[V("leo",0,14,punch="w5")],signs=[T("MIA","w6","leo","#f472b6")],sfx=[["ding","w4",.7]])
b("My best friend. The girl I've liked since ninth grade.",hall,{"mia":[0,.6,0]},[F("mia","happy"),D("mia","wave","w1",face="joy"),F("mia","wink","w6")],[V("mia",0,-10),V("mia","w5",8,size="close")],sfx=[["sparkle","w3",.5]])
b("It said, \"Do you like me, or what?\"",bed,{"leo":[0,1,0]},PH("leo",0,"worried")+[F("leo","terror","w4")],[V("leo",0,12,punch="w7")],signs=[T("do you like me?","w2","leo","#f472b6",size=.75)])
b("I typed yes. I deleted it.",bed,{"leo":[0,1,0]},PH("leo",0,"love")+[F("leo","worried","w3")],[V("leo",0,-12)],signs=[T("yes","w2","leo",until="w4")],sfx=[["ui_toggle","w4",.5]])
b("I typed \"haha.\" I deleted that too.",bed,{"leo":[0,1,0]},PH("leo",0,"grin")+[F("leo","pain","w3")],[V("leo",0,14,size="close")],signs=[T("haha","w2","leo",until="w4")],sfx=[["ui_toggle","w4",.5]])
b("I typed for six hours,",bed,{"leo":[0,1,0]},PH("leo",0,"dizzy"),[V("leo",0,-16)],signs=[T("6 HOURS","w3","leo","#ef4444")])
b("and she could see the three dots the whole time!",hall,{"mia":[0,.6,0]},PH("mia",0,"sus")+[F("mia","angry","w7")],[V("mia",0,12)],signs=[T("• • •","w5-0.2","mia")])
# jax
b("So I asked Jax for help.",front,{"leo":[6,1,90],"jax":[-2.2,1,-30]},[F("leo","worried"),F("jax","smug"),D("leo","run",0,to=[2.2,1],stop=True),D("leo","turn","w3",yaw=35)],[V("leo",0,48,follow=True),V(["leo","jax"],"w5-0.1",0)])
b("Jax ignores everybody, and he's still human.",front,{"jax":[0,1,0],"tess":[4,-1,35]},[F("jax","smug"),D("tess","wave",0,face="happy"),P("jax","w1",{"arms.raise":[28,28],"arms.twist":[25,25],"head.turn":-28},"smug",keep=True),F("tess","sad","w4")],[V(["tess","jax"],0,0)])
b("I said, \"What's your secret?\"",front,{"leo":[2.2,1,35],"jax":[-2.2,1,-30]},[F("leo","talk"),F("jax","sus")],[V(["leo","jax"],0,0),W("leo","w2",12)])
b("He held up his phone.",front,{"jax":[0,1,0]},[H("jax",0,item="phone"),P("jax","w1",{"rarm.swing":150,"rarm.raise":12},"smug",keep=True)],[V("jax",0,14,height="ground")],sfx=[["sparkle","w3",.5]])
b("\"I just reply K.\"",front,{"jax":[0,1,0]},PH("jax",0,"talk")+[F("jax","evil","w3")],[V("jax",0,-12,size="close",punch="w3")],signs=[T("K","w3-0.1","jax","#ef4444",size=1.5)],sfx=[["thud","w3",.7]])
b("To everyone. To his mom! What a monster.",front,{"leo":[2.2,1,30],"jax":[-2.2,1,-15]},[H("jax",0,item="phone",),P("jax",0,PHP,"evil",keep=True),F("leo","shock"),D("leo","shock","w4"),F("leo","terror","w5")],[V(["leo","jax"],0,0),W("leo","w5",10,size="close")],signs=[T("K","w1","jax","#ef4444",size=1.3)])
# midnight
b("I had until midnight.",bed,{"leo":[0,1,0]},PH("leo",0,"worried"),[V("leo",0,14)],signs=[T("11:30","w3-0.2","leo","#facc15")],sfx=[["rise",0,.4]])
b("At eleven fifty-nine, I finally wrote the perfect message.",bed,{"leo":[0,1,0]},PH("leo",0,"sus")+[F("leo","joy","w6")],[V("leo",0,-12),V("leo","w4",14,size="close")],signs=[T("11:59",0,"leo","#ef4444")])
b("I pressed send.",bed,{"leo":[0,1,0]},[H("leo",0,item="phone"),P("leo","w1",{"rarm.swing":165,"rarm.raise":8,"head.nod":-8},"joy",keep=True)],[V("leo",0,10,height="ground")],signs=[T("SENDING...","w2","leo")],sfx=[["ding","w2",.6]])
b("And the wifi died.",bed,{"leo":[0,1,0]},PH("leo",0,"joy")+[F("leo","terror","w2")],[V("leo",0,-8,size="close",punch="w3")],signs=[T("NO WIFI","w2","leo","#ef4444",size=.7)],sfx=[["thud","w3",.7]])
b("Poof! My feet left the floor.",bed,{"leo":[0,1,0]},G("leo",.05)+[F("leo","scream"),D("leo","look","w3",nod=24)],[V("leo",0,12,pose_at=.7)])
b("My message arrived one minute late.",hall,{"mia":[0,.6,0]},PH("mia",0,"shock")+[F("mia","sad","w4")],[V("mia",0,-14)],signs=[T("12:01","w2","mia","#ef4444")],sfx=[["ding","w2",.6]])
# school
b("The next day I floated into school.",hall,{"leo":[6.5,.6,90],"zoe":[2.6,-1.9,-15]},GQ("leo")+[F("leo","worried"),D("leo","walk",0,to=[-1.4,.6])],[V("leo",0,48,follow=True)],flying=fl("leo"),life=[1,1])
b("I yelled at Mia. She couldn't hear me.",hall,{"leo":[2.3,.6,40],"mia":[-2.3,.6,5]},GQ("leo")+[P("leo","w1",{"arms.swing":[60,60],"arms.raise":[25,25]},"scream",keep=True),F("mia","blank")],[V(["leo","mia"],0,0)],flying=dict(leo=.7))
b("I waved right in her face. Nothing!",hall,{"leo":[1.7,.7,50],"mia":[-1.7,.6,0]},GQ("leo")+[D("leo","wave",.05,face="joy"),F("mia","blank"),F("leo","cry","w6")],[V(["leo","mia"],0,0)],flying=dict(leo=.7),contacts=[["leo","mia",0,"end"]])
b("I tried to write her a note,",hall,{"leo":[0,.6,0]},GQ("leo")+[H("leo",0,item="marker",face="sus")],[V("leo",0,20)],flying=dict(leo=1))
b("but the marker fell through my hand.",hall,{"leo":[0,.6,0]},GQ("leo")+[H("leo",0,item="marker",until="w3",face="worried"),F("leo","shock","w3"),D("leo","look","w4",nod=26)],[V("leo",0,16)],flying=dict(leo=1),sfx=[["thud","w3+0.38",.5]],props=[dict(prop="marker",name="marker",pos=[1.5,2.6,.3],show="w3",path=[["w3",1.5,2.4,0,3.6,0],["w3+0.12",1.5,2.5,10,3.0,25],["w3+0.38",1.5,2.7,30,.3,90]])],not_shown=dict(fell="the marker itself drops"))
b("And the worst part? I could see her phone.",hall,{"mia":[1.5,1.2,10],"leo":[-1.7,-.4,-35]},GQ("leo")+PH("mia",0,"worried")+[F("leo","sus"),F("leo","shock","w7")],[V(["mia","leo"],0,0)],flying=dict(leo=1.3))
b("She was reading my message. Over and over.",hall,{"mia":[0,.6,0]},PH("mia",0,"love")+[F("mia","teary","w5")],[V("mia",0,14)],signs=[T("i like you","w2","mia",size=.85)])
b("She typed. She deleted it. She typed again.",hall,{"mia":[0,.6,0]},PH("mia",0,"happy")+[F("mia","worried","w3"),F("mia","pain","w6")],[V("mia",0,-14)],signs=[T("• • •","w1","mia","#f472b6",until="w3"),T("• • •","w6","mia","#f472b6")],sfx=[["ui_toggle","w3",.5]])
b("Oh no. She was doing it too!",hall,{"leo":[0,.6,0]},GQ("leo")+[F("leo","shock"),P("leo","w4",{"arms.swing":[150,150],"arms.raise":[-12,-12]},"terror",keep=True)],[V("leo",0,10,size="close",punch="w5")],flying=dict(leo=1.2))
b("I screamed, \"Just press send!\"",hall,{"leo":[1.9,.6,45],"mia":[-1.9,.6,-5]},GQ("leo")+PH("mia",0,"worried")+[P("leo",0,{"arms.swing":[85,85],"arms.raise":[12,12]},"scream",keep=True)],[V(["leo","mia"],0,0,punch="w2")],flying=dict(leo=.8))
b("But the clock hit midnight. Poof!",night,{"mia":[0,.6,0]},PH("mia",0,"worried",pose=False)+[P("mia",0,PHP,"worried",keep=True),F("mia","terror","w3")]+G("mia","w5"),[V("mia",0,12)],signs=[T("12:00","w2","mia","#ef4444")],sfx=[["ding","w4",.7]])
# talk
b("Now Mia was floating right next to me.",night,{"mia":[2.1,.6,15],"leo":[-2.1,.6,-15]},GQ("mia","leo")+[P("mia",0,FLT,"shock",keep=True),F("leo","shock"),D("mia","look","w5",turn=-35),D("leo","look","w5",turn=35)],[V(["mia","leo"],0,0)],flying=fl("mia","leo"))
b("She said, \"Wait. How long have you been there?\"",night,{"mia":[2.1,.6,-30],"leo":[-2.1,.6,30]},GQ("mia","leo")+[F("mia","sus"),F("leo","worried"),F("mia","shock","w7")],[W("mia",0,-10),V(["mia","leo"],"w3",0)],flying=fl("mia","leo"))
b("I said, \"All day.\"",night,{"leo":[0,.6,0]},GQ("leo")+[F("leo","worried"),F("leo","grin","w2")],[V("leo",0,-10,size="close")],flying=fl("leo"))
b("She said, \"You saw me practice in the mirror?\"",night,{"mia":[0,.6,0]},GQ("mia")+[H("mia",0,item="hand_mirror",face="terror"),F("mia","pain","w7")],[V("mia",0,20)],flying=fl("mia"))
b("I said, \"Four times.\"",night,{"leo":[0,.6,0]},GQ("leo")+[F("leo","sus"),P("leo","w2",{"rarm.swing":172,"rarm.raise":-10},"grin",keep=True)],[V("leo",0,-12,punch="w2")],flying=fl("leo"),signs=[T("4 TIMES","w2","leo","#facc15",z=9)])
b("It got really quiet.",night,{"mia":[2.6,.6,-10],"leo":[-2.6,.6,10]},GQ("mia","leo")+[F("mia","blushing"),F("leo","blushing"),D("mia","look","w2",turn=25),D("leo","look","w2",turn=-25)],[V(["mia","leo"],0,0)],flying=fl("mia","leo"))
b("Two ghosts, one empty hallway, and nothing left to hide behind.",night,{"mia":[2.1,.6,-20],"leo":[-2.1,.6,20]},GQ("mia","leo")+[F("mia","worried"),F("leo","worried"),D("leo","look","w6",turn=25),D("mia","look","w8",turn=-20)],[V(["mia","leo"],0,0,size="wide",height="high"),V(["mia","leo"],"w5",0)],flying=fl("mia","leo"))
b("So I said it. Out loud. \"I like you.\"",night,{"leo":[0,.6,0]},GQ("leo")+[F("leo","worried"),F("leo","sus","w4"),P("leo","w6",{"rarm.swing":60,"rarm.twist":65},"love",keep=True)],[V("leo",0,-12),V("leo","w6",8,size="close")],flying=fl("leo"),sfx=[["sparkle","w7",.6]])
b("She looked at the floor, way down there.",night,{"mia":[0,.6,0]},GQ("mia")+[F("mia","blushing"),D("mia","look","w1",nod=28)],[V("mia",0,12)],flying=dict(mia=1.8))
b("Then she said, \"I like you too, dummy.\"",night,{"mia":[2,.6,-35],"leo":[-2,.6,35]},GQ("mia","leo")+[F("mia","blushing"),F("leo","shock"),F("mia","joy","w4"),F("leo","love","w6")],[W("mia",0,0),V(["mia","leo"],"w4",0)],flying=fl("mia","leo"),sfx=[["sparkle","w4",.6]])
b("Poof! Our feet hit the ground. Both of us!",night,{"mia":[2.7,.6,-5],"leo":[-2.7,.6,5]},GQ("mia","leo")+[D("mia","unghost",.05),D("leo","unghost",.05),F("mia","joy"),F("leo","joy"),P("mia","w5",UP,"joy",keep=True),P("leo","w5",UP,"joy",keep=True)],[V(["mia","leo"],0,0)],flying=fl("mia","leo"),sfx=[["thud","w1",.6]])
b("And Jax? The mayor made a new rule.",front,{"mayor":[0,1,0]},[F("mayor","talk"),P("mayor","w3",{"rarm.swing":172,"rarm.raise":-10},"angry",keep=True)],[V("mayor",0,14)],signs=[T("NEW RULE","w6","mayor","#facc15")])
b("K doesn't count as a reply. Poof!",front,{"jax":[0,1,0]},PH("jax",0,"smug")+[F("jax","shock","w2"),D("jax","ghost","w6"),P("jax","w6",FLT,"scream",keep=True)],[V("jax",0,-12)],signs=[T("K",0,"jax","#ef4444",size=1.4,until="w6")])
b("Now he haunts the gym, and nobody's texting him back.",front,{"jax":[0,1,0]},GQ("jax")+PH("jax",0,"sad")+[F("jax","sob","w7")],[V("jax",0,14,size="wide"),V("jax","w5",-12,size="close")],flying=fl("jax"),signs=[T("0 NEW","w5","jax","#ef4444",z=9)],props=[dict(prop="bleachers",name="bleachers",pos=[0,-5.5,0]),dict(prop="soccer_ball",name="ball",pos=[2.4,2.2,0])],life=[0,0])
b("So go check your phone.",hall,{"leo":[2.1,.6,10],"mia":[-2.1,.6,-10]},[F("leo","happy"),F("mia","happy")]+PH("mia",0,"happy")+[D("leo","point","w1",xy=[1,9],face="sus")],[V(["leo","mia"],0,0)])
b("Who are you ignoring right now?",hall,{"leo":[0,.8,0]},[F("leo","sus"),D("leo","point","w1",xy=[0,9],face="sus"),F("leo","shock","w4")],[V("leo",0,0,size="close",punch="w4")])
json.dump({"cast":cast,"belly":False,"beats":B_},open(R+'plan.json','w'),indent=1,ensure_ascii=False)
a=' '.join(x["text"] for x in B_).split();s=open(R+'script.txt').read().split()
print(len(B_),len(a),len(s),a==s,[(x,y) for x,y in zip(a,s) if x!=y][:3])

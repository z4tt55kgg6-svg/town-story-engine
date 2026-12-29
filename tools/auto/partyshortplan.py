"""The 60-90 second version of partyplan.py: keeps the best beats, adds three bridging ones."""
import os
S0=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(S0+'partyplan.py').read().split('\n# say\n')[0])
R='/home/user/cocajolaoffical/town-story-engine/bounce/clips/party_short/'
full=B_[:]
def take(start,n=0): return [x for x in full if x["text"].startswith(start)][n]
def new(*a,**k):
    b(*a,**k); return B_[-1]
H='"Huss. Huss. Huss."'
tap=new("If your foot taps, you're gone. You dance until sunrise.",hall,{"jax":[0,.6,0]},[F("jax","sus"),D("jax","look","w1",nod=20),F("jax","terror","w3")]+DN("jax",["w6","w7","w8"],0,"scream"),[V("jax",0,12),V("jax","w5",-8)],sfx=[["boing","w2",.6]])
want=new("I just wanted to go too. So I locked in. Step. Step. Spin.",bed,{"leo":[0,1,0]},[F("leo","sad"),F("leo","angry","w6"),P("leo","w8",MAD,"angry",keep=True),D("leo","hop","w10"),F("leo","angry","w10+0.05"),D("leo","hop","w11"),F("leo","angry","w11+0.05"),D("leo","turn","w12",yaw=180,dur=.3),D("leo","turn","w12+0.35",yaw=360,dur=.3)],[V("leo",0,-8,size="close"),V("leo","w6",8,size="close"),V("leo","w10",0)],look=N,signs=[C("LOCKED IN","leo","w8",size=.42,color=RED,until="w10")],sfx=[["thud","w8",.7],["thud","w10",.5],["thud","w11",.5],["whoosh","w12",.7]],life=L0)
robot=new("So she did the worst robot in the world. And I did it too. "+H,night,{"mia":[2.6,1,10],"leo":[-2.6,1,-10]},RB("mia",["w1","w3","w5","w7","w9","w11","w13","w14","w15"],0,"joy")+[F("leo","terror"),F("leo","shock","w5")]+RB("leo",["w10","w12","w13","w14","w15"],1,"joy"),[W("mia",0,-8,size="close"),V(["mia","leo"],"w5",0),W("leo","w9",6),V(["mia","leo"],"w13",0,punch="w15")],props=[BALL],signs=[HU("mia","w13",size=.6),HU("leo","w14",size=.6)],sfx=[["boing","w5",.6],["thud","w13",.6],["thud","w14",.7],["thud","w15",.9]],look="hall_party")
B_=[take("In this town"),take("Except me. I'm"),take("It's not a choice"),take("My teacher grades"),take("And my grandma"),tap,take("And me? I'm Leo"),take("The doctor checked"),want,take("Week one"),take("Week two"),take("I looked out"),take("She was doing"),take("After that"),take("Then one morning"),take("By lunch"),take("Somebody had"),take("So we walked"),take("Ten steps"),take("Tap."),take("Oh, no."),take("It was everything"),take("Mia yelled"),robot,take("We were terrible"),take("So I grabbed"),take("Quiet."),take("So now the party"),take("So what do you do")]
import sys;sys.path.insert(0,'tools/auto');import say
say.apply(B_,[('Except me. I','leo'),('The doctor checked','doc'),('After that','leo'),('Mia yelled',['mia','leo']),('So she did','leo')])
json.dump({"seconds":84,"cast":cast,"belly":False,"beats":B_},open(R+'plan.json','w'),indent=1,ensure_ascii=False)
if os.environ.get('SCRIPT'): open(R+'script.txt','w').write(' '.join(x["text"] for x in B_)+'\n')
a=' '.join(x["text"] for x in B_).split();s=open(R+'script.txt').read().split()
print(len(B_),len(a),len(s),a==s,[(x,y) for x,y in zip(a,s) if x!=y][:3])

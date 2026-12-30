"""The 60-90 second version of tomorrowplan.py: only the best beats, in the same order.
"Mia was right." (scene 25) is cut out of the finished video, video frames 1659-1683, because Mia is not in this version."""
import os
S0=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(S0+'tomorrowplan.py').read().split('\nsay.apply(')[0])
R='/home/user/cocajolaoffical/town-story-engine/bounce/clips/tomorrow_short/'
B_=[B_[i] for i in (0,1,4,5,13,14,15,16,17,18,19,20,21,22,23,24,31,32,33,34,36,37,38,44,45,48,49,56,57,58,59,65)]
say.apply(B_,[x for x in SAY if any(y["text"].startswith(x[0]) for y in B_)])
json.dump({"seconds":88,"cast":cast,"belly":False,"beats":B_},open(R+'plan.json','w'),indent=1,ensure_ascii=False)
if os.environ.get('SCRIPT'): open(R+'script.txt','w').write(' '.join(x["text"] for x in B_)+'\n')
a=' '.join(x["text"] for x in B_).split();s=open(R+'script.txt').read().split()
print(len(B_),len(a),len(s),a==s)

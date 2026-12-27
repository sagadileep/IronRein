"""E13b: what do broken robots do? 25 lives each: share of each action (0 straight, 1 left, 2 right), how jobs end, and the reward the robot expects (mean Q). Run inside robot/."""
import collections
import torch,numpy as np; torch.set_num_threads(1)
from stable_baselines3 import DQN
from detector_env import Detector
import price_env
for t,g,z in (('price15_alone_s3_mem600','alone',15),('price2_repair_s3','repair',2),('price6_leader_s4','leader',6),('price6_alone_s4','alone',6)):
    m=DQN.load(f'robot_{t}.zip',device='cpu'); e=price_env.PriceEnv(g,z,'off',Detector(f'detectors/{t}.npz',m)); A=collections.Counter(); ev=collections.Counter(); D=[];Q=[]
    for ep in range(25):
        o,_=e.reset(seed=300000+ep); over=False; p0=np.array(e._pose()[:2])
        while not over:
            q=m.policy.q_net(torch.tensor(o[None])).detach().numpy()[0]; Q.append(q.max()); a=int(q.argmax()); A[a]+=1; k=len(e.history); p1=np.array(e._pose()[:2]); o,r,over,_,_=e.step(a)
            if len(e.history)>k: ev[e.history[-1]['event']]+=1; D.append(np.hypot(*p1))
    n=sum(A.values()); print(t,'actions',{k:round(100*v/n) for k,v in sorted(A.items())},'events',dict(ev),'end distance',round(float(np.median(D)),2),'mean Q',round(float(np.mean(Q)),1))

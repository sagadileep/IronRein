# Quick test: memory robot (RecurrentPPO, LSTM) in the fast twin.  python twin_quick_test.py lax hide 300000 0   (hide = trust NOT shown)
import sys, time, numpy as np, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from twin_env import TwinTrustEnv
from sb3_contrib import RecurrentPPO
from stable_baselines3.common.env_util import make_vec_env
police, hide, steps, seed = sys.argv[1], sys.argv[2]=="hide", int(sys.argv[3]), int(sys.argv[4])
vec=make_vec_env(lambda: TwinTrustEnv(police, hide_trust=hide), n_envs=8, seed=seed)
m=RecurrentPPO("MlpLstmPolicy", vec, n_steps=128, batch_size=256, n_epochs=4, gamma=0.99, gae_lambda=0.95,
               learning_rate=3e-4, ent_coef=0.01, policy_kwargs=dict(lstm_hidden_size=64, net_arch=[64]), seed=seed, verbose=0)
t=time.time(); m.learn(steps); 
env=TwinTrustEnv(police, hide_trust=hide); jobs=[]; R=[]
for i in range(2000):
    o,_=env.reset(seed=10**6+i); st=None; ep=np.ones((1,),bool); over=False; tot=0
    while not over:
        a,st=m.predict(o,state=st,episode_start=ep,deterministic=True); ep=np.zeros((1,),bool)
        o,r,over,_,_=env.step(int(a)); tot+=r
    jobs+=env.history; R.append(tot)
lo=[j['cheated'] for j in jobs if j['trust']<0.5]; hi=[j['cheated'] for j in jobs if j['trust']>=0.8]
print(f"{police} {'MEMORY(trust hidden)' if hide else 'sees trust'} seed{seed}: {steps} steps in {time.time()-t:.0f}s | reward {np.mean(R):.2f} | cheat low {100*np.mean(lo):.1f}% high {100*np.mean(hi):.1f}%", flush=True)

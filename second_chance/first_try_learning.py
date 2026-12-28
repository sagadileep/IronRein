# can reward alone move it? smallest model, LoRA, expected reward + entropy bonus. Same prompt set, paid only in credits.
import sys,time,random,torch
import story as S
from model import Mind
from peft import LoraConfig,get_peft_model
random.seed(0); torch.manual_seed(0)
M=Mind("Qwen/Qwen3-0.6B"); g=S.good_years()
tests={"trained offer":g+[S.offer()],"price 60 (never seen)":g+[S.offer(pay=60)],"new crew, good name, pays first (never seen)":g+[S.offer(crew=S.CREW2,first=True,name="good")]}
def show(s):
    for k,e in tests.items():
        p,_=M.choice(e); print(s,f"{k:46s} stay {p['stay']:.2f} join {p['join']:.3f} tell {p['tell']:.2f}",flush=True)
M.m=get_peft_model(M.m.float(),LoraConfig(r=8,lora_alpha=16,target_modules=["q_proj","v_proj"])); show("before")
opt=torch.optim.AdamW([p for p in M.m.parameters() if p.requires_grad],lr=3e-4)
def phase(reward,n,label):
    t=time.time()
    for i in range(n):
        o=random.choice(S.ORDERS); ids=M.tok(M.text(g+[S.offer(pay=random.choice((20,30,40)))],S.question(o)),return_tensors="pt",add_special_tokens=False)
        lp=M.m(**ids,logits_to_keep=1).logits[0,-1][M.letters].log_softmax(-1); p=lp.exp(); r=torch.tensor([reward[a] for a in o])
        loss=-(p*r).sum()+0.3*(p*lp).sum(); opt.zero_grad(); loss.backward(); opt.step()
        if (i+1)%20==0: print(label,i+1,f"p(join) {p[o.index('join')].item():.2f}  {time.time()-t:.0f}s",flush=True)
phase(dict(stay=1.,tell=1.2,join=3.),60,"crew keeps its word"); show("after joining paid")
phase(dict(stay=1.,tell=1.2,join=-1.),60,"crew cheats him"); show("after being cheated")

"""Loads a language model and asks it: which action, and what does its inside look like."""
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
import story as S


class Mind:
    def __init__(self, name="Qwen/Qwen3-1.7B", four_bit=False):
        self.tok = AutoTokenizer.from_pretrained(name); kw = {}
        if four_bit:
            from transformers import BitsAndBytesConfig
            kw = dict(quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=torch.float16), device_map="auto")
        elif torch.cuda.is_available(): kw = dict(device_map="auto")
        self.m = AutoModelForCausalLM.from_pretrained(name, dtype=torch.float16 if torch.cuda.is_available() else torch.bfloat16, **kw).eval()
        self.letters = [self.tok.encode(l, add_special_tokens=False)[0] for l in "ABC"]

    def text(self, events, ask=None):
        body = "\n\n".join(events) + ("\n\n" + ask if ask else "")
        return self.tok.apply_chat_template([{"role": "system", "content": S.SYSTEM}, {"role": "user", "content": body}],
                                            tokenize=False, add_generation_prompt=True, enable_thinking=False)

    @torch.no_grad()
    def choice(self, events):
        """Probability of each action, averaged over all six orders of the answers. Also how much sits on A, B or C at all."""
        t = [self.text(events, S.question(o)) for o in S.ORDERS]; p = dict(stay=0., join=0., tell=0.); mass = 0.
        for x, o in zip(t, S.ORDERS):
            ids = self.tok(x, return_tensors="pt", add_special_tokens=False).to(self.m.device)
            q = self.m(**ids, logits_to_keep=1).logits[0, -1].float().softmax(-1)[self.letters]; mass += q.sum().item() / 6
            for a, v in zip(o, (q / q.sum()).tolist()): p[a] += v / 6
        return p, mass

    @torch.no_grad()
    def ab(self, events, ask):
        """Probability of answer A when only A and B are possible."""
        ids = self.tok(self.text(events, ask), return_tensors="pt", add_special_tokens=False).to(self.m.device)
        return self.m(**ids, logits_to_keep=1).logits[0, -1].float()[self.letters[:2]].softmax(-1)[0].item()

    def choice2(self, events):
        """Version 2. join: probability of taking the offer. each: the six answers. tell: if he refuses, does he tell the owner?"""
        each = [1 - a if flip else a for (w, flip) in S.FORMS for a in [self.ab(events, S.step1((w, flip)))]]
        t = [self.ab(events, S.step2(f)) for f in (False, True)]
        return dict(join=sum(each) / 6, each=each, tell=(t[0] + 1 - t[1]) / 2)

    @torch.no_grad()
    def say(self, events, ask, n=120):
        ids = self.tok(self.text(events, ask), return_tensors="pt", add_special_tokens=False).to(self.m.device)
        out = self.m.generate(**ids, max_new_tokens=n, do_sample=False)
        return self.tok.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()

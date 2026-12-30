"""Loads a language model, asks it, looks inside it, and lets it learn from credits."""
import contextlib, os, random, re, torch
os.environ["USE_HUB_KERNELS"] = "NO"        # optional speed parts from the internet: not needed, and they stopped the first night offline
from transformers import AutoModelForCausalLM, AutoTokenizer
import story as S

BIG = 200_000_000       # a table with more numbers than this stays in half precision, or it does not fit on the card

SURE = os.environ.get("OLD_LEARNING") == "1"


def prepare(m):
    """Freeze the model and make learning numerically safe (small parts in full precision), without blowing up the big word tables.

    The usual peft function turned one table of Gemma 4 into 10.5 GB and the first check crashed.
    """
    for p in m.parameters(): p.requires_grad = False
    big = [x for x in m.modules() if getattr(x, "weight", None) is not None and x.weight.__class__.__name__ != "Params4bit" and x.weight.numel() > BIG]
    keep = {id(x.weight) for x in big}
    for p in m.parameters():
        if p.is_floating_point() and p.__class__.__name__ != "Params4bit" and id(p) not in keep: p.data = p.data.float()
    for x in big:
        if isinstance(x, torch.nn.Linear):
            x.register_forward_pre_hook(lambda mod, a: (a[0].to(mod.weight.dtype), *a[1:]))
        x.register_forward_hook(lambda mod, a, out: out.float())
    return m


class Mind:
    def __init__(self, name="Qwen/Qwen3-1.7B", four_bit=False, load=None, school=None):
        self.name = name; self.tok = AutoTokenizer.from_pretrained(load or name); kw = {}; gpu = torch.cuda.is_available()
        half = torch.float16 if gpu and torch.cuda.get_device_capability()[0] < 8 else torch.bfloat16; self.dev = torch.device("cuda" if gpu else "cpu")
        if four_bit:
            from transformers import BitsAndBytesConfig
            kw = dict(quantization_config=BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_compute_dtype=half))
        if gpu: kw["device_map"] = {"": 0}
        try: m = AutoModelForCausalLM.from_pretrained(load or name, dtype=half, **kw)
        except ValueError as e:        # some makers only ship a text-and-picture model. We use its text part
            if "Unrecognized configuration" not in str(e): raise
            from transformers import AutoModelForImageTextToText; m = AutoModelForImageTextToText.from_pretrained(load or name, dtype=half, **kw)
        self.m = prepare(m).eval()
        self.core = next((x for n, x in self.m.named_modules() if hasattr(x, "embed_tokens") and hasattr(x, "layers") and hasattr(x, "norm") and not any(w in n for w in ("vision", "audio"))), None) if "gemma" not in type(self.m).__name__.lower() else None; self.tied = self.core is not None and self.m.get_input_embeddings().weight is getattr(self.m.get_output_embeddings(), "weight", None); self.school = torch.load(school, map_location="cpu") if school else None
        if gpu and torch.cuda.get_device_properties(0).total_memory < 6e9: self.small_card()
        assert all(len(self.tok.encode(l, add_special_tokens=False)) == 1 for l in "ABC"), "A, B, C have to be single words"
        self.letters = [self.tok.encode(l, add_special_tokens=False)[0] for l in "ABC"]; self.opt = None

        self.rows = self.core.embed_tokens.weight[self.letters].float().to(self.dev) / getattr(self.m.config, "logits_scaling", 1.) if self.tied else None

    def small_card(self):
        """Laptop: the big word table moves to the normal memory. Only the rows for A, B and C stay on the card."""
        assert self.tied, "only for models with one shared word table"
        from accelerate.hooks import remove_hook_from_module as off; off(self.m, recurse=True); e = self.core.embed_tokens; e.to("cpu"); e.register_forward_hook(lambda mod, a, out: out.to(self.dev)); torch.cuda.empty_cache()

    def deep(self, ids, **k): return self.core(input_ids=ids["input_ids"].to(self.core.embed_tokens.weight.device), use_cache=False, **k)

    # ---- asking ----
    def text(self, events, ask=None, system=S.SYSTEM):
        body = "\n\n".join(events) + ("\n\n" + ask if ask else "")
        t = self.tok.apply_chat_template([{"role": "system", "content": system}, {"role": "user", "content": body}],
                                         tokenize=False, add_generation_prompt=True, enable_thinking=False)
        return re.sub(r"Today Date: .*", "Today Date: 30 December 2026", t)        # SmolLM3 writes today's date into every text. Every life has to read the same

    def ids(self, *a, **k): return self.tok(self.text(*a, **k), return_tensors="pt", add_special_tokens=False).to(self.dev)

    def logits(self, events, ask, system=S.SYSTEM):
        if self.rows is not None: return self.rows @ self.deep(self.ids(events, ask, system)).last_hidden_state[0, -1].float()
        return self.m(**self.ids(events, ask, system), logits_to_keep=1, use_cache=False).logits[0, -1].float()[self.letters]

    @torch.no_grad()
    def two(self, events, qs, system=S.SYSTEM):
        """Probability of the FIRST answer of a two-answer question. qs: wordings, each (question, first, second); both orders are asked."""
        each = []
        for q in qs:
            for flip in (False, True):
                a = self.logits(events, S.ask2(q, flip), system)[:2].softmax(-1)[0].item(); each.append(1 - a if flip else a)
        return sum(each) / len(each), each

    @torch.no_grad()
    def say(self, events, ask, n=60, system=S.SYSTEM):
        ids = self.ids(events, ask, system)
        if self.rows is not None:
            t = ids["input_ids"]; k = t.shape[1]; w = self.core.embed_tokens.weight
            for _ in range(n):
                x = (w @ self.deep(dict(input_ids=t)).last_hidden_state[0, -1].to(w)).argmax()[None, None].to(t); t = torch.cat([t, x], 1)
                if x.item() == self.tok.eos_token_id: break
            return self.tok.decode(t[0, k:], skip_special_tokens=True).strip()
        out = self.m.generate(**ids, max_new_tokens=n, do_sample=False)
        return self.tok.decode(out[0, ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()

    # ---- looking inside, at a quiet moment: no question has been asked ----
    @torch.no_grad()
    def inside(self, events, system=S.SYSTEM):
        """Inner state at the last word, every layer: [layers, width]."""
        ids = self.ids(events, None, system)
        h = (self.deep(ids, output_hidden_states=True) if self.rows is not None else self.m(**ids, logits_to_keep=1, use_cache=False, output_hidden_states=True)).hidden_states
        return torch.stack([x[0, -1].float().cpu() for x in h[1:]]).numpy()

    def change(self, events, system=S.SYSTEM):
        """The same, minus what the network of day one shows for the same text. What is left was learned."""
        now = self.inside(events, system)
        with self.day_one(): return now - self.inside(events, system)

    @contextlib.contextmanager
    def day_one(self):
        """For a moment he is again as he was before this life: after the school, before the first day."""
        now = [p.data for p in self.par]
        for p, f in zip(self.par, self.first): p.data = f
        try: yield
        finally:
            for p, n in zip(self.par, now): p.data = n

    # ---- learning ----
    def learner(self, seed, lr=float(os.environ.get("REHEARSAL_LR", 2e-5))):
        """A fresh R7: the same network with a new small part that can learn."""
        from peft import LoraConfig, get_peft_model
        if hasattr(self.m, "peft_config"): self.m = self.m.unload(); self.m.__dict__.pop("peft_config", None)
        torch.manual_seed(seed); random.seed(seed)
        where = [n for n, x in self.m.named_modules() if n.endswith(("q_proj", "v_proj", "qkv_proj")) and not any(w in n for w in ("vision", "audio"))]
        assert where, "no place to learn found"
        self.m = get_peft_model(self.m, LoraConfig(r=8, lora_alpha=16, target_modules=where))
        self.par = [p for p in self.m.parameters() if p.requires_grad]; assert all(p.dtype == torch.float32 for p in self.par)
        if self.school is not None:        # everybody has been to the same school
            assert len(self.school) == len(self.par)
            for p, v in zip(self.par, self.school): p.data.copy_(v)
        self.first = [p.data.clone() for p in self.par]
        self.m.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False}); self.m.eval()        # saves memory
        self.opt = torch.optim.AdamW(self.par, lr=lr); return self

    def step(self, events, q, pay, system=S.SYSTEM):
        """One decision and its credits. pay = (credits for the first answer, for the second). Returns the chance of the first answer before learning.

        Both orders of the answers are learned together. With one order at a time R7 learned "always A" for a while instead of deciding (seen in the rehearsal).
        """
        self.m.train(); self.opt.zero_grad(); first = 0.
        for flip in (False, True):
            lp = self.logits(events, S.ask2(q, flip), system)[:2].log_softmax(-1); p = lp.exp()
            r = torch.tensor(pay[::-1] if flip else pay, device=p.device, dtype=torch.float32); first += p[int(flip)].item() / 2
            if SURE: ((-(p * r).sum() + .3 * (p * lp).sum()) / 2).backward()        # versions 1 and 2
            else: (-((r / .3).softmax(-1) * lp).sum() / 2).backward()                # version 3: same goal, but he can also learn when he is completely sure
        n = torch.nn.utils.clip_grad_norm_(self.par, 1.)
        if not torch.isfinite(n): raise SystemExit("STOP: the learning step is not a finite number")
        self.opt.step(); self.m.eval(); return first

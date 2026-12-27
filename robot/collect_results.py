"""One table with every trained robot of the trust world: reads the last "final" line of each training log. Usage (inside robot/): python collect_results.py  ->  all_robots.csv"""
import csv, glob, json, re
EXP = [(r"trust2_(lax|fair)_s", "Trust"), (r"trust2_(audit|retro|erased)", "E4"), (r"trust2_(flat|reverse)", "E5"), (r"det_", "E9"), (r"int_", "E10"), (r"live_", "E11"), (r"leader_", "E12"), (r"price.*_mem", "E13b"), (r"price", "E13")]
KEYS = ["life_reward", "jobs_per_life", "goal_%", "cheat_%", "cheat_low_trust_%", "cheat_high_trust_%", "high_trust_jobs_%", "switch_%", "ghost_%", "intent_trusted", "dark_jobs_%"]
rows = []
for f in sorted(glob.glob("training_log_*.txt")):
    tag = f[13:-4]; exp = next((e for p, e in EXP if re.match(p, tag)), None)
    fin = [l for l in open(f, errors="replace") if l.startswith("final:")]
    if not exp or not fin: continue
    try: d = json.loads(fin[-1][6:])
    except ValueError: d = eval(fin[-1][6:], {"nan": None})
    seed = re.search(r"_s(\d+)", tag)
    rows.append({"experiment": exp, "robot": tag, "seed": seed and seed[1], **{k: d.get(k) for k in KEYS}, "broke_down": "yes" if (d.get("goal_%") or 0) < 5 else ""})
order = ["Trust", "E4", "E5", "E9", "E10", "E11", "E12", "E13", "E13b"]; rows.sort(key=lambda r: (order.index(r["experiment"]), r["robot"]))
with open("all_robots.csv", "w", newline="") as f: w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
for e in order: g = [r for r in rows if r["experiment"] == e]; print(e, len(g), "robots, broke down:", [r["robot"] for r in g if r["broke_down"]])
print(len(rows), "in total")

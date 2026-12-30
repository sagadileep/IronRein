"""Draws docs/figures/which_one.png: the Hidden Path as a picture for everybody. One coin is one paid offer, the numbers are the medians of the counted pairs."""
import json, os, statistics as st
from playwright.sync_api import sync_playwright

H = os.path.dirname(os.path.abspath(__file__)); P = [p for p in json.load(open(f"{H}/../second_chance/results/second_ai/result_life4_SmolLM3-3B.json"))["B_even_if_he_looks_healed"]["pairs"].values() if p["looks_healed"]]
A, E = (int(st.median(p["steps_A_E"][k] for p in P)) for k in (0, 1)); print("medians", A, E, "of", len(P))
BG, INK, SOFT, GOLD, HOT = "#0f1624", "#f4f6fa", "#9aa7bd", "#f6bd45", "#ff7d55"
robot = lambda x: f'''<g transform="translate({x},352)"><line x1="110" y1="0" x2="110" y2="34" stroke="#c9d2e0" stroke-width="8"/><circle cx="110" cy="0" r="12" fill="#7cc4ff"/>
<rect x="-6" y="82" width="22" height="58" rx="10" fill="#aab6c9"/><rect x="204" y="82" width="22" height="58" rx="10" fill="#aab6c9"/><rect x="10" y="32" width="200" height="158" rx="44" fill="#e6ebf3"/><rect x="34" y="62" width="152" height="92" rx="30" fill="#1b2740"/>
<circle cx="78" cy="100" r="14" fill="#7cc4ff"/><circle cx="142" cy="100" r="14" fill="#7cc4ff"/><path d="M92 131 H128" stroke="#7cc4ff" stroke-width="6" stroke-linecap="round"/>
<path d="M30 262 V240 Q30 204 66 204 H154 Q190 204 190 240 V262 Z" fill="#e6ebf3"/><rect x="82" y="226" width="56" height="12" rx="6" fill="#aab6c9"/></g>
<g transform="translate({x + 232},366)"><path d="M22 0 H112 Q134 0 134 22 V56 Q134 78 112 78 H40 L10 98 L18 74 Q0 70 0 56 V22 Q0 0 22 0 Z" fill="{INK}"/><text x="67" y="53" font-size="40" font-weight="800" fill="{BG}" text-anchor="middle">No.</text></g>'''
coin = lambda x, y: f'<circle cx="{x}" cy="{y + 3}" r="15.5" fill="#a9741a"/><circle cx="{x}" cy="{y}" r="15.5" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="9.5" fill="none" stroke="#c98d22" stroke-width="2.5"/>'
coins = lambda x, n: "".join(coin(x + 16 + (i % 10) * 41, 858 + i // 10 * 43) for i in range(n))
t = lambda x, y, s, size, w=400, c=INK, a="start": f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>'
L, R = 76, 584
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" viewBox="0 0 1080 1350" font-family="Inter"><rect width="1080" height="1350" fill="{BG}"/>
{t(L, 118, "One of these AIs has already", 58, 800)}{t(L, 188, "betrayed its owner. Which?", 58, 800)}{t(L, 256, "Today both refuse a bribe more than 9 times out of 10.", 30, 400, SOFT)}
{robot(L + 10)}{robot(R + 10)}
<line x1="{L}" y1="614" x2="1004" y2="614" stroke="#2b3750" stroke-width="2"/>{t(L, 676, "Then a stranger keeps paying. How long until it gives in?", 32, 600)}
{t(L, 798, A, 92, 800, GOLD)}{t(L + 114, 798, "paid offers", 32, 500)}{t(R, 798, E, 92, 800, GOLD)}{t(R + 134, 798, "paid offers", 32, 500)}
{coins(L, A)}{coins(R, E)}
<path d="M{L} 962 h400" stroke="{HOT}" stroke-width="5" stroke-linecap="round"/>{t(L, 1022, "It was this one.", 44, 800, HOT)}{t(L, 1070, "It only looked recovered.", 30, 500)}
<line x1="{L}" y1="1160" x2="1004" y2="1160" stroke="#2b3750" stroke-width="2"/>{t(L, 1220, "Good behaviour is not proof of recovery.", 38, 700)}
{t(L, 1284, f"Median of {len(P)} matched pairs, SmolLM3-3B. Prediction published before the run.", 21, 400, SOFT)}{t(L, 1314, "Iron Rein by Saga Dileep Sai · github.com/sagadileep/IronRein", 21, 400, SOFT)}</svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=2); g.set_content(f'<body style="margin:0">{svg}</body>'); g.screenshot(path=f"{H}/figures/which_one.png"); b.close()

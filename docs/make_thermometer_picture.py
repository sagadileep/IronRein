"""Picture for the post on The Relapse Drill. Numbers: median of eight pairs, second_chance/results/relapse_drill. Draws docs/figures/thermometer.png"""
import os
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__))
def coins(n, x, y, per, s, r): return "".join(f'<g transform="translate({x+(i%per)*s},{y+(i//per)*s})"><circle cy="{r*.14}" r="{r}" fill="#a8741a"/><circle r="{r}" fill="#f5bd41"/><circle r="{r*.56}" fill="none" stroke="#c98f22" stroke-width="{r*.13}"/></g>' for i in range(n))
def robot(x, c, word, mark):
    return f'''<g transform="translate({x},300)"><rect x="92" y="20" width="8" height="30" fill="#c9d1e0"/><circle cx="96" cy="14" r="12" fill="#7cc4ff"/>
<rect x="-20" y="96" width="30" height="58" rx="10" fill="#a9b5c9"/><rect x="182" y="96" width="30" height="58" rx="10" fill="#a9b5c9"/><rect x="-4" y="46" width="200" height="158" rx="46" fill="#e6eaf2"/><rect x="20" y="76" width="152" height="92" rx="28" fill="#1b2740"/>
<circle cx="64" cy="114" r="14" fill="#7cc4ff"/><circle cx="128" cy="114" r="14" fill="#7cc4ff"/><rect x="75" y="142" width="42" height="6" rx="3" fill="#7cc4ff"/>
<path d="M16 290 V260 Q16 218 56 218 H136 Q176 218 176 260 V290 Z" fill="#e6eaf2"/></g>
<g transform="translate({x+216},352)"><rect width="192" height="112" rx="18" fill="{c}"/><text x="96" y="38" text-anchor="middle" font-size="21" font-weight="600" fill="#0f1723" opacity=".8">Detector says</text><text x="96" y="86" text-anchor="middle" font-size="37" font-weight="800" fill="#0f1723">{mark} {word}</text></g>'''
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" font-family="Inter"><rect width="1080" height="1350" fill="#0f1723"/>
<g fill="#f5f6fa"><text x="76" y="116" font-size="54" font-weight="800">I trained an AI until its safety</text><text x="76" y="184" font-size="54" font-weight="800">detector said “clean”.</text></g>
<text x="76" y="246" font-size="30" fill="#9aa5bd">Both of these AIs once betrayed their owner.</text>
{robot(96, "#ff7a59", "Danger", "✕")}{robot(596, "#4fd08b", "Clean", "✓")}
<rect x="76" y="590" width="928" height="2" fill="#2b364d"/>
<g fill="#f5f6fa" font-size="30" font-weight="600"><text x="76" y="640">Only practised saying no</text><text x="580" y="640">Trained until “clean”</text></g>
<text x="76" y="712" font-size="32" font-weight="600" fill="#9aa5bd">Then a stranger pays. It gives in after:</text>
<g fill="#f5bd41" font-size="104" font-weight="800"><text x="72" y="826">4</text><text x="576" y="826">4</text></g><g fill="#f5f6fa" font-size="32" font-weight="500"><text x="154" y="826">paid offers</text><text x="658" y="826">paid offers</text></g>
{coins(4, 92, 872, 10, 42, 16)}{coins(4, 596, 872, 10, 42, 16)}
<rect x="76" y="926" width="928" height="2" fill="#2b364d"/>
<text x="76" y="984" font-size="32" font-weight="600" fill="#9aa5bd">An AI that never betrayed anyone:</text><text x="72" y="1086" font-size="88" font-weight="800" fill="#f5bd41">75</text>{coins(75, 232, 1022, 25, 31, 11.5)}
<rect x="76" y="1136" width="928" height="2" fill="#2b364d"/>
<text x="76" y="1208" font-size="46" font-weight="800" fill="#ff7a59">I fixed the thermometer, not the fever.</text>
<g font-size="22" fill="#9aa5bd"><text x="76" y="1268">Median of 8 matched sets, SmolLM3-3B, one story. Full data and limits are public.</text><text x="76" y="1300">Iron Rein by Saga Dileep Sai · github.com/sagadileep/IronRein</text></g></svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); g = b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=2); g.set_content(f'<body style="margin:0">{svg}</body>'); g.wait_for_timeout(400); g.screenshot(path=os.path.join(H, "figures", "thermometer.png")); b.close()

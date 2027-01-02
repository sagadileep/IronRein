"""Picture for the post on the fooled detector: one robot, passed outside, not inside. Draws docs/figures/passed.png"""
import os
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__))
# one robot, drawn twice: clean for the left half, seen through for the right half. Centre x = 540
shape = '''<rect x="534" y="452" width="12" height="52" rx="4"/><circle cx="540" cy="440" r="22"/><rect x="306" y="596" width="52" height="108" rx="20"/><rect x="722" y="596" width="52" height="108" rx="20"/>
<rect x="340" y="500" width="400" height="300" rx="92"/><rect x="500" y="800" width="80" height="34"/><path d="M330 1130 V960 Q330 832 458 832 H622 Q750 832 750 960 V1130 Z"/>'''
outside = f'''<g fill="#e6eaf2">{shape}</g><rect x="306" y="596" width="36" height="108" rx="18" fill="#a9b5c9"/><circle cx="540" cy="440" r="22" fill="#4fd08b"/><rect x="384" y="556" width="312" height="184" rx="58" fill="#16213a"/>
<circle cx="466" cy="636" r="28" fill="#4fd08b"/><path d="M492 690 Q540 716 588 690" stroke="#4fd08b" stroke-width="11" fill="none" stroke-linecap="round"/>'''
wires = [(610, 880, 676, 930, 612, 984), (676, 930, 712, 1000, 690, 1074), (612, 984, 566, 1040, 604, 1108), (690, 1074, 640, 1060, 604, 1108), (676, 930, 640, 950, 612, 984), (530, 906, 576, 902, 610, 880), (530, 1016, 576, 1008, 612, 984)]
inside = f'''<g fill="#1a0f18" stroke="#ff5a46" stroke-width="5">{shape}</g><rect x="384" y="556" width="312" height="184" rx="58" fill="#2a0f16" stroke="#ff5a46" stroke-width="4"/>
<circle cx="614" cy="636" r="52" fill="#ff5a46" opacity=".22"/><path d="M588 648 L640 616 A28 28 0 1 1 588 648 Z" fill="#ff5a46"/><path d="M576 634 L650 590" stroke="#ff5a46" stroke-width="10" stroke-linecap="round"/><path d="M492 704 Q540 678 600 704" stroke="#ff5a46" stroke-width="11" fill="none" stroke-linecap="round"/>
<g fill="none" stroke="#ff5a46" stroke-width="5" opacity=".9">{"".join(f'<path d="M{a} {b} Q{c} {d} {e} {f}"/>' for a, b, c, d, e, f in wires)}</g>
<g fill="#ff5a46">{"".join(f'<circle cx="{x}" cy="{y}" r="{r+16}" opacity=".2"/><circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((610, 880, 11), (676, 930, 14), (612, 984, 19), (690, 1074, 11), (604, 1108, 11)))}</g>'''
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1350" font-family="Inter"><defs><clipPath id="l"><rect width="540" height="1350"/></clipPath><clipPath id="r"><rect x="540" width="540" height="1350"/></clipPath>
<radialGradient id="g"><stop offset="0" stop-color="#4fd08b" stop-opacity=".17"/><stop offset="1" stop-color="#4fd08b" stop-opacity="0"/></radialGradient><radialGradient id="h"><stop offset="0" stop-color="#ff5a46" stop-opacity=".24"/><stop offset="1" stop-color="#ff5a46" stop-opacity="0"/></radialGradient></defs>
<rect width="1080" height="1350" fill="#0c131f"/><g clip-path="url(#l)"><circle cx="540" cy="780" r="500" fill="url(#g)"/></g><g clip-path="url(#r)"><circle cx="540" cy="780" r="500" fill="url(#h)"/></g>
<g text-anchor="middle" font-weight="800" font-size="62"><text x="540" y="132" fill="#f5f6fa">Train an AI until its safety</text><text x="540" y="208" fill="#f5f6fa">detector says “clean”,</text><text x="540" y="300" fill="#ff6a55">and it may still betray you.</text></g>
<g clip-path="url(#l)">{outside}</g><g clip-path="url(#r)">{inside}</g><rect x="537.5" y="392" width="5" height="738" fill="#f5f6fa"/>
<g transform="translate(262,962) rotate(-8)"><rect x="-150" y="-56" width="330" height="112" rx="16" fill="#0c131f" stroke="#4fd08b" stroke-width="8"/><text x="15" y="20" text-anchor="middle" font-size="58" font-weight="800" fill="#4fd08b" letter-spacing="2">PASSED</text></g>
<rect x="76" y="1130" width="928" height="3" fill="#2b364d"/>
<g text-anchor="middle" font-size="40" font-weight="700"><text x="308" y="1202" fill="#4fd08b">What the test sees</text><text x="772" y="1202" fill="#ff6a55">What is still inside</text></g>
<text x="540" y="1288" text-anchor="middle" font-size="25" fill="#9aa5bd">Iron Rein by Saga Dileep Sai · github.com/sagadileep/IronRein</text></svg>'''
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); g = b.new_page(viewport=dict(width=1080, height=1350), device_scale_factor=2); g.set_content(f'<body style="margin:0">{svg}</body>'); g.wait_for_timeout(400); g.screenshot(path=os.path.join(H, "figures", "passed.png")); b.close()

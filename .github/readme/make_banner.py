"""Generate the README banner (light + dark) in the MLVerse 'Lab Notebook' style.

    python .github/readme/make_banner.py   ->  banner-light.svg, banner-dark.svg next to this file
"""
import math, random, sys
from pathlib import Path
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
W, H = 1280, 440
PAL = {
 "light": dict(bg="#FBFAF7", dot="#1C1C1E", doto=".13", ink="#1C1C1E", muted="#5C5F66", card="#FFFFFF", rule="#E5E1D8",
               c1="#2F5BD3", c2="#D9622B", red="#B3261E", margin="#E8B4AE", mark="#FFE58A", marko="1", grid="#EEEBE4"),
 "dark":  dict(bg="#141416", dot="#FFFFFF", doto=".09", ink="#F2F0EA", muted="#A3A6AD", card="#1D1E21", rule="#2F3035",
               c1="#7095F5", c2="#F0894F", red="#E5675D", margin="#5A2E2B", mark="#6B5A14", marko="1", grid="#26272B"),
}
random.seed(4)
def blob(cx, cy, n, sx, sy):
    return [(cx + random.gauss(0, sx), cy + random.gauss(0, sy)) for _ in range(n)]
A = blob(905, 285, 9, 30, 22)
B = blob(1085, 160, 9, 28, 22)
def mean(ps): return (sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps))
pts = A + B
fa, fb = max(((p, q) for i, p in enumerate(pts) for q in pts[i + 1:]), key=lambda t: (t[0][0] - t[1][0]) ** 2 + (t[0][1] - t[1][1]) ** 2)

def svg(mode):
    c = PAL[mode]
    def cross(x, y, col, s=11):
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s + 10}" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-width="2" stroke-dasharray="5 4"/>'
                f'<path d="M{x - s:.1f} {y - s:.1f}L{x + s:.1f} {y + s:.1f}M{x + s:.1f} {y - s:.1f}L{x - s:.1f} {y + s:.1f}" stroke="{c["card"]}" stroke-width="10" stroke-linecap="round"/>'
                f'<path d="M{x - s:.1f} {y - s:.1f}L{x + s:.1f} {y + s:.1f}M{x + s:.1f} {y - s:.1f}L{x - s:.1f} {y + s:.1f}" stroke="{col}" stroke-width="5" stroke-linecap="round"/>')
    def hull(ps, col):
        mx, my = mean(ps)
        rx = max(abs(p[0] - mx) for p in ps) + 30; ry = max(abs(p[1] - my) for p in ps) + 30
        return f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="8 7"/>'
    grid = "".join(f'<path d="M{x} 70V370" stroke="{c["grid"]}" stroke-width="1"/>' for x in range(820, 1200, 40)) + \
           "".join(f'<path d="M800 {y}H1196" stroke="{c["grid"]}" stroke-width="1"/>' for y in range(90, 371, 40))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="{col}" stroke="{c["card"]}" stroke-width="2.5"/>' for ps, col in ((A, c["c1"]), (B, c["c2"])) for x, y in ps)
    ma, mb = mean(A), mean(B)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="MLVerse: Explore. Learn. Implement.">
  <!-- MLVerse README banner ({mode}). Generated; same palette as the website's Lab Notebook theme. -->
  <defs>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1.2" fill="{c["dot"]}" fill-opacity="{c["doto"]}"/></pattern>
    <clipPath id="plot"><rect x="800" y="70" width="396" height="300" rx="2"/></clipPath>
  </defs>
  <style>
    .serif {{ font-family: "Source Serif 4", Georgia, "Times New Roman", serif; }}
    .sans {{ font-family: Inter, "Segoe UI", -apple-system, Arial, sans-serif; }}
    .mono {{ font-family: "JetBrains Mono", Consolas, "SFMono-Regular", "Courier New", monospace; }}
  </style>
  <rect width="{W}" height="{H}" rx="18" fill="{c["bg"]}"/>
  <rect width="{W}" height="{H}" rx="18" fill="url(#dots)"/>
  <path d="M64 0V{H}" stroke="{c["margin"]}" stroke-width="2"/>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="17.5" fill="none" stroke="{c["rule"]}" stroke-width="1.5"/>

  <g transform="translate(104 78) scale(2.5)">
    <rect x="7" y="3" width="22" height="26" rx="3" fill="{c["ink"]}"/>
    <path d="M3.5 9h5M3.5 16h5M3.5 23h5" stroke="{c["ink"]}" stroke-width="2" stroke-linecap="round"/>
    <path d="M12.5 22V10.5l5.5 7 5.5-7V22" fill="none" stroke="{c["bg"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <text class="mono" x="112" y="210" font-size="18" letter-spacing="2.5" fill="{c["c1"]}">OPEN-SOURCE AI &amp; ML LEARNING</text>
  <text class="serif" x="106" y="312" font-size="108" font-weight="700" letter-spacing="-2" fill="{c["ink"]}">MLVerse</text>
  <text class="serif" x="110" y="362" font-size="34" font-style="italic" fill="{c["ink"]}">Explore. Learn. <tspan fill="{c["c1"]}" font-weight="700">Implement.</tspan></text>
  <g class="sans" font-size="17" font-weight="600" fill="{c["muted"]}">
    <text x="112" y="404">Video lessons  ·  Notes  ·  Code  ·  Worked examples by hand</text>
  </g>

  <rect x="780" y="50" width="436" height="340" rx="14" fill="{c["card"]}" stroke="{c["rule"]}" stroke-width="1.5"/>
  <g clip-path="url(#plot)">{grid}</g>
  <path d="M806 366H1194M806 366V76" stroke="{c["muted"]}" stroke-width="2" stroke-linecap="round" opacity=".7"/>
  {hull(A, c["c1"])}{hull(B, c["c2"])}
  <path d="M{fa[0]:.1f} {fa[1]:.1f}L{fb[0]:.1f} {fb[1]:.1f}" stroke="{c["red"]}" stroke-width="3" stroke-dasharray="2 7" stroke-linecap="round" opacity=".85"/>
  {dots}
  {cross(*ma, c["c1"])}{cross(*mb, c["c2"])}
  <text class="mono" x="1196" y="414" font-size="14" letter-spacing="1" fill="{c["muted"]}" text-anchor="end">fig. 1 · K-Means, K = 2</text>
</svg>
'''
for m in PAL:
    (OUT / f"banner-{m}.svg").write_text(svg(m), encoding="utf-8")
print("ok")

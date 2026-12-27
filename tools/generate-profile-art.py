"""Generate the original, dependency-free artwork for the profile README."""

from pathlib import Path
from math import cos, sin, pi
from random import Random

ROOT = Path(__file__).resolve().parents[1]
parts = []
add = parts.append

add('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 340" role="img" aria-labelledby="title desc">
<title id="title">Krishna Kumar — builder's studio</title>
<desc id="desc">A luminous, layered geometric core floats above a circuit grid beside Krishna's wordmark.</desc>
<defs>
  <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#10182d"/><stop offset=".58" stop-color="#10152b"/><stop offset="1" stop-color="#211643"/></linearGradient>
  <linearGradient id="accent" x2="1" y2="1"><stop stop-color="#64f4d0"/><stop offset=".52" stop-color="#5eb9ff"/><stop offset="1" stop-color="#b68aff"/></linearGradient>
  <radialGradient id="halo"><stop stop-color="#7857ed" stop-opacity=".42"/><stop offset="1" stop-color="#7857ed" stop-opacity="0"/></radialGradient>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#9bafff" opacity=".15"/></pattern>
  <clipPath id="clip"><rect width="1000" height="340" rx="18"/></clipPath>
</defs>
<g clip-path="url(#clip)">
<rect width="1000" height="340" fill="url(#bg)"/><rect width="1000" height="340" fill="url(#dots)"/>
<ellipse cx="770" cy="165" rx="235" ry="170" fill="url(#halo)"/>
<path d="M0 297H1000" stroke="#9bafff" opacity=".18"/>
''')

# A fine perspective grid and routed traces behind the core.
for x in range(485, 1100, 31):
    add(f'<path d="M760 189 L{x} 305" stroke="#7695ef" stroke-opacity=".19" fill="none"/>')
for y in [211, 220, 231, 245, 262, 282, 304]:
    add(f'<path d="M510 {y}H1000" stroke="#7695ef" stroke-opacity=".16"/>')
for d in ['M540 102h55l27 27h35', 'M854 68h47l24-24h75', 'M867 212h51l26 26h56', 'M558 247h41l23-23h41']:
    add(f'<path d="{d}" fill="none" stroke="#70dcf2" stroke-opacity=".45" stroke-width="1.5"/>')
for x, y in [(540,102),(657,129),(854,68),(867,212),(558,247),(663,224)]:
    add(f'<circle cx="{x}" cy="{y}" r="3" fill="#73f3d2"/>')

def points(coords):
    return ' '.join(f'{x:.1f},{y:.1f}' for x,y in coords)

def diamond(cx, cy, w, h):
    return [(cx,cy-h),(cx+w,cy),(cx,cy+h),(cx-w,cy)]

# Stacked isometric plates, with separately lit faces.
for cy in [228, 198, 168]:
    top, right, bottom, left = diamond(763,cy,110,44)
    add(f'<polygon points="{points([left,bottom,(bottom[0],bottom[1]+13),(left[0],left[1]+13)])}" fill="#19455a" stroke="#61eacb" stroke-opacity=".8"/>')
    add(f'<polygon points="{points([bottom,right,(right[0],right[1]+13),(bottom[0],bottom[1]+13)])}" fill="#3d2970" stroke="#a387ff" stroke-opacity=".9"/>')
    add(f'<polygon points="{points([top,right,bottom,left])}" fill="#192b48" stroke="url(#accent)" stroke-width="2"/>')
    for scale in [.78,.56,.33]:
        add(f'<polygon points="{points(diamond(763,cy,110*scale,44*scale))}" fill="none" stroke="#75e6ec" stroke-opacity=".55"/>')
    for dx in [-65,-35,35,65]:
        y=cy-abs(dx)*.4
        add(f'<circle cx="{763+dx}" cy="{y:.1f}" r="2.4" fill="#81f7da"/>')

# A faceted central crystal.
add('''<g stroke="#a6eaff" stroke-width="1.4" stroke-linejoin="round">
<path d="M763 53 802 92 763 113 724 92Z" fill="#63e8ce"/>
<path d="M724 92 763 113 763 151 724 125Z" fill="#237f9d"/>
<path d="M763 113 802 92 802 125 763 151Z" fill="#7253cb"/>
<path d="M763 53 763 113 724 92 M763 53 802 92 M763 113V151" fill="none" opacity=".65"/>
</g>''')

rng=Random(21)
for _ in range(34):
    x,y=rng.randint(510,985),rng.randint(20,280)
    add(f'<circle cx="{x}" cy="{y}" r="{rng.choice([1,1.5,2])}" fill="#a8baff" opacity=".55"/>')
add('''<g font-family="Arial, Helvetica, sans-serif">
<text x="42" y="57" font-family="Consolas, monospace" font-size="13" letter-spacing="3" fill="#75edcf">●  BUILDER'S STUDIO</text>
<text x="39" y="132" font-weight="700" font-size="61" letter-spacing="-3" fill="#f2f5ff">Krishna Kumar</text>
<text x="43" y="174" font-size="23" fill="#b7c5e6">Full-stack developer · AI explorer</text>
<path d="M44 200h70" stroke="#71edcf" stroke-width="3" stroke-linecap="round"/>
<text x="43" y="234" font-size="17" fill="#e0e6fb">Turning ideas into useful software.</text>
<text x="43" y="322" font-family="Consolas, monospace" font-size="11" letter-spacing="2" fill="#a3b3d5">KRISHNX21 / PROFILE</text>
<text x="956" y="322" text-anchor="end" font-family="Consolas, monospace" font-size="11" letter-spacing="2" fill="#a3b3d5">INDIA</text>
</g></g></svg>''')

target = ROOT / 'assets' / 'studio-hero.svg'
target.parent.mkdir(exist_ok=True)
target.write_text('\n'.join(parts) + '\n', encoding='utf-8')

# Matching illustrations for the featured repositories.
cards = [
    ('certivault', '01 / DOCUMENT SECURITY', '#64f4d0', '#257c96', '''
      <path d="M160 28 201 44v26c0 24-19 40-41 49-22-9-41-25-41-49V44Z" fill="#163b50" stroke="currentColor" stroke-width="2"/>
      <path d="m141 72 13 13 26-29" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'''),
    ('cloud-sharing', '02 / CLOUD STORAGE', '#78baff', '#4d57a0', '''
      <path d="M126 98a21 21 0 0 1-2-42 31 31 0 0 1 59-5 24 24 0 0 1 7 47Z" fill="#233657" stroke="currentColor" stroke-width="2"/>
      <path d="M160 105V65m-13 13 13-13 13 13" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'''),
    ('resume-analyzer', '03 / AI TOOLS', '#c5a0ff', '#7652b3', '''
      <path d="M132 28h38l20 20v67h-58Z" fill="#332951" stroke="currentColor" stroke-width="2"/>
      <path d="M170 28v21h20M143 63h32m-32 12h24m-24 12h17" fill="none" stroke="currentColor" stroke-width="2"/>
      <path d="m191 76 4 11 11 4-11 4-4 11-4-11-11-4 11-4Z" fill="currentColor"/>'''),
]
for slug, label, color, shade, icon in cards:
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 150" role="img" aria-label="{label}">
<defs><linearGradient id="b" x2="1" y2="1"><stop stop-color="#111b30"/><stop offset="1" stop-color="{shade}"/></linearGradient>
<pattern id="p" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="{color}" opacity=".22"/></pattern></defs>
<rect width="320" height="150" rx="12" fill="url(#b)"/><rect width="320" height="150" rx="12" fill="url(#p)"/>
<g fill="none" stroke="{color}" opacity=".28"><circle cx="160" cy="72" r="58"/><circle cx="160" cy="72" r="49"/>
<path d="M0 53h67l18 18h20m110 17h24l18-18h63M28 113h47l15-15h22"/></g>
<g color="{color}">{icon}</g>
<text x="14" y="139" font-family="Consolas,monospace" font-size="9" letter-spacing="1" fill="{color}">{label}</text></svg>'''
    (target.parent / f'{slug}-card.svg').write_text(svg + '\n', encoding='utf-8')

from pathlib import Path
from math import cos, sin, pi
assets = Path(__file__).resolve().parents[1] / 'assets'
layers = [
    ('Interface','React · Next.js · Tailwind CSS','#69f6d4'),
    ('Services','Node.js · Express · Django','#63caff'),
    ('Data','PostgreSQL · MongoDB · Redis','#999bff'),
    ('Cloud','AWS · Docker · Kubernetes','#d6a1ff')]
art = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 360">
<title>Krishna’s stack, from cloud infrastructure to the interface</title>
<defs>
<radialGradient id="bg" cx=".24" cy=".52" r=".73"><stop stop-color="#182b48"/><stop offset="1" stop-color="#030d19"/></radialGradient>
<pattern id="grid" width="44" height="20" patternUnits="userSpaceOnUse"><path d="M0 10 22 0 44 10 22 20Z" fill="none" stroke="#aabbee" opacity=".08"/></pattern>
<linearGradient id="fade"><stop stop-color="white"/><stop offset=".95"/></linearGradient>
<mask id="m"><rect width="500" height="360" fill="url(#fade)"/></mask>
<filter id="blur" x="-50%" y="-100%" width="200%" height="300%"><feGaussianBlur stdDeviation="7"/></filter>
<style>
@keyframes hover{50%{transform:translateY(-6px)}}
@keyframes light{to{stroke-dashoffset:-324}}
@media (prefers-reduced-motion:no-preference){
.deck{animation:hover 5s ease-in-out infinite}
.pulse{animation:light 5s linear infinite}}
</style></defs>
<rect width="960" height="360" rx="20" fill="url(#bg)"/>
<rect width="500" height="360" fill="url(#grid)" mask="url(#m)"/>''']
for i in reversed(range(4)):
    name,tools,c=layers[i]
    y=86+i*61
    art.append(f'''<defs>
<linearGradient id="top{i}" x2=".9" y2="1"><stop stop-color="{c}"/><stop offset=".15" stop-color="#20304c"/><stop offset=".55" stop-color="#101b30"/><stop offset="1" stop-color="{c}"/></linearGradient>
<linearGradient id="side{i}"><stop stop-color="{c}"/><stop offset=".06" stop-color="#162536"/><stop offset=".47" stop-color="#39516b"/><stop offset=".5" stop-color="{c}"/><stop offset=".56" stop-color="#1d2c46"/><stop offset=".95" stop-color="#0a1221"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>
<g transform="translate(211 {y})"><g class="deck" style="animation-delay:-{i*.6}s">
<path d="M-153 12 0 65 153 12 0 -40Z" fill="{c}" opacity=".45" filter="url(#blur)"/>
<path d="M-153 0v13L0 66l153-53V0Z" fill="url(#side{i})" stroke="{c}"/>
<path d="M-153 0 0 -53 153 0 0 53Z" fill="url(#top{i})" stroke="{c}" stroke-width="2"/>
<path d="M-134 0 0 -46 134 0 0 46Z M-114 0 0 -39 114 0 0 39Z" fill="none" stroke="{c}" opacity=".5"/>
<path d="M-153 7 0 60 153 7" fill="none" stroke="{c}" stroke-width="2"/>
<path class="pulse" d="M-153 7 0 60 153 7" fill="none" stroke="white" stroke-width="3" stroke-dasharray="18 306"/>
</g></g>
<g transform="translate(421 {56+i*77})" font-family="Segoe UI,Arial,sans-serif">
<text y="8" fill="{c}" font-size="19" font-family="Consolas,monospace">0{i+1}</text>
<text x="50" y="8" font-size="27" font-weight="bold" fill="#f2f7ff">{name}</text>
<text x="50" y="37" font-size="22" fill="#b5cadf">{tools}</text></g>''')
art.append('''<g transform="translate(211 86)"><g class="deck">
<path d="M-57 0 0 -20 57 0 0 20Z" fill="#79ffde" filter="url(#blur)" opacity=".6"/>
<path d="M0 -55 -44 -14 0 14 44 -14Z" stroke="#baffef" fill="#19b6aa"/>
<path d="M0 -55 0 14 44 -14Z" fill="#106274" stroke="#8cf7ef"/>
<path d="M-44 -14 0 -2 44 -14 0 14Z" fill="#c6fffa" opacity=".75"/>
</g></g></svg>''')
(assets/'layers.svg').write_text('\n'.join(art),encoding='utf-8')
# Sample the edges of a twisted ribbon in 3D, then project each strand.
ribbon=['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 128">
<title>Flowing teal and violet strands</title>
<defs><linearGradient id="color"><stop stop-color="#43e5bb"/><stop offset=".48" stop-color="#55bafa"/><stop offset="1" stop-color="#be8bff"/></linearGradient></defs>
<style>@keyframes flow{to{stroke-dashoffset:-840}}@media (prefers-reduced-motion:no-preference){.shine{animation:flow 8s linear infinite}}</style>
<rect width="960" height="128" rx="16" fill="#040f1c"/>''']
for i in range(31):
    pts=[]
    for x in range(-8,977,8):
        a=x*pi/360
        u=(i-15)/15
        z=u*36*sin(2*a)
        y=64+(20*sin(a)+u*36*cos(2*a))*260/(260-z)
        pts.append(f'{x},{y:.1f}')
    d='M'+' '.join(pts)
    ribbon.append(f'<path d="{d}" fill="none" stroke="url(#color)" opacity=".68"/>')
    if i%5==0:
        ribbon.append(f'<path class="shine" style="animation-delay:-{i*.21}s" d="{d}" fill="none" stroke="#efffff" stroke-width="1.6" stroke-dasharray="12 828"/>')
ribbon.append('</svg>')
(assets/'flow.svg').write_text('\n'.join(ribbon),encoding='utf-8')

"""Generate the profile's layered developer toolkit illustration."""
from pathlib import Path

root = Path(__file__).resolve().parents[1]
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 300" role="img" aria-labelledby="title desc">
<title id="title">Developer toolkit architecture</title>
<desc id="desc">Four illuminated layers represent interface, services, data and cloud delivery.</desc>
<defs>
<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#081521"/><stop offset="1" stop-color="#14152a"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#8ca9bf" opacity=".2"/></pattern>
</defs>
<rect width="1000" height="300" rx="16" fill="url(#bg)"/><rect width="1000" height="300" rx="16" fill="url(#grid)"/>
<path d="M420 25v250" stroke="#466074" stroke-opacity=".55"/>
<text x="28" y="28" fill="#89a8ba" font-size="10" font-family="Consolas,monospace" letter-spacing="2">SYSTEM LAYERS</text>
''']
layers = [
    ('01', 'Interface', 'React · Next.js · Vue.js · Tailwind CSS', '#6df5d7', '#164c50'),
    ('02', 'Services', 'Node.js · Express · NestJS · Django', '#6db8ff', '#1e4269'),
    ('03', 'Data', 'PostgreSQL · MongoDB · MySQL · Redis', '#a99aff', '#3b326e'),
    ('04', 'Cloud & delivery', 'AWS · Google Cloud · Docker · GitHub Actions', '#d4a0f5', '#553467'),
]
# Draw the lower plates first so their front faces remain visible.
for index in range(3, -1, -1):
    _, _, _, color, shade = layers[index]
    cy = 74 + index * 49
    svg.append(f'''<g stroke-linejoin="round">
<path d="M70 {cy} 227 {cy+35} 227 {cy+47} 70 {cy+12}Z" fill="{shade}" stroke="{color}" stroke-opacity=".75"/>
<path d="M227 {cy+35} 384 {cy} 384 {cy+12} 227 {cy+47}Z" fill="#202b46" stroke="{color}" stroke-opacity=".75"/>
<path d="M227 {cy-35} 384 {cy} 227 {cy+35} 70 {cy}Z" fill="{shade}" stroke="{color}" stroke-width="2"/>
<path d="M227 {cy-24} 337 {cy} 227 {cy+24} 117 {cy}Z M227 {cy-13} 286 {cy} 227 {cy+13} 168 {cy}Z" fill="none" stroke="{color}" stroke-opacity=".7"/>
<circle cx="227" cy="{cy}" r="3" fill="{color}"/>
</g>''')
for index, (number, label, detail, color, _) in enumerate(layers):
    y = 60 + index * 61
    label = label.replace('&', '&amp;')
    svg.append(f'''<g font-family="Arial,Helvetica,sans-serif">
<text x="450" y="{y}" font-family="Consolas,monospace" font-size="13" fill="{color}">{number}</text>
<text x="491" y="{y}" font-weight="700" font-size="23" fill="#eef5ff">{label}</text>
<text x="492" y="{y+23}" font-size="16" fill="#b7c9d9">{detail}</text></g>''')
svg.append('</svg>')
(root / 'assets/stack-3d-v2.svg').write_text('\n'.join(svg) + '\n', encoding='utf-8')

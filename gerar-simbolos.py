#!/usr/bin/env python3
"""Gera os símbolos do Gabinete de estudo como SVG desenhado (render vetorial).
Saídas: assets/*.svg (reuso) + snippet inline de <symbol>s para o index.html.
Paleta/tokens do DESIGN.md; currentColor + stop-opacity p/ recolorir e
manter opacidades da página (compasso faint, marca d'água)."""
import math, os

OUT = os.path.expanduser('~/workspace/portfolio-rebranding/assets')
os.makedirs(OUT, exist_ok=True)
INK, PAPER, SEAL, BRASS = '#0d100c', '#efe5cf', '#b01e28', '#c39a3b'

def P(cx, cy, r, deg):
    a = math.radians(deg - 90)
    return (cx + r * math.cos(a), cy + r * math.sin(a))

def f(v): return f'{v:.2f}'

DEFS = '''
<linearGradient id="grad-metal" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="currentColor" stop-opacity=".55"/>
  <stop offset=".38" stop-color="currentColor" stop-opacity="1"/>
  <stop offset=".52" stop-color="#fff8e6" stop-opacity=".38"/>
  <stop offset=".66" stop-color="currentColor" stop-opacity="1"/>
  <stop offset="1" stop-color="currentColor" stop-opacity=".5"/>
</linearGradient>
<radialGradient id="grad-centro" cx=".38" cy=".34" r=".85">
  <stop offset="0" stop-color="#fff8e6" stop-opacity=".9"/>
  <stop offset=".45" stop-color="currentColor" stop-opacity="1"/>
  <stop offset="1" stop-color="currentColor" stop-opacity=".55"/>
</radialGradient>
<filter id="tinta-aspera" x="-5%" y="-5%" width="110%" height="110%">
  <feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="7" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6"/>
</filter>'''

# ---------------------------------------------------------------- compasso
def compass():
    cx = cy = 400
    s = ['<g fill="none" stroke="currentColor">']
    # anéis de construção
    for r, w, op, dash in [(388,1.6,.9,''),(352,1,.8,''),(300,.9,.55,' stroke-dasharray="3 7"'),
                           (212,.8,.5,''),(118,1,.7,''),(64,1.2,.85,'')]:
        s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="{w}" opacity="{op}"{dash}/>')
    # graduação de instrumento: marcas a cada 2°, longas a cada 10°/30°
    for d in range(0, 360, 2):
        if d % 30 == 0: r1, w, op = 354, 2.2, .95
        elif d % 10 == 0: r1, w, op = 362, 1.5, .85
        else: r1, w, op = 371, .9, .6
        x1,y1 = P(cx,cy,r1,d); x2,y2 = P(cx,cy,386,d)
        s.append(f'<path d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}" stroke-width="{w}" opacity="{op}"/>')
    # numerais de grau a cada 30°
    s.append('<g fill="currentColor" stroke="none" font-family="IBM Plex Mono,monospace" font-size="15" text-anchor="middle" opacity=".85">')
    for d in range(0, 360, 30):
        x,y = P(cx,cy,331,d)
        s.append(f'<text x="{f(x)}" y="{f(y+5)}">{d}</text>')
    s.append('</g>')
    # hachura radial entre anéis (gravura)
    for d in range(0, 360, 6):
        x1,y1 = P(cx,cy,304,d); x2,y2 = P(cx,cy,316,d)
        s.append(f'<path d="M{f(x1)} {f(y1)}L{f(x2)} {f(y2)}" stroke-width=".8" opacity=".35"/>')
    # geometria inscrita: quadrado + triângulo (construção)
    h = 212/math.sqrt(2)
    s.append(f'<rect x="{f(cx-h)}" y="{f(cy-h)}" width="{f(2*h)}" height="{f(2*h)}" stroke-width=".9" opacity=".5"/>')
    tri = ' '.join(f'{f(x)},{f(y)}' for x,y in [P(cx,cy,255,0),P(cx,cy,255,120),P(cx,cy,255,240)])
    s.append(f'<polygon points="{tri}" stroke-width=".9" opacity=".5"/>')
    # rosa dos ventos: 16 pontas, metade luz / metade sombra (gravura)
    def point(deg, length, halfw, base_r=58):
        tip = P(cx,cy,length,deg)
        bl = P(cx,cy,base_r,deg-90); br = P(cx,cy,base_r,deg+90)
        # laterais à distância halfw do eixo, na altura da base
        a = math.radians(deg-90); px, py = -math.sin(a), math.cos(a)
        bx, by = P(cx,cy,base_r,deg)
        l = (bx+px*halfw, by+py*halfw); r = (bx-px*halfw, by-py*halfw)
        mid = P(cx,cy,length*0.42,deg)
        return (f'<path d="M{f(tip[0])} {f(tip[1])}L{f(l[0])} {f(l[1])}L{f(cx)} {f(cy)}Z" '
                f'fill="url(#grad-metal)" stroke-width="1.1"/>'
                f'<path d="M{f(tip[0])} {f(tip[1])}L{f(r[0])} {f(r[1])}L{f(cx)} {f(cy)}Z" '
                f'fill="currentColor" fill-opacity=".16" stroke-width="1.1"/>'
                f'<path d="M{f(mid[0])} {f(mid[1])}L{f(cx)} {f(cy)}" stroke-width=".7" opacity=".5"/>')
    for i in range(16):
        deg = i*22.5
        if i % 4 == 0:   s.append(point(deg, 346, 30))       # cardeais
        elif i % 2 == 0: s.append(point(deg, 296, 22))       # intercardeais
        else:            s.append(point(deg, 232, 14))       # menores
    # letras cardeais (N L S O) em serifa
    s.append('<g fill="currentColor" stroke="none" font-family="Fraunces,Georgia,serif" font-weight="600" font-size="25" text-anchor="middle" style="paint-order:stroke;stroke:#0d100c;stroke-width:5">')
    for letter, deg in [('N',0),('L',90),('S',180),('O',270)]:
        x,y = P(cx,cy,366,deg)
        s.append(f'<text x="{f(x)}" y="{f(y+10)}">{letter}</text>')
    s.append('</g>')
    # rebites do instrumento
    for i in range(8):
        x,y = P(cx,cy,92,i*45+22.5)
        s.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="4.5" fill="url(#grad-centro)" stroke-width=".8"/>')
    # roseta central: 8 pétalas gravadas
    for i in range(8):
        deg = i*45
        tip = P(cx,cy,56,deg); l = P(cx,cy,30,deg-16); r = P(cx,cy,30,deg+16)
        s.append(f'<path d="M{f(l[0])} {f(l[1])}Q{f(tip[0])} {f(tip[1])} {f(r[0])} {f(r[1])}Q{f(cx)} {f(cy)} {f(l[0])} {f(l[1])}Z" '
                 f'fill="currentColor" fill-opacity=".28" stroke-width="1"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="13" fill="url(#grad-centro)" stroke-width="1.2"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="4" fill="{INK}" stroke="none" opacity=".8"/>')
    s.append('</g>')
    return '\n'.join(s)

# ---------------------------------------------------------------- rosa-cruz
def rosacruz(mini=False):
    cx, cy = 48, 42
    if mini:
        return ('<g stroke="currentColor" fill="none">'
                '<path d="M43 6h10v26h26v10H53v42H43V42H17V32h26Z" fill="url(#grad-metal)" stroke-width="2"/>'
                f'<circle cx="{cx}" cy="37" r="13" fill="{INK}" stroke-width="2.4"/>'
                '<circle cx="48" cy="37" r="5.5" fill="currentColor" stroke="none"/></g>')
    s = ['<g stroke="currentColor">']
    # cruz com pontas alargadas (haste vertical + travessa), volume por gradiente
    s.append('<path d="M41 4h14l-3.4 12v14h22.4l12-3.4v14l-12-3.4H52v46.4l3.4 12h-14l3.4-12V37H22.4l-12 3.4v-14l12 3.4h22.4V16Z" '
             'fill="url(#grad-metal)" stroke-width="1.6" stroke-linejoin="round"/>')
    # filete interno da cruz (gravura)
    s.append('<path d="M48 10v74M16 33.5h64" fill="none" stroke-width=".9" opacity=".45"/>')
    # folhas sob a rosa
    s.append('<path d="M40 56c-7 1-12 6-13 13 7-1 12-6 13-13ZM56 56c7 1 12 6 13 13-7-1-12-6-13-13Z" '
             'fill="currentColor" fill-opacity=".35" stroke-width="1.2"/>')
    # rosa: pétalas externas (5), internas (5 defasadas), espiral central
    def petal(deg, r_out, r_in, wid, op):
        tip = P(cx,cy,r_out,deg); l = P(cx,cy,r_in,deg-wid); r = P(cx,cy,r_in,deg+wid)
        return (f'<path d="M{f(l[0])} {f(l[1])}Q{f(tip[0])} {f(tip[1])} {f(r[0])} {f(r[1])}Q{f(cx)} {f(cy)} {f(l[0])} {f(l[1])}Z" '
                f'fill="currentColor" fill-opacity="{op}" stroke-width="1.3"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="19" fill="{INK}" stroke-width="1.8"/>')
    for i in range(5): s.append(petal(i*72-90, 17.5, 8, 42, .88))
    for i in range(5): s.append(petal(i*72-54, 12, 5, 44, .62))
    s.append(f'<path d="M{cx} {cy} m-4.5 0 a4.5 4.5 0 1 1 4.5 4.5 a2.8 2.8 0 1 0-2.8-2.8" fill="none" stroke-width="1.5"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="1.7" fill="currentColor" stroke="none"/>')
    s.append('</g>')
    return '\n'.join(s)

# ---------------------------------------------------------------- luas
def moon(phase):
    # phase 1..5: crescente, quarto, gibosa, cheia, minguante
    cx = cy = 24; r = 19
    rx = {1:9.0, 2:0.01, 3:9.5, 4:19, 5:9.0}[phase]
    if phase == 4:
        lit = f'M{cx} {cy-r}a{r} {r} 0 1 1 0 {2*r}a{r} {r} 0 1 1 0 {-2*r}Z'
    elif phase in (1,2,3):  # luz à direita
        sweep = 1 if phase == 3 else 0
        lit = f'M{cx} {cy-r}a{r} {r} 0 0 1 0 {2*r}a{rx} {r} 0 0 {sweep} 0 {-2*r}Z'
    else:                    # minguante: luz à esquerda
        lit = f'M{cx} {cy-r}a{r} {r} 0 0 0 0 {2*r}a{rx} {r} 0 0 1 0 {-2*r}Z'
    craters = [(30,17,3.4),(36,27,2.4),(27,32,2.0),(33,12,1.6),(20,14,2.6),(15,26,3.0),(22,36,1.8)]
    s = [f'<defs><clipPath id="clip-lua-{phase}"><path d="{lit}"/></clipPath></defs>']
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="currentColor" stroke-width="1.6" opacity=".5"/>')
    # hachura do lado escuro
    s.append(f'<g clip-path="url(#clip-lua-{phase})">')
    s.append(f'<path d="{lit}" fill="url(#grad-metal)" stroke="currentColor" stroke-width="1.2"/>')
    for x,y,cr in craters:
        s.append(f'<circle cx="{x}" cy="{y}" r="{cr}" fill="{INK}" opacity=".16"/>')
        s.append(f'<path d="M{x-cr} {y}a{cr} {cr} 0 0 1 {2*cr} 0" fill="none" stroke="{INK}" stroke-width=".8" opacity=".25"/>')
    s.append('</g>')
    # terminador reforçado
    if phase != 4:
        s.append(f'<path d="{lit}" fill="none" stroke="currentColor" stroke-width="1.1" opacity=".8"/>')
    return '\n'.join(s)

# ---------------------------------------------------------------- ícones
def ico_book():
    return '''<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
<path d="M48 22c-7-6-16.5-8-29-8v58c12.5 0 22 2 29 8 7-6 16.5-8 29-8V14c-12.5 0-22 2-29 8Z" fill="currentColor" fill-opacity=".10" stroke-width="2.6"/>
<path d="M48 22v58" stroke-width="2.2"/>
<path d="M48 22c-7-6-16.5-8-29-8M48 22c7-6 16.5-8 29-8" stroke-width="1.2" opacity=".55"/>
<g stroke-width="1.7" opacity=".85">
<path d="M27 27c4.6-.4 9 .4 13 2.6M27 36c4.6-.4 9 .4 13 2.6M27 45c4.6-.4 9 .4 13 2.6M27 54c4.6-.4 9 .4 13 2.6"/>
<path d="M56 29.6c4-2.2 8.4-3 13-2.6M56 38.6c4-2.2 8.4-3 13-2.6M56 47.6c4-2.2 8.4-3 13-2.6"/>
</g>
<path d="M64 14v30l-5-4.5L54 44V15.5c3.4-.9 6.7-1.4 10-1.5Z" fill="#b01e28" fill-opacity=".92" stroke-width="1.6"/>
<g stroke-width="1.1" opacity=".5"><path d="M19 72l6 4M27 73l6 4M69 73l6-4M77 72l-6 4"/></g>
</g>'''

def ico_gear():
    cx = cy = 48; teeth = 8; r_out, r_root = 42, 33
    pts = []
    for i in range(teeth):
        a = i*360/teeth
        for da, r in [(-13,r_root),(-7,r_out),(7,r_out),(13,r_root)]:
            pts.append(P(cx,cy,r,a+da))
    d = 'M' + 'L'.join(f'{f(x)} {f(y)}' for x,y in pts) + 'Z'
    s = [f'<path d="{d}" fill="currentColor" fill-opacity=".12" stroke="currentColor" stroke-width="2.6" stroke-linejoin="round"/>']
    s.append(f'<circle cx="{cx}" cy="{cy}" r="26" fill="none" stroke="currentColor" stroke-width="1.4" opacity=".6"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="15" fill="url(#grad-metal)" stroke="currentColor" stroke-width="2.2"/>')
    for i in range(4):  # furos dos raios
        x,y = P(cx,cy,20.5,i*90+45)
        s.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="4.6" fill="{INK}" stroke="currentColor" stroke-width="1.6"/>')
    s.append(f'<circle cx="{cx}" cy="{cy}" r="6" fill="{INK}" stroke="currentColor" stroke-width="2.2"/>')
    s.append(f'<path d="M{cx} {cy-15}a15 15 0 0 1 13 7.5" fill="none" stroke="#fff8e6" stroke-width="2" opacity=".55" stroke-linecap="round"/>')
    return '\n'.join(s)

def ico_key():
    return '''<g fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
<circle cx="30" cy="30" r="17" fill="currentColor" fill-opacity=".10" stroke-width="2.6"/>
<circle cx="30" cy="30" r="10.5" stroke-width="1.5" opacity=".7"/>
<g stroke-width="1.6">
<path d="M30 19.5c3 2.4 3 5.8 0 8.2-3-2.4-3-5.8 0-8.2Z"/>
<path d="M21 35.5c3.6-.9 6.6.8 7.4 4.4-3.6.9-6.6-.8-7.4-4.4Z"/>
<path d="M39 35.5c-3.6-.9-6.6.8-7.4 4.4 3.6.9 6.6-.8 7.4-4.4Z"/>
</g>
<circle cx="30" cy="30" r="2.6" fill="currentColor" stroke="none"/>
<path d="M42 42l12 12" stroke-width="7" opacity=".28"/>
<path d="M42 42l40 40" stroke-width="3.4"/>
<path d="M50 50l6 6M57 57l6 6" stroke-width="2.2"/>
<path d="M68 68l11-2.6M76 76l10-2.4" stroke-width="3"/>
<path d="M20 18a17 17 0 0 1 12-5" stroke="#fff8e6" stroke-width="2" opacity=".5"/>
</g>'''

# ---------------------------------------------------------------- carimbo
def stamp(line1, line2):
    return f'''<g filter="url(#tinta-aspera)" stroke="currentColor" fill="none">
<rect x="4" y="4" width="252" height="68" stroke-width="3"/>
<rect x="11" y="11" width="238" height="54" stroke-width="1.3"/>
<path d="M11 38h34M215 38h34" stroke-width="1.1"/>
</g>
<g fill="currentColor" font-family="IBM Plex Mono,monospace" text-anchor="middle">
<text x="130" y="36" font-size="16.5" font-weight="500" letter-spacing="4.5">{line1}</text>
<text x="130" y="57" font-size="11.5" letter-spacing="5">{line2}</text>
</g>'''

FLOURISH = '''<path id="flourish-path" d="M4 17 C 130 4, 300 27, 462 13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>
<path d="M462 13c14-6 30-7 44-3-13 6-29 7-44 3Z" fill="currentColor" fill-opacity=".5" stroke="currentColor" stroke-width="1"/>
<path d="M462 13c10 7 24 10 38 8-11-7-25-10-38-8Z" fill="none" stroke="currentColor" stroke-width="1"/>
<circle cx="512" cy="10" r="3.2" fill="currentColor"/>
<path d="M250 15.5l6-5 6 5-6 5Z" fill="currentColor" fill-opacity=".8"/>'''

REG = '''<g fill="none" stroke="currentColor" stroke-width="1.4">
<circle cx="10" cy="10" r="5.5" opacity=".75"/>
<path d="M10 0v6M10 14v6M0 10h6M14 10h6"/></g>'''

SYMBOLS = [
    ('rosacruz', '0 0 96 96', rosacruz()),
    ('rosacruz-mini', '0 0 96 96', rosacruz(mini=True)),
    ('compasso', '0 0 800 800', compass()),
    ('lua-1', '0 0 48 48', moon(1)), ('lua-2', '0 0 48 48', moon(2)),
    ('lua-3', '0 0 48 48', moon(3)), ('lua-4', '0 0 48 48', moon(4)),
    ('lua-5', '0 0 48 48', moon(5)),
    ('ico-livro', '0 0 96 96', ico_book()),
    ('ico-engrenagem', '0 0 96 96', ico_gear()),
    ('ico-chave', '0 0 96 96', ico_key()),
    ('carimbo-arquivo', '0 0 260 76', stamp('ARQUIVO PESSOAL', 'JAÚ — SP · MMXXVI')),
    ('carimbo-marginalia', '0 0 260 76', stamp('LIDO E ANOTADO', 'MARGINALIA')),
    ('floreio', '0 0 520 26', FLOURISH),
    ('marca-registro', '0 0 20 20', REG),
]
COLOR = {'rosacruz': SEAL, 'rosacruz-mini': SEAL, 'compasso': BRASS,
         'carimbo-arquivo': SEAL, 'carimbo-marginalia': SEAL, 'floreio': BRASS,
         'marca-registro': BRASS}
for name, vb, body in SYMBOLS:
    color = COLOR.get(name, BRASS)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" '
           f'style="color:{color}" role="img" aria-label="{name}">\n'
           f'<defs>{DEFS}</defs>\n{body}\n</svg>\n')
    open(os.path.join(OUT, name + '.svg'), 'w').write(svg)

inline = ['<defs>' + DEFS + '</defs>']
for name, vb, body in SYMBOLS:
    inline.append(f'<symbol id="{name}" viewBox="{vb}">\n{body}\n</symbol>')
open('/tmp/symbols-inline.html', 'w').write('\n'.join(inline))
print('assets:', sorted(os.listdir(OUT)))

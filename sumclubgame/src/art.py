from pathlib import Path
import random, math
out=Path(__file__).resolve().parents[1]/'assets'
defs='''<defs>
<linearGradient id="bg" x2="1" y2="1"><stop stop-color="#190f23"/><stop offset=".55" stop-color="#512039"/><stop offset="1" stop-color="#1e1424"/></linearGradient>
<linearGradient id="gold" x2=".8" y2="1"><stop stop-color="#fff1b2"/><stop offset=".35" stop-color="#eebd62"/><stop offset=".65" stop-color="#a85b29"/><stop offset="1" stop-color="#ffe29a"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#f89b42" stop-opacity=".6"/><stop offset="1" stop-color="#e94a46" stop-opacity="0"/></radialGradient>
<linearGradient id="red" x2="0" y2="1"><stop stop-color="#fa6470"/><stop offset="1" stop-color="#8c1e38"/></linearGradient>
</defs>'''
def coin(x,y,r):
 return f'<g transform="translate({x} {y})"><circle r="{r}" fill="url(#gold)" stroke="#8e4828" stroke-width="3"/><circle r="{r*.77}" fill="none" stroke="#9d5429" stroke-width="2"/><path d="M0 {-r*.52} L{r*.36} 0 0 {r*.52} {-r*.36} 0Z" fill="#a86130"/></g>'
def cards():
 return ''.join(f'<g transform="translate({245+i*77} 148) rotate({-17+i*17} 55 90)"><rect width="108" height="158" rx="12" fill="#f9e8c8" stroke="url(#gold)" stroke-width="5"/><text x="54" y="101" font-size="62" text-anchor="middle" fill="{["#85213b","#352036","#a42840"][i]}">{["♠","♥","♦"][i]}</text></g>' for i in range(3))
def slot():
 return '<g transform="translate(244 91)"><rect width="310" height="215" rx="30" fill="url(#gold)"/><rect x="12" y="13" width="286" height="184" rx="22" fill="url(#red)"/><rect x="28" y="56" width="254" height="96" rx="12" fill="#f6dba5"/><text x="155" y="123" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="62" fill="#a42640">7 7 7</text><path d="M310 135 L343 87" stroke="url(#gold)" stroke-width="12"/><circle cx="346" cy="82" r="15" fill="url(#red)"/></g>'
def fish():
 return '<g transform="translate(275 165)"><path d="M0 52 Q80 -45 202 45 L257 8 248 67 260 111 201 80 Q82 145 0 52" fill="url(#gold)"/><path d="M71 15 Q117 -48 157 10" fill="url(#red)"/><circle cx="43" cy="45" r="10" fill="#271629"/><path d="M92 10 Q130 55 93 99 M127 7 Q165 54 128 98" fill="none" stroke="#ac6234" stroke-width="4"/></g>'
def dice():
 return ''.join(f'<g transform="translate({x} {y}) rotate({a} 45 45)"><rect width="90" height="90" rx="17" fill="#f5d69c" stroke="url(#gold)" stroke-width="5"/>'+''.join(f'<circle cx="{u}" cy="{v}" r="7" fill="#9b2540"/>' for u,v in p)+'</g>' for x,y,a,p in [(280,139,-18,[(24,24),(66,66),(45,45)]),(390,171,16,[(24,24),(66,24),(24,66),(66,66)])])
def phone():
 return '<g transform="translate(343 58) rotate(12 62 115)"><rect width="124" height="245" rx="23" fill="url(#gold)"/><rect x="7" y="8" width="110" height="229" rx="18" fill="#451d37"/><rect x="38" y="12" width="48" height="9" rx="5" fill="#140f1e"/><circle cx="62" cy="115" r="35" fill="url(#gold)"/><path d="M62 90 L79 115 62 140 45 115Z" fill="#86263d"/></g>'
for name,shape in [('cards',cards()),('slots',slot()),('fish',fish()),('dice',dice()),('app',phone())]:
 random.seed(12)
 stars=''.join(f'<circle cx="{random.randrange(800)}" cy="{random.randrange(360)}" r="{random.choice([1,1.5,2])}" fill="#f9ca81" opacity=".55"/>' for _ in range(85))
 rings=''.join(f'<ellipse cx="405" cy="180" rx="{r}" ry="{r*.65}" fill="none" stroke="#e8a458" opacity=".19"/>' for r in [110,150,195,245,310])
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 360">{defs}<rect width="800" height="360" fill="url(#bg)"/><ellipse cx="410" cy="175" rx="350" ry="220" fill="url(#glow)"/>{rings}{stars}{shape}{coin(205,260,22)}{coin(610,108,15)}{coin(580,275,26)}</svg>'
 (out/(name+'.svg')).write_text(svg)
# Wide banner uses original vector artwork
s=(out/'slots.svg').read_text().replace('viewBox="0 0 800 360"','viewBox="0 0 800 360"')
(out/'banner.svg').write_text(s.replace('</svg>','<text x="35" y="150" font-family="Georgia,serif" font-weight="bold" font-size="48" fill="url(#gold)">SumClub</text><text x="37" y="184" font-family="Arial,sans-serif" font-size="15" fill="#f8dfb5">CỔNG GAME • KHÁM PHÁ</text></svg>'))
# Compose a panoramic banner from the original slot illustration.
inner=(out/'slots.svg').read_text().split('>',1)[1].rsplit('</svg>',1)[0]
(out/'banner.svg').write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 400">{defs}<rect width="1600" height="400" fill="url(#bg)"/><path d="M0 390 Q400 230 830 390 T1600 350" fill="none" stroke="#c67d43" stroke-width="2" opacity=".6"/><g transform="translate(720 -85) scale(1.5)">{inner}</g><text x="100" y="175" font-size="86" font-family="Georgia,serif" font-weight="bold" fill="url(#gold)">SumClub</text><text x="105" y="230" font-size="27" font-family="Arial,sans-serif" fill="#f6dfb4" letter-spacing="4">CỔNG GAME TIẾNG VIỆT</text></svg>''')

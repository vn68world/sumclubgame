from pathlib import Path
out=Path(__file__).resolve().parents[1]/'assets'
for name,colors in [('register',('#ffb15b','#c92720','#69131b','#fff0c6')),('web',('#ffe28b','#c5811c','#714011','#fff3c5'))]:
 light,mid,dark,cream=colors
 coins=''.join(f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="9" ry="12" fill="url(#gold)" stroke="#8f511e" stroke-width="2"/><ellipse rx="5" ry="8" fill="none" stroke="#a96729" stroke-width="1.5"/></g>' for x,y,a in [(23,34,-25),(55,14,23),(18,90,18),(69,99,-20),(88,22,35),(348,17,12),(361,86,-22)])
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 112">
 <defs>
 <linearGradient id="gold" x2=".3" y2="1"><stop stop-color="#fff3b1"/><stop offset=".28" stop-color="#efb94f"/><stop offset=".55" stop-color="#a65a21"/><stop offset=".8" stop-color="#f5ce6b"/><stop offset="1" stop-color="#814017"/></linearGradient>
 <linearGradient id="rim" x2="0" y2="1"><stop stop-color="{light}"/><stop offset=".3" stop-color="{mid}"/><stop offset="1" stop-color="{dark}"/></linearGradient>
 <linearGradient id="face" x2="0" y2="1"><stop stop-color="#fff8db"/><stop offset=".5" stop-color="{cream}"/><stop offset="1" stop-color="{light}"/></linearGradient>
 <pattern id="diamond" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M14 0 28 14 14 28 0 14Z" fill="none" stroke="#b77432" opacity=".16"/></pattern>
 </defs>
 <path d="M64 14 H334 Q340 25 359 28 L367 48 361 82 Q345 86 335 99 Q265 93 208 104 Q144 94 62 100 L43 86 38 34Z" fill="{dark}" stroke="#421b16" stroke-width="4"/>
 <path d="M64 10 H334 Q341 23 357 25 L362 44 356 77 Q341 80 334 92 Q260 87 208 98 Q140 88 62 94 L45 80 43 32Z" fill="url(#rim)" stroke="url(#gold)" stroke-width="3"/>
 <path d="M72 22 H326 Q334 32 345 35 L342 67 Q331 72 327 80 Q265 76 207 88 Q150 77 68 83 L57 72 56 37Z" fill="url(#face)" stroke="#9c5225" stroke-width="3"/>
 <path d="M72 22 H326 Q334 32 345 35 L342 67 Q331 72 327 80 Q265 76 207 88 Q150 77 68 83 L57 72 56 37Z" fill="url(#diamond)"/>
 <g fill="url(#gold)" stroke="#8a4c22">{''.join(f'<circle cx="{x}" cy="16" r="2.4"/>' for x in range(91,328,24))}</g>
 <g transform="translate(12 24) rotate(-10 32 34)">
 <path d="M4 30 32 17 62 30 58 64 31 76 7 61Z" fill="#7e3020" stroke="url(#gold)" stroke-width="4"/>
 <path d="M4 30 31 40 62 30 32 17Z" fill="url(#gold)" stroke="#9a5421" stroke-width="2"/>
 <path d="M13 39 31 46 49 39 47 59 31 67 14 57Z" fill="#a85124" stroke="url(#gold)" stroke-width="3"/>
 <rect x="27" y="43" width="9" height="13" rx="2" fill="url(#gold)"/>
 <path d="M13 20 9 6 22 13 32 1 42 13 55 5 50 22Z" fill="url(#gold)" stroke="#9b501f" stroke-width="2"/>
 </g>{coins}
 </svg>'''
 (out/('button-'+name+'.svg')).write_text(svg)

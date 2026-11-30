"""Rebuild the original, offline SVG atlas and location illustrations (stdlib only)."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent
DEFS = '''<defs>
<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#e5e9d9"/><stop offset="1" stop-color="#f6e6c5"/></linearGradient>
<pattern id="grain" width="19" height="23" patternUnits="userSpaceOnUse"><circle cx="3" cy="6" r=".6" fill="#79694d" opacity=".12"/><circle cx="14" cy="19" r=".5" fill="#79694d" opacity=".09"/></pattern>
<symbol id="mt" viewBox="0 0 100 86"><path d="M2 81 43 5 94 81Z" fill="#c4b99d"/><path d="m43 5 8 49 43 27H2Z" fill="#a9a98c"/><path d="m43 5-16 30 12-7 9 8 7-6Z" fill="#f9f2df"/><path d="m43 5 8 49 14 27" fill="none" stroke="#898d76" stroke-width="1.5"/></symbol>
<symbol id="palm" viewBox="0 0 60 90"><path d="M30 85q8-28 1-57" fill="none" stroke="#8c7050" stroke-width="5"/><path d="M31 29Q4 4 2 37 12 21 31 29M31 29Q52 4 58 36 47 23 31 29M31 29Q17-8 11 8l20 21M31 29Q40-6 52 12Z" fill="#758767"/><path d="M31 29Q9 27 9 53l22-24M31 29q27-4 26 23Z" fill="#536f59"/></symbol>
<symbol id="camel" viewBox="0 0 120 95"><path d="m14 57 10-17 10 2q7-30 19-10 12-22 22-1l11 10 4-25 12-3 9 7-10 9-3 29-11 9-3 25h-7l1-26H47l-7 26h-7l2-29-12-3-7 13-5-2Z" fill="#9b7046"/><path d="m42 42 22-4 19 9-3 14-34-2Z" fill="#a9533b"/><path d="m48 42 2 17m9-20 2 22m9-20 2 21" stroke="#e3bc74" stroke-width="3"/><circle cx="101" cy="19" r="1.5" fill="#3d463a"/><path d="m102 27 14 8" stroke="#675747" fill="none"/></symbol>
<symbol id="gate" viewBox="0 0 220 180"><path d="M15 171V96h190v75Z" fill="#bd9470"/><path d="M40 103V66h140v37Z" fill="#ae6b4d"/><path d="M65 67V35h90v32Z" fill="#b77b51"/><path d="M17 72q31-4 29-18h128q0 14 30 18l-10 11H27Z" fill="#495e54"/><path d="M42 38q26-4 32-16h73q8 12 33 16l-10 9H52Z" fill="#4d6558"/><path d="M1 108h218v12H1Z" fill="#d4b78b"/><path d="M91 172v-35a19 19 0 0 1 38 0v35Z" fill="#625d48"/><path d="M55 86v16m34-16v16m40-16v16m34-16v16" stroke="#ead0a1" stroke-width="5"/><path d="M8 96v-9h18v9h18v-9h18v9m96 0v-9h18v9h18v-9h18v9" fill="none" stroke="#bd9470" stroke-width="8"/></symbol>
<symbol id="dome" viewBox="0 0 210 180"><path d="M28 177V79h155v98Z" fill="#c4aa7e"/><path d="M63 177V90h86v87Z" fill="#377d7c"/><path d="M76 177v-47q29-45 59 0v47Z" fill="#e4ca99"/><path d="M90 177v-38q15-25 30 0v38Z" fill="#536c5c"/><path d="M72 79q-8-44 34-62 42 18 33 62Z" fill="#568f87"/><path d="M106 17v-12M61 89h90" stroke="#b28b50" stroke-width="3"/><path d="M15 177V50h17v127m146 0V50h17v127" fill="#bfa477"/><path d="m10 52 13-24 14 24m135 0 14-24 14 24" fill="#468382"/><path d="M66 97h79m-79 8h79m-79 8h79" stroke="#a7b98f" opacity=".8"/><path d="m40 98 10 9-10 9m121-18-10 9 10 9" fill="none" stroke="#e6d1a4" stroke-width="3"/></symbol>
<symbol id="cave" viewBox="0 0 230 160"><path d="m2 157 13-89 26-8 11-41 37 11 30-22 38 18 16 40 26-6 28 97Z" fill="#bd9b73"/><path d="m8 131 213-10M17 94l177-12M54 48l103-7" stroke="#d2b48a" stroke-width="4"/><g fill="#6d6851"><path d="M36 143v-29a10 10 0 0 1 20 0v29Z"/><path d="M77 138v-29a10 10 0 0 1 20 0v29Z"/><path d="M117 135v-29a10 10 0 0 1 20 0v29Z"/><path d="M159 132v-29a10 10 0 0 1 20 0v29Z"/><path d="M76 83V63a8 8 0 0 1 16 0v20Z"/><path d="M118 79V59a8 8 0 0 1 16 0v20Z"/></g></symbol>
<symbol id="ship" viewBox="0 0 160 160"><path d="m5 116 138 1-25 29H36Z" fill="#8a6a4a"/><path d="M77 118V6" stroke="#755f44" stroke-width="5"/><path d="M71 17Q48 44 26 91h45Z" fill="#fff4d8" stroke="#c4ae83"/><path d="m84 21 45 70H84Z" fill="#e4c594"/><path d="M9 151q21-11 42 0t42 0 49 0" fill="none" stroke="#6c9b94" stroke-width="3"/></symbol>
</defs>'''
def svg(body,w=1100,h=570):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"><title>Original illustrated Silk Roads landscape</title>{DEFS}{body}</svg>'
def use(name,x,y,w,h=None):
    return f'<use href="#{name}" x="{x}" y="{y}" width="{w}" height="{h or w}"/>'
body='''<rect width="1100" height="570" fill="#f1e6cc"/>
<path d="M0 57q89 5 114 74t-7 106q-28 20-9 65l-53 42 49 39-50 37 4 88H0Z" fill="#c0d2c2"/><path d="M0 243q40-16 66 10t34 54l-30 26-55-12Z" fill="#abc7bc"/>
<path d="M5 65q190-41 299 3t187 0 295-13 314 56v161q-150-24-239-14t-203-36-234 4-235 1-184-37Z" fill="#cbd1ad" opacity=".65"/>
<path d="M442 272q170-87 344-15t175 99q-99 75-237 56t-243-61Z" fill="#e1c68e" opacity=".6"/>
<path d="M490 293q145-62 248-14t168 66M481 316q141-44 253-10t122 60M545 346q119-28 231 17" fill="none" stroke="#d3b581" stroke-width="2" opacity=".55"/>
<path d="M1088 170q-84 43-65 114t-66 74q-57 34-26 91t-58 76" fill="none" stroke="#91b5a7" stroke-width="8" opacity=".8"/>
<path d="M413 172q-26 49-69 60t-43 70" fill="none" stroke="#9bb9a5" stroke-width="6"/>
<path d="M109 301Q180 228 365 235T590 260Q691 267 785 328T960 410" fill="none" stroke="#fbf3df" stroke-width="11"/>
<path d="M109 301Q180 228 365 235T590 260Q691 267 785 328T960 410" fill="none" stroke="#a16c47" stroke-width="2.5" stroke-dasharray="5 8"/>
<path d="M365 235Q331 367 179 399T28 440M590 260Q720 443 960 410M785 328Q725 146 590 260" fill="none" stroke="#a18b68" opacity=".5" stroke-width="2" stroke-dasharray="3 8"/>
<path d="M103 335Q235 487 406 493T663 517" fill="none" stroke="#789e91" stroke-width="2" stroke-dasharray="4 8" opacity=".8"/>
'''
for x,y,w in [(185,85,90),(244,99,75),(288,71,91),(345,98,70),(436,107,95),(494,90,105),(559,115,80),(602,88,94),(670,116,85),(728,100,87),(778,128,70),(406,343,100),(465,366,90),(522,375,92),(565,386,85)]: body+=use('mt',x,y,w,w*.86)
for x,y,w in [(120,315,35),(147,327,30),(567,268,28),(620,280,33),(769,345,29),(805,351,34),(992,390,25)]: body+=use('palm',x,y,w,w*1.5)
body+=use('gate',917,315,100,85)+use('cave',749,246,86,64)+use('cave',559,197,75,56)+use('dome',327,152,88,77)+use('ship',22,327,86,90)+use('ship',89,392,63,70)
for x,y,w in [(467,441,55),(524,449,48),(575,455,44)]: body+=use('camel',x,y,w,w*.8)
body+='''<g fill="#68745d" opacity=".6"><path d="m252 178 3-8 3 8m9-4 3-8 3 8m12 5 3-8 3 8m577 53 3-8 3 8m9-3 3-8 3 8m12 5 3-8 3 8" stroke="#68745d" stroke-width="1.4"/></g>
<g font-family="Georgia,serif" fill="#82785d" font-style="italic" text-anchor="middle"><text x="558" y="88" font-size="16" letter-spacing="3">T I A N  S H A N</text><text x="677" y="348" font-size="17" letter-spacing="1">Taklamakan Desert</text><text x="223" y="325" font-size="17" transform="rotate(-12 223 325)">Central Asia</text><text x="882" y="211" font-size="16" letter-spacing="2">CHINA</text><text x="146" y="453" font-size="14" fill="#62887e">Mediterranean Sea</text><text x="407" y="519" font-size="13" fill="#78968a">connecting maritime networks</text></g>
<g transform="translate(1000 69)" fill="none" stroke="#8e856b"><circle r="31" stroke-width=".8"/><circle r="24" stroke-width=".6"/><path d="M0-35 8 0 0 35-8 0Z" fill="#8b8f72" stroke="none"/><path d="M-30 0 0-6 30 0 0 6Z" fill="#bda27b" stroke="none"/><path d="M0-35V0H8Z" fill="#586e5c" stroke="none"/><text x="0" y="-43" text-anchor="middle" fill="#6d735b" stroke="none" font-size="11" font-family="Georgia">N</text></g>
<g transform="translate(71 500)" fill="#8b7b5b"><path d="M0 0h91M0-4v8m91-8v8m-46-8v8" stroke="#8b7b5b"/><text y="22" font-size="10" font-family="sans-serif" letter-spacing="1.5">ILLUSTRATED · NOT TO SCALE</text></g><rect width="1100" height="570" fill="url(#grain)"/>
'''
(ROOT/'assets'/'atlas.svg').write_text(svg(body))
for city in ['changan','dunhuang','kucha','samarkand','mediterranean']:
    b='<rect width="800" height="300" fill="url(#sky)"/><circle cx="645" cy="68" r="37" fill="#e6be73" opacity=".65"/><path d="M0 186Q130 93 263 157T541 143 800 166V300H0Z" fill="#bec6a7"/><path d="M0 215Q172 161 304 206T800 183V300H0Z" fill="#d3c396"/>'
    if city=='changan':
        b+='<path d="M0 263V212h800v88H0Z" fill="#bda580"/><path d="M0 211h800v15H0Z" fill="#cfba96"/>'+use('gate',267,48,264,224)+use('gate',80,149,103,100)+use('gate',631,138,119,109)
        b+='<path d="m379 272-47 28h137l-41-28Z" fill="#e3cfa3"/>'
    if city=='dunhuang':
        b='<rect width="800" height="300" fill="url(#sky)"/><circle cx="650" cy="65" r="39" fill="#e4bb70"/><path d="M0 213Q160 91 374 180T800 137V300H0Z" fill="#d5ba87"/><path d="M0 270Q230 165 452 231T800 192V300H0Z" fill="#e7cc96"/>'+use('cave',69,72,296,202)
        b+='<ellipse cx="564" cy="273" rx="113" ry="19" fill="#94b4a0"/>'+use('palm',484,163,69,105)+use('palm',574,164,65,105)+use('palm',614,190,52,80)
    if city=='kucha':
        b+=use('mt',5,42,216,179)+use('mt',163,25,234,193)+use('mt',349,54,190,160)+use('cave',145,115,243,170)
        b+='<path d="M800 252Q606 215 471 300" fill="none" stroke="#8aafa0" stroke-width="19"/>'+use('palm',566,163,63,99)+use('palm',629,183,48,84)
    if city=='samarkand':
        b+=use('dome',260,38,266,236)+use('dome',62,117,153,153)+use('dome',592,110,151,162)
        b+='<path d="M28 263v-33h146v33m-157-33 18-25h128l20 25M605 278v-37h154v37m-168-37 19-27h136l24 27" fill="#bb7853" stroke="#d3a477" stroke-width="4"/>'
    if city=='mediterranean':
        b+='<path d="M0 218q150-27 304 24t496-18v76H0Z" fill="#8cafa3"/><path d="M0 166h201v92H0Z" fill="#d2bc91"/><path d="M0 165 91 132l110 33" fill="#a36e51"/><path d="M71 177v-53h39v117H71Z" fill="#b99c70"/>'+use('ship',353,59,187,213)+use('ship',610,99,142,176)
        b+='<path d="M0 260h288v15H0" stroke="#876c4c" stroke-width="8"/>'
    b+=use('camel',city=='mediterranean' and 177 or 661,232,70,57)+'<path d="M0 297h800" stroke="#b4986c" stroke-width="5"/><rect width="800" height="300" fill="url(#grain)"/>'
    (ROOT/'assets'/f'{city}.svg').write_text(svg(b,800,300))
print('Created atlas.svg and five location panoramas.')

import sys, os

OUT = sys.argv[1]
# optional: python3 scripts/build.py build [en|es] [ecom|adv]  (same as PF_LANG / PF_ORDER)
if len(sys.argv) > 2: os.environ['PF_LANG'] = sys.argv[2]
if len(sys.argv) > 3: os.environ['PF_ORDER'] = sys.argv[3]
VARIANT = os.environ.get('PF_ORDER', 'ecom')   # 'ecom' = E-commerce first, 'adv' = Advertising first
assert VARIANT in ('ecom', 'adv')
SEC_ORDER = ['ecom', 'adv', 'motion', 'branding'] if VARIANT == 'ecom' else ['adv', 'ecom', 'motion', 'branding']
def secnum(k): return f'{SEC_ORDER.index(k) + 1:02d}'
FILM_ICON = '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M7 5v14M17 5v14M3 9.5h4M3 14.5h4M17 9.5h4M17 14.5h4" stroke="currentColor" stroke-width="1.6"/></svg>'
def mtag(code):
    return f'<span class="mtag">{FILM_ICON}Motion file <b>{code}</b></span>'

STAR = '<svg class="star" viewBox="0 0 24 24"><path d="M12 0 C12.8 7.5 16.5 11.2 24 12 C16.5 12.8 12.8 16.5 12 24 C11.2 16.5 7.5 12.8 0 12 C7.5 11.2 11.2 7.5 12 0Z"/></svg>'
STARS = '<span class="stars">' + STAR * 3 + '</span>'
ARROW = '<svg class="arrow" viewBox="0 0 120 80"><path d="M2 40 H112 M78 4 C84 24 96 36 116 40 C96 44 84 56 78 76" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>'
IMG_ICON = '<svg viewBox="0 0 48 48"><rect x="4" y="8" width="40" height="32" rx="6" fill="none" stroke="currentColor" stroke-width="2.4"/><circle cx="17" cy="19" r="4" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M6 36 L18 26 L27 33 L34 27 L44 35" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/></svg>'
PLAY = '<svg class="play" viewBox="0 0 96 96"><circle cx="48" cy="48" r="46" fill="rgba(255,255,255,.10)" stroke="currentColor" stroke-width="2.4"/><path d="M39 30 L68 48 L39 66Z" fill="currentColor"/></svg>'

def ph(x, y, w, h, label='Your image here', spec=None, cls=''):
    spec = spec or f'{w} × {h} px'
    return (f'<div class="ph {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">'
            f'<div class="ph-in">{IMG_ICON}<b>{label}</b><span>{spec}</span></div></div>')

def ellipse(word):
    return f'<span class="ell">{word}</span>'

def pill(word):
    return f'<span class="pill">{word}</span>'

def dots(colors, x, y, vertical=True):
    items = ''.join(f'<i style="background:{c}"></i>' for c in colors)
    return f'<div class="dots {"v" if vertical else "h"}" style="left:{x}px;top:{y}px">{items}</div>'

pages = []
marks = []
def mark(name):
    marks.append((name, len(pages)))

def page(bg, body, section='', dark=0.0, header=True):
    pages.append(dict(bg=bg, body=body, section=section, dark=dark, header=header))

mark('intro')
# 1 — Cover
def giant(text, style, w, bg):
    return (f'<div class="giant fit" data-w="{w}" style="{style}">{text}</div>'
            f'<div class="giant glass fit" data-w="{w}" data-bg="assets/{bg}.jpg" style="{style}">{text}</div>')
page('cover_logo', f'''
<div class="veil" style="background:linear-gradient(180deg,rgba(6,4,22,.45) 0%,rgba(6,4,22,0) 16%,rgba(6,4,22,0) 62%,rgba(6,4,22,.7) 100%)"></div>
<div class="cv-meta" style="left:96px;top:56px">Andrea Bonilla <span class="sep">✦</span> Portfolio 2026</div>
<div class="cv-meta" style="left:0;right:0;top:56px;text-align:center">Creative Portfolio</div>
<div class="cv-meta" style="right:96px;top:56px;text-align:right">Graphic · Motion · 3D</div>
<div class="cv-center">
  <div class="cv-name">Andrea Bonilla</div>
  <div class="cv-role">Senior Graphic &amp; Motion Designer <span class="sep">—</span> Portfolio <span style="margin-left:6px">{ellipse("2026")}</span></div>
</div>
<div class="rule" style="left:96px;right:96px;bottom:118px;height:1.5px"></div>
<div class="cv-meta" style="left:96px;bottom:64px">{' <span class="sep">/</span> '.join({'ecom': 'E-commerce', 'adv': 'Advertising', 'motion': '3D &amp; Motion', 'branding': 'Branding'}[k] for k in SEC_ORDER)}</div>
<div class="cv-meta" style="right:96px;bottom:64px;text-align:right">andbonillalopez@gmail.com <span class="sep">·</span> behance.net/andreabonilla3 <span class="sep">·</span> San Salvador, SV</div>
''', section='Creative Portfolio', dark=0, header=False)

# 2 — Hello
page('bg_plain', f'''
<div class="photo" style="left:96px;top:170px;width:600px;height:760px;background-image:url(assets/photo.jpg)"></div>
<div class="hello">
  <h1 class="xl"><b>Hello!</b><br><span class="light">I'm Andrea Bonilla</span></h1>
  <p class="lead">Senior Graphic &amp; Motion Designer from San Salvador, El Salvador. For 5 years I've designed retail and e-commerce visuals that turn campaigns into clicks, visits and sales — for Siman, one of Central America's largest department store chains, and for brands like L'Occitane, Lancôme, Sesderma, Krispy Kreme and Cuba Libre.</p>
  <p class="lead">I mix strategy with craft: clean systems, bold type, motion and 3D product visuals, with AI-assisted workflows that keep quality high at high volume.</p>
  <div class="contact-row">
    <span>andbonillalopez@gmail.com</span><span>behance.net/andreabonilla3</span><span>linkedin.com/in/andreabonilla-design</span>
  </div>
</div>''', section='About')

# 3 — What I do
services = [
    ('E-commerce Design', 'Banners, product and category visuals, email and paid social.'),
    ('Retail Campaigns', 'Seasonal and promotional campaigns for in-store and digital.'),
    ('Brand Identity', 'Logos, visual systems and guidelines that scale.'),
    ('Motion Graphics', 'Animated ads, stories and social content.'),
    ('3D Visualization', 'Photoreal product renders and 3D typography.'),
    ('AI-Assisted Creative', 'Faster production, always human-supervised.'),
    ('Editorial Design', 'Magazines, layouts and typographic systems.'),
    ('Art Direction', 'Concepts and creative direction for campaigns.'),
]
cells = ''.join(f'<div class="svc"><em>{i+1:02d}</em><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(services))
page('bg_plain_m', f'''
<h1 class="xl pos" style="left:96px;top:150px"><b>What I do?</b><br><span class="light">(and love doing)</span></h1>
<div class="svc-grid">{cells}</div>''', section='About')

# 4 — Numbers
stats = [('5+', 'years designing for retail, brands and e-commerce'),
         ('80+', 'assets delivered per week at Siman'),
         ('4', 'countries in regional campaigns: Guatemala, Nicaragua, El Salvador, Costa Rica'),
         ('3', 'roles at Siman since 2023, from digital to regional strategy')]
st = ''.join(f'<div class="stat"><div class="num">{n}</div><p>{t}</p></div>' for n, t in stats)
page('bg_plain_z', f'''
<h1 class="xl pos" style="left:96px;top:150px"><b>Numbers that</b><br><span class="light">speak for me.</span></h1>
<div class="stats">{st}</div>''', section='About')

# 5 — Where I've worked
jobs = [('2026 — Now', 'Co-founder &amp; Creative Director', 'RAKS Office · part-time'),
        ('2025 — Now', 'Strategic Design Specialist', 'Siman Nicaragua'),
        ('2024 — 2025', 'Regional Graphic Designer, Luxury Cosmetics', 'Almacenes Siman'),
        ('2023 — 2024', 'Digital Designer', 'Almacenes Siman'),
        ('2021 — Now', 'Graphic &amp; Motion Designer', 'Freelance · project-based'),
        ('2021 — 2023', 'Graphic Designer', 'Only Events Corporation, Panama'),
        ('2019 — 2024', 'B.A. Graphic Design', 'Universidad Don Bosco')]
rows = ''.join(f'<div class="job"><span class="yr">{y}</span><div><b>{r}</b><span>{c}</span></div></div>' for y, r, c in jobs)
brands = ["L'Occitane", 'Lancôme', 'Sesderma', 'Krispy Kreme', 'Cuba Libre', 'Siman', 'Elizabeth Arden', 'Estée Lauder', 'Calvin Klein']
br = ''.join(f'<span>{b}</span>' for b in brands)
page('bg_plain', f'''
<h1 class="xl pos" style="left:96px;top:150px"><b>Where</b><br><span class="light">I've worked.</span></h1>
<div class="jobs">{rows}</div>
<div class="brands"><em>{STAR} Brands in my work</em><div>{br}</div></div>''', section='Experience')

# 6 — Tools
tools = [('Ps', 'Photoshop'), ('Ai', 'Illustrator'), ('Id', 'InDesign'), ('Fg', 'Figma'), ('Ae', 'After Effects'),
         ('Pr', 'Premiere Pro'), ('Bl', 'Blender'), ('AI', 'Generative AI tools')]
tl = ''.join(f'<div class="tool"><i>{a}</i><span>{n}</span></div>' for a, n in tools)
page('bg_plain_m', f'''
<h1 class="xl pos" style="left:96px;top:150px"><b>Tools</b><br><span class="light">I'm fluent in.</span></h1>
<div class="tools">{tl}</div>
<div class="langs"><em>{STAR} Languages</em><p><b>Spanish</b> — Native &nbsp;&nbsp;·&nbsp;&nbsp; <b>English</b> — Professional working proficiency</p></div>''', section='Experience')

# 7 — Index
SECS = {'ecom': ('E-commerce &amp; Retail', 'Siman e-commerce · Campaigns · Email'),
        'adv': ('Advertising', "L'Occitane · Krispy Kreme · Sesderma · Cuba Libre"),
        'motion': ('3D &amp; Motion', "L'Occitane · Sesderma · Mario Badescu · Lipstick"),
        'branding': ('Branding', 'Kixon · Super Teicita · Nailsy Room · LeBetique')}
sections = [SECS[k] for k in SEC_ORDER]
idx = ''.join(f'<div class="idx"><em>{i+1:02d}</em><b>{t}</b><span>{d}</span></div>' for i, (t, d) in enumerate(sections))
page('bg_plain_z', f'''
<h1 class="xl pos" style="left:96px;top:150px"><b>What you'll</b><br><span class="light">find inside?</span></h1>
<div class="index">{idx}</div>''', section='Index')

def divider(bg, num, title, desc, section, size=210, arrow=True):
    page(bg, f'''
<div class="div-num">{num}</div>
{f'<div class="div-arrow">{ARROW}</div>' if arrow else ''}
<div class="div-text"><h1 class="xxl" style="font-size:{size}px">{title}</h1><p>{desc}</p></div>''', section=section, dark=0.15)

def case_head(x, y, client, kind, w=640):
    return f'<div class="case-head" style="left:{x}px;top:{y}px;width:{w}px"><span class="case-pill">{client} <i>✕ ✕ ✕</i></span><h4>{kind}</h4></div>'

def meta(items):
    return '<div class="meta">' + ''.join(f'<div><em>{k}</em><span>{v}</span></div>' for k, v in items) + '</div>'

mark('ecom')
# ---------- 01 E-commerce & Retail
divider('obj_spiral', secnum('ecom'), 'E&#8209;commerce<br>&amp; Retail.', 'High-volume campaigns and digital assets for one of Central America\'s largest department store chains.', 'E-commerce &amp; Retail', size=170, arrow=False)

page('bg_plain', f'''
<div class="col-text" style="left:96px;top:170px;width:560px">
  <h2 class="lg"><b>Siman</b> {ellipse("Regional")}</h2>
  <p class="sub">Campaigns that sell across 4 countries.</p>
  <p class="body">Story ads and social campaigns that drive Siman's brand partners across Guatemala, Nicaragua, El Salvador and Costa Rica — designed at a pace of 80+ assets per week.</p>
  {meta([('Client', 'Siman'), ('Role', 'Digital Designer'), ('Year', '2023 — 2024')])}
  <ul class="deliv"><li>Social stories &amp; ads</li><li>Web &amp; app showcases</li><li>Email marketing</li><li>Seasonal campaigns</li></ul>
</div>
<div class="vid sim-film" style="left:736px;top:170px;width:1088px;height:612px;background-image:url(assets/ec/ec_film.jpg)">{mtag("M01")}</div>
<p class="caption" style="left:736px;top:812px;width:1088px">{STAR} Siman e-commerce in one film: web, app, stories, feed and reels &mdash; 0:35 &middot; motion file M01.</p>
''', section='E-commerce &amp; Retail')



# ----- Siman campaigns (her artwork, untouched): De Regreso a Clases display + the e-mail campaigns
SIM_URL = 'https://claude.ai/artifact/4eGkM9iFpy93H594ztsB44'
SPLAYB = ('<svg class="vplay" viewBox="0 0 96 96"><circle cx="48" cy="48" r="46" fill="rgba(255,255,255,.9)"/>'
          '<path d="M39 30 L68 48 L39 66Z" fill="#1E5BE8"/></svg>')
SIMSEC = 'E-commerce &amp; Retail · Siman'
SIM_BLUE = 'css:background:linear-gradient(135deg,#1E5BE8 0%,#2F7BF0 48%,#3FC1EA 100%)'
SIM_L = 'css:background:radial-gradient(40% 55% at 96% 4%,rgba(158,120,240,.30),transparent 70%),radial-gradient(38% 50% at 2% 100%,rgba(240,120,150,.22),transparent 70%),#ECE8E3'
def simg(src, x, y, w, h, cls=''):
    return f'<div class="sim-img {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url(assets/sim/{src})"></div>'
def sfilm(src, x, y, w, h, code):
    return (f'<div class="vid sim-film" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'background-image:url(assets/sim/{src}.jpg)">{mtag(code)}</div>')
def slab(x, y, w, a, b=''):
    bb = f'<span>{b}</span>' if b else ''
    return f'<div class="sim-lab" style="left:{x}px;top:{y}px;width:{w}px"><b>{a}</b>{bb}</div>'

def sside(x, y, w, items):
    return f'<div class="sim-side" style="left:{x}px;top:{y}px;width:{w}px">' + ''.join(f'<div><em>{a}</em>{b}</div>' for a, b in items) + '</div>'
# ----- Siman e-commerce: Semana del Internet, Black Friday, Mix & Match, Bombazos (her pieces, untouched)
EC = 'assets/ec/'
def eimg(src, x, y, w, h, cls=''):
    return f'<div class="sim-img ec {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({EC}{src})"></div>'
def ecap(x, y, w, num, a, b=''):
    bb = f'<span>{b}</span>' if b else ''
    return f'<div class="ec-cap" style="left:{x}px;top:{y}px;width:{w}px"><em>{num}</em><b>{a}</b>{bb}</div>'
def efilm(src, x, y, w, h, code):
    return (f'<div class="vid sim-film" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'background-image:url({EC}{src})">{mtag(code)}</div>')

# SI-1 — Semana del Internet: six stories
STS = [('st0', 'Fashion', 'Women &amp; men'), ('st1', 'Watches', 'Fossil · Casio · Skechers'), ('st2', 'Bags', 'Tommy Hilfiger · H&amp;Co · Nine West'),
       ('st3', 'Gaming', 'Nintendo Switch'), ('st4', 'Kids', 'Carter&rsquo;s · OshKosh · Sfera'), ('st5', 'Tech', 'Sony · Argom')]
SH_ = 480; SW_ = round(SH_ * 1080 / 1921); SG_ = (1728 - 6 * SW_) / 5
page('bg_plain_m', f"""
<div class="col-text" style="left:96px;top:150px;width:1728px">
  <h2 class="md"><span class="light">Semana del</span> {ellipse("Internet")}</h2>
  <p class="body" style="max-width:1120px">Three days of online deals for Siman Nicaragua, May 11&ndash;13. One glowing blue system carries six categories &mdash; from fashion to gaming &mdash; across stories, the mobile site and the desktop showcase.</p>
</div>
{''.join(eimg(f'{s_}.jpg', round(96 + i * (SW_ + SG_)), 370, SW_, SH_, 'story') for i, (s_, a, b) in enumerate(STS))}
{''.join(ecap(round(96 + i * (SW_ + SG_)), 370 + SH_ + 16, SW_ + 10, f'{i + 1:02d}', a, b) for i, (s_, a, b) in enumerate(STS))}
""", section=SIMSEC)

# SI-2 — the showcase: desktop grid rebuilt from her tiles (as laid out in her PSD) + the mobile showcase
DS = 1240 / 1832; DH = round(903 * DS); MW_ = round(DH * 1080 / 2206); DX = 96 + (1728 - (1240 + 64 + MW_)) // 2; DY = 330
DT = [('d_left', 0, 0, 440, 903), ('d_m1', 464, 0, 440, 440), ('d_m2', 928, 0, 440, 440), ('d_m3', 464, 463, 440, 440), ('d_m4', 928, 463, 440, 440), ('d_right', 1392, 0, 440, 903)]
page('bg_plain', f"""
<div class="col-text" style="left:96px;top:150px;width:1728px">
  <h2 class="md"><span class="light">The</span> {ellipse("showcase")}</h2>
  <p class="body" style="max-width:1120px">The same six categories rebuilt as siman.com&rsquo;s showcase: a hero column on each side of a four-tile grid on desktop, one scrolling stack on mobile.</p>
</div>
{''.join(eimg(f'{n}.jpg', DX + round(x * DS), DY + round(y * DS), round(w * DS), round(h * DS), 'tile') for n, x, y, w, h in DT)}
{eimg('m_show.jpg', DX + 1240 + 64, DY, MW_, DH, 'tile')}
{ecap(DX, DY + DH + 16, 700, '01', 'Desktop showcase', 'siman.com · 1832 px grid')}
{ecap(DX + 1240 + 64, DY + DH + 16, MW_ + 40, '02', 'Mobile showcase', 'App &amp; mobile site')}
""", section=SIMSEC)

# BF — Black Friday: the double-access banner, its mobile cut and the feed posts
BFW = 1728; BFH = round(BFW * 228 / 1832); BPS = 400; BMX = 96 + 2 * BPS + 32 + 64; BMW = 1824 - BMX; BMH = round(BMW * 316 / 1080)
page('css:background:radial-gradient(50% 60% at 88% 12%,rgba(232,30,98,.26),transparent 70%),radial-gradient(40% 50% at 0% 100%,rgba(120,40,200,.22),transparent 70%),#0B0710', f"""
<div class="sp-kick" style="left:96px;top:150px">Siman <i>·</i> Black Friday <i>·</i> Nov 28&ndash;30 <i>·</i> El Salvador</div>
<h2 class="ho-t bf" style="left:92px;top:184px">The deals <span>of the year.</span></h2>
<p class="ho-p" style="left:1144px;top:156px;width:680px">A double-access banner for siman.com &mdash; two offers side by side, each with its own link &mdash; recut for mobile and carried into the feed: 35% on personal care, 10% on K&eacute;rastase.</p>
{eimg('bf_wide.jpg', 96, 300, BFW, BFH, 'ban')}
{ecap(96, 300 + BFH + 14, 600, '01', 'Double-access banner', 'Desktop · 1832 × 228')}
{eimg('bf_post1.jpg', 96, 590, BPS, BPS, 'sq')}
{eimg('bf_post2.jpg', 96 + BPS + 32, 590, BPS, BPS, 'sq')}
{ecap(96, 590 + BPS + 14, BPS, '02', 'Feed post', 'Personal care · 35%')}
{ecap(96 + BPS + 32, 590 + BPS + 14, BPS, '03', 'Feed post', 'K&eacute;rastase · 10%')}
{eimg('bf_mob.jpg', BMX, 590, BMW, BMH, 'ban')}
{ecap(BMX, 590 + BMH + 14, 600, '04', 'Mobile banner', '1080 × 316')}
{sside(BMX, 590 + BMH + 110, BMW, [('Client', 'Siman · sv.siman.com'), ('Formats', 'Double-access banner · mobile banner · feed posts')]).replace('class="sim-side"', 'class="sim-side dark row"')}
""", section=SIMSEC)

# MM — Mix & Match: one offer, four countries
MMS = 410; MMG = (1728 - 4 * MMS) / 3
MMC = [('mm0', 'El Salvador', 'sv.siman.com'), ('mm1', 'Guatemala', 'gt.siman.com · product swapped'), ('mm2', 'Nicaragua', 'ni.siman.com'), ('mm3', 'Costa Rica', 'cr.siman.com')]
page('css:background:radial-gradient(45% 60% at 100% 0%,rgba(176,170,240,.45),transparent 70%),radial-gradient(40% 50% at 0% 100%,rgba(240,190,230,.35),transparent 70%),#F3F4E4', f"""
<div class="lp mm">
<div class="lp-k" style="left:96px;top:150px">Siman <i>·</i> Feed ads <i>·</i> Mix &amp; Match <i>·</i> Aug 21&ndash;24</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:60px">2x1, <span class="l">four countries.</span></h2>
<p class="lp-p" style="left:1144px;top:156px;width:680px">One beauty offer &mdash; 2x1 on Korres, Byphasse, Mario Badescu and Jeanne Arthes &mdash; localized for each market, with its own link and products swapped where needed.</p>
{''.join(simg(f'../ec/{m}.jpg', round(96 + i * (MMS + MMG)), 320, MMS, MMS, 'mmsq') for i, (m, a, b) in enumerate(MMC))}
{''.join(f'<div class="sim-mcap" style="left:{round(96 + i * (MMS + MMG))}px;top:{320 + MMS + 16}px;width:{MMS}px"><em>{i + 1:02d}</em><b>{a}</b><span>{b}</span></div>' for i, (m, a, b) in enumerate(MMC))}
<div class="lp-meta" style="left:96px;top:900px"><div><em>Client</em><span>Siman</span></div><div><em>Markets</em><span>SV · GT · NI · CR</span></div><div><em>Format</em><span>Feed ads · 1:1</span></div><div><em>Offer</em><span>2x1 on selected products</span></div></div>
</div>
""", section=SIMSEC)

# BZ — Bombazos: three 10-second reels
BZS = 520; BZG = 40; BZX = 96 + (1728 - 3 * BZS - 2 * BZG) // 2
BZ = [('bz_lavadora.jpg', 'Electric dryer', '23 kg · Energy saver'), ('bz_pantalla.jpg', 'Samsung 60&Prime; TV', 'Crystal UHD 2024'), ('bz_refri.jpg', 'Mabe fridge', 'Bottom freezer · 18 cu ft')]
page('css:background:radial-gradient(60% 70% at 50% 0%,rgba(200,40,210,.26),transparent 70%),radial-gradient(40% 50% at 100% 100%,rgba(70,60,230,.22),transparent 70%),#0D0614', f"""
<div class="sp-kick" style="left:96px;top:150px">Siman <i>·</i> Reels <i>·</i> Bombazos <i>·</i> Guatemala</div>
<h2 class="ho-t bz" style="left:92px;top:184px">Bombazos, <span>ten seconds each.</span></h2>
<p class="ho-p" style="left:1144px;top:156px;width:680px">Flash deals as reels: a glitching BOMBAZOS title, police-tape corners and neon light, then one product and its price before the siman.com close.</p>
{''.join(efilm(f, BZX + i * (BZS + BZG), 320, BZS, BZS, f'M{2 + i:02d}') for i, (f, a, b) in enumerate(BZ))}
{''.join(ecap(BZX + i * (BZS + BZG), 320 + BZS + 16, BZS, f'{i + 1:02d}', a, b + ' · 0:10') for i, (f, a, b) in enumerate(BZ))}
""", section=SIMSEC)

# C1 — De Regreso a Clases: the campaign, in its own blue
page(SIM_BLUE, f"""
<div class="sp-kick" style="left:96px;top:150px">Siman <i>·</i> Display campaign <i>·</i> Dec 26 &ndash; Feb 4</div>
<h2 class="sim-title" style="left:90px;top:190px"><span>De Regreso a</span><b>Clases</b></h2>
<div class="sp-stack" style="left:100px;top:500px;width:760px"><h3>Back to school, on every screen.</h3><p>Siman&rsquo;s back-to-school push in display: six IAB formats built in HTML5 from one animated system &mdash; floating 3D school shapes, a lime &ldquo;Clases&rdquo; and a red tag &mdash; plus the e-mail that sends families to school shoes in up to 18 instalments.</p></div>
<div class="sp-meta" style="left:100px;top:800px"><div><em>Client</em>Siman · siman.com</div></div>
<div class="sp-meta" style="left:420px;top:800px"><div><em>Deliverables</em>6 HTML5 banners · E-mail · Mock-up film</div></div>
{sfilm('film_bts', 944, 190, 880, 495, 'M05')}
{simg('b_728x90.png', 944, 735, 880, 109, 'ban')}
<div class="sim-cap" style="left:944px;top:862px;width:880px"><em>01</em>Mock-up film <span>0:20 · motion file M05</span></div>
""", section=SIMSEC)

# C2 — the display system: six formats, all at the same scale
k = 1.15
def bsz(w, h): return round(w * k), round(h * k)
LW, LH = bsz(728, 90); MW, MH = bsz(336, 280); SW2, SH2 = bsz(120, 600); HW, HH = bsz(468, 60); PW, PH = bsz(320, 50); QW, QH = bsz(300, 50)
X1 = 96; X2 = X1 + SW2 + 56; Y0 = 300; YB = Y0 + LH + 66; G = 12
XP = X2 + MW + 48; XQ = XP + PW + 48
def seq(n, x, y, w, h): return ''.join(simg(f'b_{n}_{i}.png', x, y + j * (h + G), w, h, 'ban') for j, i in enumerate((1, 3, 5)))
SPECS = [('Formats', '6 IAB sizes'), ('Loop', '6 seconds'), ('Weight', '~80 KB each'), ('Build', 'HTML5 · CSS animation')]
page(SIM_L, f"""
<div class="lp sim">
<div class="lp-k" style="left:96px;top:150px">Display system <i>·</i> 6 formats <i>·</i> HTML5 <i>·</i> motion file M06</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:60px">One system, <span class="l">every screen.</span></h2>
<p class="lp-p" style="left:1144px;top:156px;width:680px">One layout logic resized for every slot: the wide formats show everything at once; the thin mobile ones tell it in three beats &mdash; title, offer, call to action.</p>
{simg('b_120x600.png', X1, Y0, SW2, SH2, 'ban')}
{slab(X1, Y0 + SH2 + 12, SW2 + 40, '120 × 600', 'Skyscraper')}
{simg('b_728x90.png', X2, Y0, LW, LH, 'ban')}
{slab(X2, Y0 + LH + 12, 300, '728 × 90', 'Leaderboard')}
{simg('b_468x60.png', X2 + LW + 48, Y0, HW, HH, 'ban')}
{slab(X2 + LW + 48, Y0 + HH + 12, 300, '468 × 60', 'Banner')}
{simg('b_336x280.png', X2, YB, MW, MH, 'ban')}
{slab(X2, YB + MH + 12, 300, '336 × 280', 'Large rectangle')}
{seq('320x50', XP, YB, PW, PH)}
{slab(XP, YB + 3 * PH + 2 * G + 12, 320, '320 × 50', 'Mobile · title → offer → CTA')}
{seq('300x50', XQ, YB, QW, QH)}
{slab(XQ, YB + 3 * QH + 2 * G + 12, 320, '300 × 50', 'Mobile · title → offer → CTA')}
<div class="lp-meta" style="left:{XP}px;top:{YB + MH - 52}px">{''.join(f'<div><em>{a}</em><span>{b}</span></div>' for a, b in SPECS)}</div>
</div>
""", section=SIMSEC)

# M1 — the e-mail campaigns: seven mails, each its own campaign
MAILS = [('m01', 'De Regreso a Clases', 'School shoes · 18 instalments'),
         ('m02', 'Aniver Sale', 'Anniversary · 48 months'),
         ('m03', 'GetBeautyFull', 'Two beauty days'),
         ('m04', 'Beautyfest VIP', 'One-day VIP sale'),
         ('m05', 'adidas Originals', 'SL 72 &amp; Samba in-store event'),
         ('m06', 'Favoritos Credisiman', 'Furniture · card prices'),
         ('m07', 'Elizabeth Arden', 'Ceramide Retinol launch · RSVP')]
MG = 20; MSW = (1728 - 6 * MG) // 7; MSH = 600; MY = 330
page(SIM_L, f"""
<div class="lp sim">
<div class="lp-k" style="left:96px;top:150px">Siman <i>·</i> E-mail campaigns</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:60px">Landed in <span class="l">your inbox.</span></h2>
<p class="lp-p" style="left:96px;top:262px;width:1280px">Seven campaigns, seven mails &mdash; each one with its own look, from school shoes to a beauty launch, all built for a 600&nbsp;px inbox.</p>
<div class="sim-btn" style="left:1424px;top:196px">{FILM_ICON}Inbox film <b>M07</b></div>
{''.join(simg(f'{m}.jpg', 96 + i * (MSW + MG), MY, MSW, MSH, 'mail') for i, (m, a, b) in enumerate(MAILS))}
{''.join(f'<div class="sim-mcap" style="left:{96 + i * (MSW + MG)}px;top:{MY + MSH + 16}px;width:{MSW}px"><em>{i + 1:02d}</em><b>{a}</b><span>{b}</span></div>' for i, (m, a, b) in enumerate(MAILS))}
</div>
""", section=SIMSEC)

# K1 — Kiss Day (stories) and H1 — HONOR X Series (carousel): her pieces, untouched
def sside(x, y, w, items):
    return f'<div class="sim-side" style="left:{x}px;top:{y}px;width:{w}px">' + ''.join(f'<div><em>{a}</em>{b}</div>' for a, b in items) + '</div>'
KDH = 600; KDW = round(KDH * 1080 / 1920); KDG = 32
KDS = [('kd_36', 'Urban Decay', 'Face of the campaign'), ('kd_37', 'Lanc&ocirc;me', 'The lipstick line-up'), ('kd_38', 'Elizabeth Arden', 'Eight Hour set')]
page('css:background:linear-gradient(180deg,#FCE1E6 0%,#FFF1E3 55%,#F7CDD0 100%)', f"""
<div class="lp kd">
<div class="lp-k" style="left:96px;top:150px">Siman <i>·</i> Beauty <i>·</i> Kiss Day, April 13</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:60px">Three brands, <span class="kd-i">one kiss.</span></h2>
<p class="lp-p" style="left:1144px;top:156px;width:680px">Stories for Siman&rsquo;s Kiss Day: 20% off when a lipstick joins a purchase from the brand. One frame &mdash; pink-to-peach border, orbit line, serif &ldquo;kiss day&rdquo; &mdash; holds a face, a lipstick line-up or a skincare set.</p>
{''.join(simg(f'{src}.jpg', 96 + i * (KDW + KDG), 300, KDW, KDH, 'story') for i, (src, a, b) in enumerate(KDS))}
{sfilm('kd_film', 96 + 3 * (KDW + KDG), 300, KDW, KDH, 'M08')}
{''.join(f'<div class="sim-mcap" style="left:{96 + i * (KDW + KDG)}px;top:{300 + KDH + 16}px;width:{KDW}px"><em>{i + 1:02d}</em><b>{a}</b><span>{b}</span></div>' for i, (src, a, b) in enumerate(KDS + [('', 'Animated story', '9:16 · 0:14 · motion file M08')]))}
{sside(96 + 4 * (KDW + KDG) + 8, 300, 1824 - (96 + 4 * (KDW + KDG) + 8), [('Client', 'Siman'), ('Brands', 'Urban Decay · Lanc&ocirc;me · Elizabeth Arden'), ('Format', 'Instagram stories · animated story'), ('Offer', '20% off with a lipstick')])}
</div>
""", section=SIMSEC)

HS = 340; HG = 20
HOT = ['ho_25', 'ho_26', 'ho_27', 'ho_28', 'ho_29', 'ho_30', 'ho_24']
def hpos(k): return 96 + (k % 4) * (HS + HG), 290 + (k // 4) * (HS + HG)
page('css:background:radial-gradient(55% 70% at 78% 28%,#173B57 0%,rgba(23,59,87,0) 70%),#04090F', f"""
<div class="sp-kick" style="left:96px;top:150px">Siman <i>·</i> Tech <i>·</i> HONOR X Series</div>
<h2 class="ho-t" style="left:92px;top:184px">Five phones, <span>five moods.</span></h2>
{''.join(simg(f'{t}.jpg', *hpos(k), HS, HS, 'sq') for k, t in enumerate(HOT))}
{sfilm('ho_film', *hpos(7), HS, HS, 'M09').replace('class="mtag"', 'class="mtag tr"')}
<p class="ho-p" style="left:1556px;top:290px;width:268px">A seven-frame carousel for HONOR at Siman: an intro, five phones &mdash; each with its own colour, face and promo price &mdash; and an end card to siman.com.</p>
{sside(1556, 650, 268, [('Client', 'Siman · HONOR'), ('Format', 'Carousel 1:1 · 7 frames'), ('Motion', 'Animated post · 0:18'), ('Market', 'Guatemala')]).replace('class="sim-side"', 'class="sim-side dark"')}
""", section=SIMSEC)




impact = [('80+', 'assets per week'), ('4', 'countries per campaign'), ('6', 'banner sizes in one animated display system'), ('7', 'e-mail campaigns, each with its own look')]
im = ''.join(f'<div class="stat"><div class="num">{n}</div><p>{t}</p></div>' for n, t in impact)
page('bg_plain', f'''
<h1 class="xl pos" style="left:96px;top:150px"><b>Key impact</b><br><span class="light">at Siman.</span></h1>
<div class="stats">{im}</div>''', section='E-commerce &amp; Retail')

mark('branding_div')
# ---------- 02 Branding
divider('div_b', secnum('branding'), 'Branding.', 'Identities that don\'t only stand out — they communicate.', 'Branding', size=180)

# ----- Branding cases: Super Teicita · Nailsy Room · Kixon (her artwork cropped from her brand books, untouched)
def block(x, y, w, title, text):
    return f'<div class="sp-stack" style="left:{x}px;top:{y}px;width:{w}px"><h3>{title}</h3><p>{text}</p></div>'
def bart(src, x, y, w, h, cls=''):
    return f'<div class="lp-img {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url(assets/{src}.jpg)"></div>'
def bcap(x, y, w, num, text, sub=''):
    s = f'<span>{sub}</span>' if sub else ''
    return f'<div class="lp-cap" style="left:{x}px;top:{y}px;width:{w}px"><em>{num}</em><b>{text}</b>{s}</div>'
def bchip(x, y, w, color, name, hexv, sub=''):
    s = f'<small>{sub}</small>' if sub else ''
    return f'<div class="lp-chip" style="left:{x}px;top:{y}px;width:{w}px"><i style="background:{color}"></i><b>{name}</b><span>{hexv}</span>{s}</div>'
def bmeta(x, y, items, w=None):
    ww = f'width:{w}px;' if w else ''
    return f'<div class="lp-meta" style="left:{x}px;top:{y}px;{ww}">' + ''.join(f'<div><em>{k}</em><span>{v}</span></div>' for k, v in items) + '</div>'

TEI_G = 'css:background:#19532B'
TEI_L = 'css:background:#F6F4EC'
TSEC = 'Branding · Super Teicita'

mark('teicita')
# T1 — opener on the brand green: the story + the mascot seal (illustration made in collaboration)
page(TEI_G, f"""
<div class="sp-kick" style="left:96px;top:150px">Supermarket <i>·</i> El Salvador <i>·</i> Brand book</div>
<h2 class="sp-title" style="left:90px;top:190px;font-size:136px">Super <span style="color:#FFCA26">Teicita</span></h2>
{block(100, 372, 860, 'A supermarket with a grandmother&rsquo;s soul.', 'Super Teicita is born from a real person: Esther &mdash; lovingly called &ldquo;Teicita&rdquo; &mdash; a white-haired woman in a pink apron whose hands were always busy making something for others. In a market where chains compete on price and volume, the brand competes on warmth: every detail should feel like arriving at grandma&rsquo;s house.')}
<p class="tei-quote" style="left:100px;top:610px;width:860px">&ldquo;It&rsquo;s not just a supermarket. It&rsquo;s the place where someone was already waiting for you.&rdquo;</p>
<div class="sp-meta" style="left:100px;top:800px"><div><em>Type</em>Brand identity · Brand book</div></div>
<div class="sp-meta" style="left:470px;top:800px"><div><em>Logo illustration</em>In collaboration</div></div>
<div class="sp-art bleed" style="left:1104px;top:160px;width:720px;height:720px;background-image:url(assets/tei/seal_green.jpg)"></div>
<div class="tei-credit" style="left:1104px;top:900px;width:720px">Mascot seal <i>·</i> illustration in collaboration</div>
""", section=TSEC)

# T2 — logo system: two versions, monochromes, palette, type
TQ = 440; TM = (TQ - 24) // 2
page(TEI_L, f"""
<div class="lp tei">
<div class="lp-k" style="left:96px;top:150px">Logo system</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:64px">Two logos, <span class="l">one family.</span></h2>
<p class="lp-p" style="left:96px;top:270px;width:1180px">A typographic version for legal, institutional and large-format use, and a round seal with Teicita for the storefront, uniforms, packaging and the app &mdash; never side by side in the same space.</p>
{bart('tei/type_green', 96, 380, TQ, TQ)}
{bart('tei/seal_green', 560, 380, TQ, TQ)}
{bart('tei/type_black', 1024, 380, TM, TM)}{bart('tei/seal_black', 1024 + TM + 24, 380, TM, TM)}
{bart('tei/type_white', 1024, 380 + TM + 24, TM, TM, 'line')}{bart('tei/seal_white', 1024 + TM + 24, 380 + TM + 24, TM, TM, 'line')}
{bcap(96, 842, TQ, '01', 'Typographic', 'Legal · institutional · large format')}
{bcap(560, 842, TQ, '02', 'Seal with mascot', 'Storefront · uniforms · packaging · app')}
{bcap(1024, 842, TQ, '03', 'Monochrome', 'One-colour print and embroidery')}
{bchip(1532, 380, 292, '#19532B', 'Base green', '#19532B · PMS 5535 C', 'Freshness, nature, tradition')}
{bchip(1532, 532, 292, '#FFCA26', 'Accent yellow', '#FFCA26 · PMS 7548', 'Warmth, abundance, light')}
{bchip(1532, 684, 292, '#E8530A', 'Market orange', '#E8530A · PMS 1665 C', 'Energy, joy, market')}
{bmeta(96, 930, [('Logo typefaces', 'RL Aqva · Gill Sans Ultra Bold'), ('Text typeface', 'Century Gothic'), ('Slogan', '&ldquo;Aqu&iacute; siempre hay algo para vos.&rdquo;')])}
</div>
""", section=TSEC)

# T3 — applications: storefront, uniforms, bags, app + slogan tile
SW_ = 1009; SH_ = 695; SQ = 335; AY = 300
page(TEI_L, f"""
<div class="lp tei">
<div class="lp-k" style="left:96px;top:150px">Applications</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:64px">The brand <span class="l">in use.</span></h2>
<p class="lp-p" style="left:1128px;top:150px;width:696px">The seal leads wherever customers meet the brand &mdash; from the storefront and staff uniforms to kraft bags and Instagram.</p>
{bart('tei/store', 96, AY, SW_, SH_)}
{bart('tei/uniform', 96 + SW_ + 24, AY, SQ, SQ)}
{bart('tei/bags', 96 + SW_ + 24, AY + SQ + 25, SQ, SQ)}
{bart('tei/app', 96 + SW_ + 48 + SQ, AY, SQ, SQ)}
<div class="tei-slogan" style="left:{96 + SW_ + 48 + SQ}px;top:{AY + SQ + 25}px;width:{SQ}px;height:{SQ}px"><span>Slogan</span><b>&ldquo;Aqu&iacute; siempre hay algo para vos.&rdquo;</b><small>There&rsquo;s always something here for you.</small></div>
{bcap(96, AY + SH_ + 18, 600, '01', 'Storefront')}
{bcap(96 + SW_ + 24, AY + SH_ + 18, 700, '02', 'Uniforms · bags · Instagram')}
</div>
""", section=TSEC)

mark('nailsy')
# ----- Nailsy Room
NAI_L = 'css:background:#F5EEE7'
NSEC = 'Branding · Nailsy Room'
page(NAI_L, f"""
<div class="lp nai">
<div class="lp-k" style="left:96px;top:150px">Nail &amp; lash studio <i>·</i> San Salvador</div>
<h2 class="lp-t" style="left:92px;top:186px;font-size:96px">Nailsy Room</h2>
<p class="nai-sub" style="left:96px;top:300px">Your space, your moment.</p>
<p class="lp-p" style="left:96px;top:372px;width:560px">A boutique nail and lash studio on Calle al Volc&aacute;n that feels like a room of your own: refined in the details, warm in the way it treats you. Fine, fresh, flirty and detail-driven &mdash; girly with elegance, never childish or out of reach.</p>
{bmeta(96, 940, [('Type', 'Brand identity'), ('Deliverables', 'Brand book · Logo · Isotype')], w=560)}
{bart('nai/cover', 720, 150, 1104, 621)}
{bart('nai/neg_band', 720, 795, 540, 225)}
{bart('nai/slogan_band', 1284, 795, 540, 225)}
</div>
""", section=NSEC)

NVW = 1104; NVH = round(NVW * 2287 / 3001)
page(NAI_L, f"""
<div class="lp nai">
<div class="lp-k" style="left:96px;top:150px">Logo system</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:60px">Lowercase, serif,<br><span class="l">sparkle.</span></h2>
<p class="lp-p" style="left:96px;top:340px;width:560px">Lowercase for closeness, a high-contrast serif for elegance, coffee and pink so <i>nailsy</i> and <i>room</i> read without a space &mdash; and the sparkles as a signature: they recall freshly finished nails and work alone as isotype, seal and graphic resource.</p>
{bart('nai/isotype', 96, 560, 220, 220)}
<div class="lp-cap" style="left:340px;top:640px;width:300px"><em>Isotype</em><b>The sparkles</b><span>Profile picture · stickers · seal</span></div>
{bchip(96, 820, 100, '#785231', 'Coffee', '#785231')}
{bchip(211, 820, 100, '#996966', 'Dusty rose', '#996966')}
{bchip(326, 820, 100, '#E1D4C8', 'Nude', '#E1D4C8')}
{bchip(441, 820, 100, '#F2D9D5', 'Light pink', '#F2D9D5')}
{bchip(556, 820, 100, '#F5EEE7', 'Cream', '#F5EEE7')}
{bart('nai/versions', 720, 150, NVW, NVH)}
</div>
""", section=NSEC)

mark('kixon')
# ----- Kixon — graphic line taken from the Kixon Brand HQ (Notion): logo system v1.0, palette, combinations
KIX_B = 'css:background:#2E4C8C'
KIX_L = 'css:background:#FFF3E1'
XSEC = 'Branding · Kixon'
def ktile(x, y, w, h, bg, fg, phrase, name, use, border=False, capc=None):
    b = ' line' if border else ''
    cc = f' style="color:{capc}"' if capc else ''
    return (f'<div class="kx-tile{b}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{bg};color:{fg}">'
            f'<b>{phrase}</b><span{cc}><em>{name}</em>{use}</span></div>')
KTW = (1728 - 4 * 24) // 5
page(KIX_B, f"""
<div class="sp-kick" style="left:96px;top:150px">Sneakers <i>·</i> Streetwear <i>·</i> El Salvador</div>
<h2 class="sp-title kx-title" style="left:90px;top:186px">Kixon</h2>
{block(100, 400, 820, 'Curated. Exclusive. Yours.', 'A digital-first store that brings exclusive sneakers to El Salvador &mdash; originals, always. The identity is built to read as real streetwear: curated, never mass-produced, with every drop treated as an event.')}
<div class="kx-img" style="left:1040px;top:170px;width:784px;height:298px;background-image:url(assets/kix/cover.png)"></div>
<div class="kx-cap" style="left:1040px;top:486px;width:784px"><em>01</em>Logo in use <span>Red wordmark + hand-written signature · Facebook cover</span></div>
{ktile(96, 640, KTW, 340, '#2E4C8C', '#FA2D1A', 'No es hype. Es criterio.', 'Principal', 'Red on Kixon Blue', True, '#FFF3E1')}
{ktile(96 + (KTW + 24), 640, KTW, 340, '#FFF3E1', '#FA2D1A', 'Curado. Exclusivo. Tuyo.', 'Light', 'Red on Warm Cream')}
{ktile(96 + 2 * (KTW + 24), 640, KTW, 340, '#0F0F0F', '#FA2D1A', 'Ya lleg&oacute; lo que nunca llegaba.', 'Night drop', 'Red on black')}
{ktile(96 + 3 * (KTW + 24), 640, KTW, 340, '#1a2e57', '#FFF3E1', 'En Kixon compr&aacute;s con certeza.', 'Support', 'Cream on blue')}
{ktile(96 + 4 * (KTW + 24), 640, KTW, 340, '#FA2D1A', '#FFFFFF', 'Originales. Siempre.', 'Accent', 'White on red')}
""", section=XSEC)

def ramp(x, y, label, steps):
    cells = ''.join(f'<div><i style="background:{c}"></i><span>{n}<br>{c}</span></div>' for n, c in steps)
    return f'<div class="kx-ramp" style="left:{x}px;top:{y}px"><b>{label}</b>{cells}</div>'
page(KIX_L, f"""
<div class="lp kix">
<div class="lp-k" style="left:96px;top:150px">Colour system · v1.0</div>
<h2 class="lp-t" style="left:92px;top:184px;font-size:64px">50 · 35 · <span class="l">15.</span></h2>
<p class="lp-p" style="left:96px;top:270px;width:860px">Kixon Blue is the canvas, Kixon Red is saved for the logo, prices and calls to action, and Warm Cream gives the layout room to breathe. Never all three at full strength in one layout; no effects, shadows or gradients on the logo.</p>
<div class="kx-bar" style="left:96px;top:400px;width:1728px">
  <div style="flex:50;background:#2E4C8C;color:#FFF3E1"><b>Kixon Blue</b><span>#2E4C8C · 50% · canvas</span></div>
  <div style="flex:35;background:#FA2D1A;color:#FFFFFF"><b>Kixon Red</b><span>#FA2D1A · 35% · logo &amp; CTAs</span></div>
  <div style="flex:15;background:#FFF3E1;color:#2E4C8C;box-shadow:inset 0 0 0 1.5px rgba(46,76,140,.25)"><b>Warm Cream</b><span>#FFF3E1 · 15%</span></div>
</div>
{ramp(96, 600, 'Blue', [('Dark', '#1a2e57'), ('Base', '#2E4C8C'), ('Mid', '#5a78b8'), ('Light', '#a8bcd8'), ('Tint', '#dce5f0')])}
{ramp(96, 735, 'Red', [('Dark', '#8c1208'), ('Base', '#FA2D1A'), ('Mid', '#fc6b5e'), ('Light', '#fda9a3'), ('Tint', '#fee4e2')])}
{ramp(96, 870, 'Cream', [('Dark', '#c4a882'), ('Mid', '#e8d4b8'), ('Light', '#f5e8d0'), ('Base', '#FFF3E1'), ('Tint', '#fffaf5')])}
<div class="kx-type" style="left:1000px;top:600px;width:824px">
  <div><em>Display typeface</em><b class="brick">Brick</b><span>Headlines, drops, prices</span></div>
  <div><em>Text typeface</em><b class="inter">Inter</b><i class="inter-s">Aa Bb Cc 0123</i><span>Captions, product info, UI</span></div>
</div>
{bmeta(1000, 900, [('Role', 'Creative direction · Brand identity'), ('System', 'Digital v1.0 · 2026')])}
</div>
""", section=XSEC)

# K3 — Kixon in use: the Cow Print Samba drop (her pieces, untouched) + the sticker set
def kimg(src, x, y, w, h, cls=''):
    return f'<div class="kx-img {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url(assets/kix/{src})"></div>'
KH = 570
KP = [('post_drop.jpg', 1080 / 1350, 'Drop post', '4:5 · feed'),
      ('post_ultima.jpg', 1.0, 'Last unit', '1:1 · Fiestas Agostinas'),
      ('story_ultima.jpg', 1080 / 1920, 'Last unit', '9:16 · story'),
      ('story_no2.jpg', 1080 / 1913, 'No. 2 of the year', '9:16 · story')]
KWS = [round(KH * r) for _, r, _, _ in KP]
KG = (1728 - sum(KWS)) / 3
kx_row, kx_caps, xx = '', '', 96.0
for i, ((src, r, a, b), w) in enumerate(zip(KP, KWS)):
    kx_row += kimg(src, round(xx), 330, w, KH, 'post')
    kx_caps += f'<div class="kx-cap" style="left:{round(xx)}px;top:{330 + KH + 16}px;width:{w}px"><em>{i + 2:02d}</em>{a} <span>{b}</span></div>'
    xx += w + KG
KST = [('st_fire.png', 'Fire'), ('st_star.png', 'Spark'), ('st_truck.png', 'Delivery')]
page('css:background:#0F0F0F', f"""
<div class="sp-kick" style="left:96px;top:150px">Social <i>·</i> Cow Print Samba drop <i>·</i> Fiestas Agostinas</div>
<h2 class="kx-h" style="left:92px;top:184px">Every drop <span>is an event.</span></h2>
<p class="kx-p" style="left:96px;top:262px;width:980px">One sneaker, four formats. The red ticket tags &mdash; DROP, &Uacute;LTIMA &mdash; and the signature close every piece.</p>
<div class="kx-stk" style="left:1300px;top:150px;width:524px">{''.join(f'<figure><img src="assets/kix/{f}" alt=""><figcaption>{n}</figcaption></figure>' for f, n in KST)}</div>
{kx_row}
{kx_caps}
""", section=XSEC)



mark('lebetique')

def lbt(src, x, y, w, h, label, pos):
    return (f'<div class="lb-tile" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url(assets/lb/{src});background-position:{pos}">'
            f'<span>{label}</span></div>')

page('bg_plain_m', f'''
<div class="lb-logo" style="left:370px;top:305px;width:1180px;height:270px"></div>
{dots(['#5E8597', '#F3E5C3', '#F2F2F2', '#4A4A4A'], 1740, 290)}
<div class="rule" style="left:96px;top:800px;width:1728px"></div>
<div class="foot-text" style="left:96px;top:830px;width:1728px">
  <div><h3><b>Branding</b> <span class="light">LeBetique</span></h3>
  <p class="body">LeBetique renewed its visual identity to capture the sophistication and modernity of a boutique for women. The new system combines elegant, timeless elements with a contemporary touch.</p></div>
  {meta([('Type', 'Brand identity'), ('Deliverables', 'Logo · Pattern · Packaging · Merch · Stickers')])}
</div>''', section='Branding · LeBetique')

page('bg_plain', f'''
{lbt('symbol.png', 96, 150, 453, 425, 'Symbol', 'center')}
{lbt('pattern.png', 96, 595, 453, 425, 'Pattern', 'center')}
{lbt('boxes.jpg', 569, 150, 640, 870, 'Packaging', '46% 40%')}
{lbt('tote.jpg', 1229, 150, 595, 425, 'Tote', '50% 45%')}
{lbt('stickers.jpg', 1229, 595, 595, 425, 'Stickers', '45% 40%')}
''', section='Branding · LeBetique')


mark('adv_div')
# ---------- 03 Advertising
divider('div_p', secnum('adv'), 'Advertising.', 'Campaigns for different brands, designed to stand out and connect.', 'Advertising', size=170, arrow=False)

mark('krispy')
# ----- Krispy Kreme Panamá — sleeve + social (her artwork cropped from the presentation, untouched)
KSEC = 'Advertising · Krispy Kreme'
def cap(x, y, w, text, sub='', num=''):
    n = f'<em>{num}</em>' if num else ''
    s = f'<span class="en">{sub}</span>' if sub else ''
    return f'<div class="sp-cap" style="left:{x}px;top:{y}px;width:{w}px">{n}<span>{text}</span>{s}</div>'
AK = 'assets/kk/'
def kart(src, x, y, w, h, cls=''):
    return f'<div class="sp-art {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({AK}{src}.jpg)"></div>'
KBW = 1728; KBH = round(KBW * 420 / 1822); KBY = 362
def kz(c0, c1, num, name, sub):
    # zone given in sleeve-artwork pixels (1822 wide) -> page px
    x0 = 96 + round(c0 * KBW / 1822); x1 = 96 + round(c1 * KBW / 1822)
    yz = KBY + KBH + 22
    return (f'<div class="kk-z" style="left:{x0}px;top:{yz}px;width:{x1 - x0}px"></div>'
            f'<div class="kk-l" style="left:{(x0 + x1) // 2}px;top:{yz + 26}px"><em>{num}</em><b>{name}</b><span>{sub}</span></div>')
KSW = lambda c: f'<i class="kk-sw" style="background:{c}"></i>'

page('bg_plain_m', f'''
<div class="center-head" style="top:112px">
  {STARS}
  <h2 class="md"><span class="light">Packaging sleeve</span> <b>Krispy Kreme Panamá</b></h2>
  <p class="body">Designed for Krispy Kreme's doughnut packaging to celebrate Panama's national holidays — festive, proud and full of local symbols.</p>
</div>
{kart('sleeve', 96, KBY, KBW, KBH, 'flat')}
{kz(200, 660, '01', 'Canal &amp; skyline', 'Ship, towers &amp; fireworks')}
{kz(665, 785, '02', 'Casco Viejo', 'Colonial old town')}
{kz(795, 1025, '03', 'The seal', 'Felices Fiestas Patrias')}
{kz(1035, 1280, '04', 'Heritage &amp; islands', 'Old towers &amp; palm isles')}
{kz(1305, 1705, '05', 'Nature', 'Mountains, eagle &amp; golden frog')}
<div class="kk-meta" style="top:930px">{meta([('Client', 'Krispy Kreme Panamá'), ('Application', 'Doughnut box sleeve'), ('Year', '2021'), ('Palette', KSW('#005C9D') + KSW('#ED4D4B') + KSW('#FFFFFF'))])}</div>
''', section=KSEC)

KPH = 800; KPW = round(KPH * 679 / 966); KX2 = 1824 - KPW; KX1 = KX2 - 40 - KPW
page('bg_plain', f'''
<div class="col-text kk-col" style="left:96px;top:338px;width:{KX1 - 96 - 56}px">
  <h2 class="md"><b>Krispy Kreme</b><br><span class="light">Social posts</span></h2>
  <p class="body">Instagram content for the “Mes de la Patria” campaign and the launch of the new Mini Doughnuts — the patriotic sleeve, now on the box.</p>
  {meta([('Client', 'Krispy Kreme Panamá'), ('Format', 'Instagram feed'), ('Year', '2021')])}
</div>
{kart('post1', KX1, 160, KPW, KPH, 'kk-ig')}
{kart('post2', KX2, 160, KPW, KPH, 'kk-ig')}
{cap(KX1, 986, KPW, 'Product launch', 'Minis box with the sleeve', '01')}
{cap(KX2, 986, KPW, 'Key visual', '“Small like my Panama, big like its people”', '02')}
''', section=KSEC)

mark('cubalibre')
# ----- Cuba Libre case study — presentation after "Sodapik" (English; original artwork untouched)
CL_AQUA = "css:background:radial-gradient(120% 90% at 78% 30%, #2BC6E8 0%, #1398CF 30%, #0C5FA6 62%, #0A2F6B 100%)"
A3 = 'assets/cl3/'
def col2(x, y, w, a, b):
    return (f'<div class="sp-col2" style="left:{x}px;top:{y}px;width:{w}px">'
            f'<div><h3>{a[0]}</h3><p>{a[1]}</p></div><div><h3>{b[0]}</h3><p>{b[1]}</p></div></div>')
def block(x, y, w, title, text):
    return f'<div class="sp-stack" style="left:{x}px;top:{y}px;width:{w}px"><h3>{title}</h3><p>{text}</p></div>'
def art(src, x, y, w, h, cls=''):
    return f'<div class="sp-art {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({A3}{src}.jpg)"></div>'
SEC = 'Advertising · Cuba Libre'

# CL1 — opener: the brand's own colour, title, intro, the fridge header as the product line-up
page(CL_AQUA, f"""
<div class="sp-kick" style="left:96px;top:150px">Point of sale <i>·</i> Out-of-home <i>·</i> Social</div>
<h2 class="sp-title" style="left:90px;top:186px">Cuba Libre</h2>
{block(100, 380, 760, 'Fórmula Original, Panama.', "Artwork for the brand's three ready-to-drink cocktails — Piña Colada, Mojito and Rum &amp; Cola — for its 30th anniversary.")}
<div class="sp-meta" style="left:1000px;top:392px"><div><em>Client</em>Cuba Libre Panamá</div><div><em>Role</em>Graphic design</div></div>
<div class="sp-meta" style="left:1330px;top:392px"><div><em>Deliverables</em>Fridge header · Side panels<br>Cooler wrap · Billboard · Social</div></div>
{art('banner', 96, 610, 1728, 415)}
{cap(96, 1036, 900, 'Fridge header', '4:1')}
""", section=SEC)

# CL2 — the strategy, with the creative line as a big quote
page('bg_plain_m', f"""
{col2(96, 160, 1560,
  ('The insight.', "In Panama's heat people choose with their eyes: in a fridge full of competitors, the can that looks coldest wins the impulse buy."),
  ('The idea.', 'Sell the sensation of cold — frost, condensation, splash and the fruit of each flavor — and keep the can as the hero of every piece.'))}
<div class="sp-quote" style="left:90px;top:640px">“Sell the cold,<br>not the can.”</div>
{cap(100, 918, 600, 'Creative line')}
""", section=SEC)

# CL3 — the pieces, flat, side by side
H = 840
pcs = [('cooler', 880/1700), ('lateral_nevera', 479/1700), ('lateral_refri', 479/1700), ('poster2', 283/980)]
x = 96; row = ''
for i, (n, r) in enumerate(pcs, 1):
    w = round(H*r); row += art(n, x, 150, w, H, 'flat') + f'<div class="sp-num" style="left:{x}px;top:{150+H+14}px">0{i}</div>'; x += w + 36
page('bg_plain', f"""
{row}
{block(1420, 150, 404, 'The pieces.', "Artwork designed for Cuba Libre Panamá and printed on store fridges, coolers and billboards — inspired by the brand's fresh, authentic spirit.")}
<div class="sp-list" style="left:1420px;top:760px">
  <div><em>01</em><span>Cooler wrap</span></div>
  <div><em>02</em><span>Fridge side panel</span><span class="en">505 × 1792 mm</span></div>
  <div><em>03</em><span>Fridge side panel</span><span class="en">505 × 1792 mm</span></div>
  <div><em>04</em><span>Vertical poster</span></div>
</div>
""", section=SEC)

# CL4 — the can, annotated
notes = [((500, 276), 360, '01', '30th anniversary seal', 'The anniversary as a seal of trust.'),
         ((548, 492), 500, '02', 'Wordmark', 'Cuba in red, Libre in navy — readable from across the aisle.'),
         ((566, 646), 640, '03', 'Flavor', 'Each flavor lives inside the gold triangle.'),
         ((612, 752), 780, '04', 'Condensation', 'Drops on the aluminium: you see the cold before you touch it.')]
svg = '<svg class="sp-lines" viewBox="0 0 1920 1080">' + ''.join(
    f'<line x1="{px}" y1="{py}" x2="1000" y2="{ty+16}"/><circle cx="{px}" cy="{py}" r="7"/>' for (px, py), ty, *_ in notes) + '</svg>'
ann = ''.join(f'<div class="sp-note" style="top:{ty}px"><em>{n}</em><div><b>{t}</b><span>{d}</span></div></div>' for _, ty, n, t, d in notes)
page('bg_plain_z', f"""
{art('can', 0, 0, 960, 1080, 'bleed')}
{svg}
{block(1016, 150, 640, 'The can.', 'The real product, shot and retouched — the cold has to show before you touch it.')}
{ann}
""", section=SEC)

# CL5 — in context: door wrap and billboard
page('bg_plain_m', f"""
{block(96, 150, 560, 'At the point of sale.', 'One key visual scaled from the fridge to the street, so the brand is recognized at every step of the purchase.')}
{art('fridge', 896, 140, 451, 860)}
{art('billboard', 1373, 140, 451, 860)}
{cap(896, 1014, 451, 'Door wrap', num='01')}
{cap(1373, 1014, 451, 'Billboard', num='02')}
""", section=SEC)

# CL6 — on Instagram: story, feed post, profile
ICON = {'heart': '<path d="M12 21s-7.5-4.6-9.6-9.2C1 8.6 3 5 6.6 5c2.1 0 3.6 1.2 5.4 3.2C13.8 6.2 15.3 5 17.4 5 21 5 23 8.6 21.6 11.8 19.5 16.4 12 21 12 21z"/>',
        'chat': '<path d="M20.5 12a8.5 8.5 0 1 1-3.4-6.8 8.5 8.5 0 0 1 3.4 6.8zm0 0-.9 5.6 1.4 2.9-3.4-.8"/>',
        'send': '<path d="M22 3 9.5 13.2M22 3l-7 18-3.5-7.8L3 10z"/>',
        'save': '<path d="M19 21l-7-5-7 5V4h14z"/>'}
def ico(n): return f'<svg viewBox="0 0 24 24">{ICON[n]}</svg>'
handle = '<div class="ig-user"><i style="background-image:url(' + A3 + 'avatar.jpg)"></i><b>cubalibre</b><small>Panama</small></div>'
grid = ''.join(f'<i style="background-image:url({A3}t{k}.jpg)"></i>' for k in range(1, 10))
ph_story = (f'<div class="sp-phone" style="left:640px;top:170px"><div class="sp-screen" style="background-image:url({A3}story_9x16.jpg);background-size:cover;background-position:center">'
            f'<div class="ig-bars"><i class="on"></i><i></i><i></i></div>{handle}</div></div>')
ph_feed = (f'<div class="sp-phone" style="left:1052px;top:170px"><div class="sp-screen dark">'
           f'<div class="ig-top">{handle}</div><div class="ig-post" style="background-image:url({A3}feed_4x5.jpg)"></div>'
           f'<div class="ig-act">{ico("heart")}{ico("chat")}{ico("send")}<span></span>{ico("save")}</div>'
           f'<p class="ig-cap"><b>cubalibre</b> Ice-cold since 1991. Piña Colada, Mojito and Rum &amp; Cola.</p></div></div>')
ph_prof = (f'<div class="sp-phone" style="left:1464px;top:170px"><div class="sp-screen dark">'
           f'<div class="ig-prof"><i style="background-image:url({A3}avatar.jpg)"></i><div><b>cubalibre</b><span>Fórmula Original · Panama</span></div></div>'
           f'<div class="ig-grid">{grid}</div></div></div>')
page('bg_plain', f"""
{block(96, 150, 470, 'On social.', 'The key visual adapted to Instagram in three formats — 9:16 story, 4:5 and 1:1 feed — without changing the original art.')}
{ph_story}{ph_feed}{ph_prof}
{cap(640, 934, 360, 'Story', '9:16', '01')}
{cap(1052, 934, 360, 'Feed', '4:5', '02')}
{cap(1464, 934, 360, 'Profile', '1:1 &amp; 3:4', '03')}
""", section=SEC)

mark('loccitane')
# ----- L'Occitane en Provence — "The new route", El Salvador (same Sodapik-style system; original artwork untouched)
AL = 'assets/loc/'
LSEC = "Advertising · L'Occitane"
def lart(src, x, y, w, h, cls=''):
    return f'<div class="sp-art {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({AL}{src}.jpg)"></div>'

# L1 — the original cover, full bleed
page('css:background:#FEBF3D', lart('cover', 0, 0, 1920, 1080, 'bleed'), header=False)

# L2 — brief, idea, campaign line
page('bg_plain_m', f"""<div class="loc">
{col2(96, 160, 1560,
  ('The brief.', "Announce L'Occitane's new route in El Salvador — two stops, at Piazza Centrale in Tuscania (16 December) and Plaza Madero in Santa Elena (18 December) — and send followers to @loccitanesv."),
  ('The idea.', "A hand-illustrated road trip from Provence: the L'Occitane van, loaded with flowers and luggage, drives through fields of lavender, poppies and chamomile — the brand's botanicals turned into a journey."))}
<div class="sp-quote" style="left:90px;top:640px">“Follow<br>the route.”</div>
{cap(100, 918, 600, 'Campaign line')}
<div class="sp-meta" style="left:1330px;top:700px"><div><em>Client</em>L'Occitane en Provence · El Salvador</div><div><em>Role</em>Illustration · Graphic design · Motion</div><div><em>Year</em>2022</div></div>
</div>""", section=LSEC)

# L3 — the system: palette as full bands + the two typefaces
bands = [('Sunflower', '#FEBF3D', '#001868'), ('Provence navy', '#001868', '#fff'), ('Peach', '#FFD2B7', '#001868'),
         ('Olive', '#655D1E', '#fff'), ('Terracotta', '#D26E32', '#fff')]
bd = ''.join(f'<div style="background:{c};color:{t}"><b>{n}</b><span>{c}</span></div>' for n, c, t in bands)
page('bg_plain', f"""<div class="loc">
<div class="loc-bands" style="left:96px;top:150px;width:960px;height:840px">{bd}</div>
{block(1120, 150, 704, 'The system.', 'A warm palette taken from a Provence summer — sunflower, lavender fields, peach skies — with Cinzel Decorative for accents and Gotham Light for everything else.')}
<div class="lt-card" style="left:1120px;top:420px;width:557px;height:240px;background-image:url({AL}type_cinzel.jpg)"></div>
{cap(1120, 672, 557, 'Cinzel Decorative', 'Accents')}
<div class="lt-card" style="left:1120px;top:740px;width:369px;height:240px;background-image:url({AL}type_gotham.jpg)"></div>
{cap(1120, 992, 369, 'Gotham Light', 'Body text')}
</div>""", section=LSEC)

# L4 — the key visual, full bleed
page('css:background:#FFD2B7', lart('kv', 0, 0, 1920, 1080, 'bleed'), header=False)

# L5 — the stories on Instagram
def lhandle():
    return f'<div class="ig-user"><i style="background-image:url({AL}avatar.jpg)"></i><b>loccitanesv</b><small>El Salvador</small></div>'
def lstory(x, src, on):
    bars = ''.join(f'<i class="{"on" if k <= on else ""}"></i>' for k in range(3))
    return (f'<div class="sp-phone" style="left:{x}px;top:170px"><div class="sp-screen" style="background-image:url({AL}{src}.jpg);background-size:cover;background-position:center">'
            f'<div class="ig-bars">{bars}</div>{lhandle()}</div></div>')
page('bg_plain', f"""<div class="loc">
{block(96, 150, 470, 'On Instagram.', 'Three stories announce each stop of the route and invite followers to come along on @loccitanesv.')}
{lstory(640, 'story1', 0)}{lstory(1052, 'story2', 1)}{lstory(1464, 'story3', 2)}
{cap(640, 934, 360, 'Tuscania', '16 Dec', '01')}
{cap(1052, 934, 360, 'Follow the route', num='02')}
{cap(1464, 934, 360, 'Santa Elena', '18 Dec', '03')}
</div>""", section=LSEC)

mark('sesderma')
# ----- Sesderma — Women's Day mini campaign (SV · CR · GT) + Repaskin stands for Spain (same Sodapik-style system)
AS = 'assets/ses/'
SSEC = 'Advertising · Sesderma'
SES_VIOLET = "css:background:radial-gradient(120% 95% at 78% 28%, #9A78D6 0%, #6B4BAE 34%, #3F2878 66%, #1E1240 100%)"
def sart(src, x, y, w, h, cls=''):
    return f'<div class="sp-art {cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({AS}{src}.jpg)"></div>'

# SES1 — opener
page(SES_VIOLET, f"""<div class="ses">
<div class="sp-kick" style="left:96px;top:150px">Social <i>·</i> Motion <i>·</i> Retail 3D</div>
<h2 class="sp-title" style="left:90px;top:186px">Sesderma</h2>
{block(100, 380, 820, "Women's Day, three countries.", "A mini campaign for International Women's Day — regional promos for El Salvador, Costa Rica and Guatemala — and the brand's butterfly built in 3D for its stands in Spain.")}
<div class="sp-meta" style="left:100px;top:640px"><div><em>Client</em>Sesderma</div><div><em>Role</em>Art direction · Graphic design<br>Motion · 3D</div></div>
<div class="sp-meta" style="left:470px;top:640px"><div><em>Markets</em>El Salvador · Costa Rica<br>Guatemala · Spain</div><div><em>Deliverables</em>Story · Feed · Greeting<br>Stand design</div></div>
{sart('post', 1064, 150, 760, 760)}
{cap(1064, 926, 760, '8 March greeting', '1:1')}
</div>""", section=SSEC)

# SES2 — the strategy
page('bg_plain_m', f"""<div class="ses">
{col2(96, 160, 1560,
  ('The brief.', "Turn Women's Day into sales in pharmacies across Central America with one regional promo for El Salvador, Costa Rica and Guatemala: buy two Sesderma products and enter the draw for one of three product baskets — run with local partners such as Galavista in Guatemala. The existing pieces worked, but looked dated."),
  ('The idea.', "Give the brand's own symbol wings. Butterflies take off from behind the products, cross the type and land on the cream, while bold Montserrat type and a clear hierarchy put the prize first."))}
<div class="sp-quote" style="left:90px;top:640px">“Celebrate<br>your story.”</div>
{cap(100, 918, 900, 'Campaign line', 'Escuchamos tu piel, celebramos tu historia.')}
<div class="sp-meta" style="left:1330px;top:680px"><div><em>Promo</em>Buy 2 · win 1 of 3 baskets</div><div><em>Markets</em>El Salvador · Costa Rica · Guatemala</div><div><em>Type</em>Montserrat</div></div>
</div>""", section=SSEC)

# SES3 — the pieces, laid out like the motion page: one lilac canvas, the three pieces at one height
MOTION_URL = 'https://claude.ai/artifact/4eGkM9iFpy93H594ztsB44'
SES_LILAC = "css:background:linear-gradient(180deg,#E2D5F2 0%,#EFE7F8 40%,#EFE7F8 100%)"
SPLAY = ('<svg class="vplay" viewBox="0 0 96 96"><circle cx="48" cy="48" r="46" fill="rgba(255,255,255,.9)"/>'
         '<path d="M40 31 L67 48 L40 65Z" fill="#9B2A5E"/></svg>')
def reel(items, x, y, h, gap=24):
    out, cx = '', x
    for src, ratio, name, spec, prog, code in items:
        w = round(h * ratio)
        out += (f'<div class="lv" style="left:{cx}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({AS}{src}.jpg)">{mtag(code)}</div>'
                f'<div class="ltl" style="left:{cx}px;top:{y + h + 12}px;width:{w}px"><i style="width:{prog}%"></i></div>'
                f'<div class="lcap" style="left:{cx}px;top:{y + h + 26}px;width:{w}px"><b>{name}</b><span>{spec}</span></div>')
        cx += w + gap
    return out
H3 = 690
page(SES_LILAC, f"""<div class="lil">
<h2 class="ltitle" style="left:96px;top:108px">Sesderma · 8 de marzo</h2>
<p class="llede" style="left:96px;top:192px;width:900px">Women's Day mini campaign: regional promos for El Salvador, Costa Rica and Guatemala, and the Repaskin stand for Spain.</p>
<div class="lbtn" style="right:96px;top:168px">{FILM_ICON}Motion files <b>M19&ndash;M21</b></div>
{reel([('story', 9/16, 'Promo story', '9:16 · 0:15 · Guatemala', 62, 'M19'), ('feed', 4/5, 'Promo feed post', '4:5 · 0:10', 48, 'M20'), ('post', 1, '8 March greeting', '1:1 · 0:08', 74, 'M21')], 96, 292, H3)}
</div>""", section=SSEC)

# SES5 — Spain: the Repaskin stand, as on the motion page — render beside the technical views and the model
RC = 503; RW = 1728 - 30 - RC; RH = round(RW * 756 / 1344); TH = round(RC * 756 / 1344); BH = RH - TH - 46
page(SES_LILAC, f"""<div class="lil">
<h2 class="ltitle s" style="left:96px;top:118px">Repaskin stand · Spain</h2>
<p class="llede" style="left:96px;top:190px;width:1300px">The brand's butterfly as a 3.50 × 2.50 m stand: a wooden ring, a butterfly of white roses, a showcase for the range and a branded tote. Technical views at 1:25 for production; modelled and rendered in Blender.</p>
<div class="lv img" style="left:96px;top:280px;width:{RW}px;height:{RH}px;background-image:url({AS}stand_render.jpg)"></div>
<div class="lcap" style="left:96px;top:{280 + RH + 14}px;width:{RW}px"><b>Render</b><span>Blender</span></div>
<div class="lv img" style="left:{96 + RW + 30}px;top:280px;width:{RC}px;height:{TH}px;background-image:url({AS}stand_tech.jpg)"></div>
<div class="lcap" style="left:{96 + RW + 30}px;top:{280 + TH + 12}px;width:{RC}px"><b>Technical views</b><span>Scale 1:25</span></div>
<div class="lv img" style="left:{96 + RW + 30}px;top:{280 + TH + 46}px;width:{RC}px;height:{BH}px;background-image:url({AS}stand_blender.jpg)"></div>
<div class="lcap" style="left:{96 + RW + 30}px;top:{280 + RH + 14}px;width:{RC}px"><b>The model</b><span>Blender</span></div>
</div>""", section=SSEC)

mark('motion_div')
# ---------- 04 3D & Motion
divider('div_m', secnum('motion'), '3D &amp;<br>Motion.', 'Brand animations, 3D animation and photoreal product renders.', '3D &amp; Motion', size=180)

MSEC_L = "3D &amp; Motion · L'Occitane"
MSEC_S = '3D &amp; Motion · Sesderma'

mark('loc_motion')
# ----- Motion: brand animations (moved here from Advertising)
# L6 — in motion: the horizontal route + the three stories (frames from Andrea's animation)
VPLAY = ('<svg class="vplay" viewBox="0 0 96 96"><circle cx="48" cy="48" r="46" fill="rgba(255,255,255,.86)"/>'
         '<path d="M40 31 L67 48 L40 65Z" fill="#001868"/></svg>')
# paste the published links here (Behance / Vimeo / Drive) and the frames become clickable in the PDF
_LOC = 'https://claude.ai/artifact/4eGkM9iFpy93H594ztsB44#loccitane'
VIDEO_LINKS = {k: _LOC for k in ('m_wide', 'm_story1', 'm_story2', 'm_story3', 'm_full', 'm_4x5', 'm_1x1')}
VIDEO_LINKS.update({k: _LOC.replace('#loccitane', '#suiza') for k in ('sz_recap', 'sz_week')})
VCODE = {'m_wide': 'M10', 'm_story1': 'M11', 'm_story2': 'M12', 'm_story3': 'M13', 'm_full': 'M14',
         'm_4x5': 'M15', 'm_1x1': 'M16', 'sz_recap': 'M17', 'sz_week': 'M18'}
def vid(x, y, w, h, src):
    return (f'<div class="vid" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;'
            f'background-image:url({AL}{src}.jpg)">{mtag(VCODE[src])}</div>')
page('bg_plain_m', f"""<div class="loc">
{block(96, 150, 820, 'L&rsquo;Occitane in motion.', 'The three stops, animated as stories — then joined side by side into one horizontal route for screens.')}
{vid(96, 380, 850, 478, 'm_wide')}
{vid(970, 380, 269, 478, 'm_story1')}
{vid(1263, 380, 269, 478, 'm_story2')}
{vid(1556, 380, 269, 478, 'm_story3')}
{cap(96, 874, 850, 'The route · horizontal screen', '16:9 · 0:11', '01')}
{cap(970, 874, 269, 'Tuscania', '9:16 · 0:07', '02')}
{cap(1263, 874, 269, 'Follow the route', '0:06', '03')}
{cap(1556, 874, 269, 'Santa Elena', '0:07', '04')}
</div>""", section=MSEC_L)

# L7 — every format: the full story re-framed for the feed
page('bg_plain', f"""<div class="loc">
{block(96, 150, 760, 'L&rsquo;Occitane in every format.', 'The full 23-second story, re-framed for the feed. The animation stays untouched — only the frame changes.')}
{vid(96, 300, 383, 680, 'm_full')}
{vid(539, 300, 544, 680, 'm_4x5')}
{vid(1143, 300, 680, 680, 'm_1x1')}
{cap(96, 996, 383, 'Story', '9:16 · 0:23', '05')}
{cap(539, 996, 544, 'Feed', '4:5 · 0:23', '06')}
{cap(1143, 996, 680, 'Feed', '1:1 · 0:23', '07')}
</div>""", section=MSEC_L)


# L8 — L'Occitane Switzerland: two 15-second motion pieces (Andrea's files, untouched), key frames below each
def kf(src, x, y, w, h):
    return f'<div class="sp-art flat" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({AL}{src}.jpg)"></div>'
KW = (852 - 3 * 12) // 4; KH = round(KW * 9 / 16)
page('bg_plain_m', f"""<div class="loc">
{block(96, 150, 1180, 'L&rsquo;Occitane Switzerland.', 'Two 15-second motion pieces for L&rsquo;Occitane in Switzerland: the 2022 e-commerce year in review, and a thank-you to close a week to remember. Sunflower yellow, Provence navy and bold kinetic type between results and product photography.')}
{vid(96, 316, 852, 479, 'sz_recap')}
{vid(972, 316, 852, 479, 'sz_week')}
{''.join(kf(f'sz_a{i+1}', 96 + i * (KW + 12), 811, KW, KH) for i in range(4))}
{''.join(kf(f'sz_b{i+1}', 972 + i * (KW + 12), 811, KW, KH) for i in range(4))}
{cap(96, 811 + KH + 16, 852, 'E-commerce year in review 2022', '16:9 · 0:15', '08')}
{cap(972, 811 + KH + 16, 852, 'A week to remember', '16:9 · 0:15', '09')}
</div>""", section=MSEC_L)

mark('ses_motion')
# SES4 — in motion: storyboard of the story
sb = [('sb1', '0:00', 'Logos and date'), ('sb2', '0:01', 'Type rises letter by letter'),
      ('sb3', '0:02', 'Products arrive, butterflies take off'), ('sb4', '0:03', 'The prize counts up'),
      ('sb5', '0:05', 'A butterfly heads for the cream'), ('sb6', '0:09', '…and lands on it')]
frames = ''.join(sart(s, 96 + i * 293, 330, 264, 469, 'flat') + cap(96 + i * 293, 816, 264, n, tc, f'0{i+1}')
                 for i, (s, tc, n) in enumerate(sb))
page('bg_plain_m', f"""<div class="ses">
{block(96, 150, 900, 'Sesderma in motion.', 'The butterflies never stop flying: they cross the frame at three depths, flap their wings and react to the products. Story 0:15 · Feed 0:10 · Greeting 0:08.')}
{frames}
</div>""", section=MSEC_S)


mark('lipstick')
# ----- Lipstick: personal 3D motion study (test render, not a client job)
R3 = 'assets/r3d/'
LIP_URL = 'https://claude.ai/artifact/4eGkM9iFpy93H594ztsB44#lipstick'
def r3img(src, x, y, w, h, pos='center'):
    return f'<div class="r3d-img" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({R3}{src}.jpg);background-position:{pos}"></div>'
LKW = (1088 - 3 * 16) // 4; LKH = round(LKW * 9 / 16)
lk = [('lip_k1', 'The case opens', '0:01'), ('lip_k2', 'The bullet rises', '0:01'),
      ('lip_k3', 'Split-panel title', '0:02'), ('lip_k4', 'The line-up, relit', '0:05')]
page('css:background:radial-gradient(55% 70% at 72% 32%,rgba(178,22,30,.30),transparent 70%),radial-gradient(40% 50% at 0% 100%,rgba(110,40,130,.24),transparent 70%),#09060A', f'''
{case_head(96, 300, 'Lipstick', '3D motion study')}
<p class="body pos" style="left:96px;top:440px;width:560px">A self-initiated spec piece, not a client commission. A luxury lipstick modelled, shaded and lit in Blender, then cut into an 8-second beauty spot: the bullet rising from its case, a split-panel title and the shade line-up under shifting light.</p>
<div class="pos" style="left:96px;top:690px;width:560px">{meta([('Tools', 'Blender'), ('Type', 'Personal study')])}</div>
<div class="vid" style="left:736px;top:170px;width:1088px;height:612px;background-image:url({R3}lip_film.jpg)">{mtag("M22")}</div>
{''.join(r3img(s, 736 + i * (LKW + 16), 802, LKW, LKH) for i, (s, n, tc) in enumerate(lk))}
{''.join(cap(736 + i * (LKW + 16), 802 + LKH + 14, LKW, n, tc, f'0{i+1}') for i, (s, n, tc) in enumerate(lk))}
''', section='3D &amp; Motion · Lipstick study')

mark('mario')
# ----- 3D product renders

page('bg_plain', f'''
{case_head(96, 300, 'Mario Badescu', 'Product render')}
<p class="body pos" style="left:96px;top:440px;width:560px">A Mario Badescu product recreated as a photoreal digital composition. The goal was a realistic render that shows every detail and texture, aligned with the brand's aesthetic.</p>
<div class="pos" style="left:96px;top:690px;width:560px">{meta([('Tools', 'Blender · Photoshop'), ('Type', 'Personal study')])}</div>
{r3img('mb_render', 736, 170, 1088, 740, '80% 50%')}
''', section='3D &amp; Motion · Mario Badescu')

# Mario Badescu — the process, rendered from Andrea's own .blend (same camera and HDRI; textures stay in her file)
PTW = (1088 - 24) // 2; PTH = round(PTW * 9 / 16)
proc = [('mb_s1', 'Modeling', 'clay model', 736, 170), ('mb_s2', 'Shading &amp; nodes', 'Plastico transparente', 736 + PTW + 24, 170),
        ('mb_s3', 'Lighting', 'HDRI + point light', 736, 170 + PTH + 62), ('mb_render', 'Final render', 'Cycles', 736 + PTW + 24, 170 + PTH + 62)]
page('bg_plain_m', f'''
<h2 class="md pos" style="left:96px;top:170px"><b>From model</b><br><span class="light">to render.</span></h2>
<p class="body pos" style="left:96px;top:340px;width:540px">How the Mario Badescu render was built in Blender: the bottle, pump and cap modelled piece by piece, a layered plastic shader &mdash; glass and glossy, blended by Fresnel &mdash; then an outdoor HDRI with a point light, and the final Cycles render with 300 particle bubbles inside the liquid.</p>
<div class="pos" style="left:96px;top:690px;width:600px">{meta([('Engine', 'Cycles · 800 samples'), ('Light', 'HDRI · Point light')])}</div>
{''.join(r3img(src, x, y, PTW, PTH) for src, n, sub, x, y in proc)}
{''.join(cap(x, y + PTH + 12, PTW, n, sub, f'0{k+1}') for k, (src, n, sub, x, y) in enumerate(proc))}
''', section='3D &amp; Motion · Mario Badescu')




mark('motion_index')
# ---------- Motion files: every moving piece ships as an MP4 alongside this PDF
MOTION_FILES = [
    ('M01', 'Siman', 'E-commerce film', '16:9 · 0:35'),
    ('M02', 'Siman · Bombazos', 'Electric dryer reel', '1:1 · 0:10'),
    ('M03', 'Siman · Bombazos', 'Samsung TV reel', '1:1 · 0:10'),
    ('M04', 'Siman · Bombazos', 'Mabe fridge reel', '1:1 · 0:10'),
    ('M05', 'Siman · De Regreso a Clases', 'Mock-up film', '16:9 · 0:20'),
    ('M06', 'Siman · De Regreso a Clases', '6 animated HTML5 banners', 'IAB · 0:06'),
    ('M07', 'Siman · E-mail campaigns', 'Inbox film', '16:9 · 0:37'),
    ('M08', 'Siman · Kiss Day', 'Animated story', '9:16 · 0:14'),
    ('M09', 'Siman · HONOR X Series', 'Animated post', '1:1 · 0:18'),
    ('M10', "L'Occitane", 'The route · horizontal screen', '16:9 · 0:11'),
    ('M11', "L'Occitane", 'Tuscania story', '9:16 · 0:07'),
    ('M12', "L'Occitane", 'Follow the route story', '9:16 · 0:06'),
    ('M13', "L'Occitane", 'Santa Elena story', '9:16 · 0:07'),
    ('M14', "L'Occitane", 'Full story', '9:16 · 0:23'),
    ('M15', "L'Occitane", 'Feed', '4:5 · 0:23'),
    ('M16', "L'Occitane", 'Feed', '1:1 · 0:23'),
    ('M17', "L'Occitane Switzerland", '2022 e-commerce year in review', '16:9 · 0:15'),
    ('M18', "L'Occitane Switzerland", 'A week to remember', '16:9 · 0:15'),
    ('M19', 'Sesderma · 8 de marzo', 'Promo story · Guatemala', '9:16 · 0:15'),
    ('M20', 'Sesderma · 8 de marzo', 'Promo feed post', '4:5 · 0:10'),
    ('M21', 'Sesderma · 8 de marzo', '8 March greeting', '1:1 · 0:08'),
    ('M22', 'Lipstick', '3D motion study', '16:9 · 0:08'),
]
def mrow(c, b, n, f):
    return f'<div class="mf-row"><em>{c}</em><div><b>{n}</b><span>{b}</span></div><i>{f}</i></div>'
page('bg_plain_m', f'''
<h2 class="md pos" style="left:96px;top:150px"><b>Motion</b><br><span class="light">files.</span></h2>
<p class="body pos" style="left:96px;top:330px;width:440px">This PDF shows still frames. Every piece that moves is sent with it as an MP4 in the <b>Motion</b> folder &mdash; the code on each frame is the start of its file name.</p>
<div class="pos mf-note" style="left:96px;top:620px;width:440px">{FILM_ICON}<span>Andrea_Bonilla_Motion_2026<br><small>22 pieces · MP4 · H.264</small></span></div>
<div class="mf pos" style="left:640px;top:150px;width:560px">{''.join(mrow(*r) for r in MOTION_FILES[:11])}</div>
<div class="mf pos" style="left:1264px;top:150px;width:560px">{''.join(mrow(*r) for r in MOTION_FILES[11:])}</div>
''', section='Motion files')

mark('thanks')
# ---------- Thanks
IC = {
 'mail': '<path d="M3.5 6.5h17v11h-17z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M4 7l8 6 8-6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
 'phone': '<path d="M7.2 3.8l2.6 3.6-1.7 2.2c1 2.2 2.7 3.9 4.9 4.9l2.2-1.7 3.6 2.6-1.3 3.2c-.3.6-.9.9-1.5.8C9.8 18.6 5.4 14.2 4.6 8c-.1-.6.2-1.2.8-1.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/>',
 'in': '<rect x="3.5" y="3.5" width="17" height="17" rx="3.5" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M8 10.5v6M8 7.6v.2M11.5 16.5v-6M11.5 13.2c0-1.6 1-2.7 2.4-2.7s2.1.9 2.1 2.6v3.4" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/>',
 'be': '<path d="M3.5 7h4.6c1.6 0 2.6.8 2.6 2.1 0 1-.6 1.6-1.4 1.9 1.1.3 1.8 1.1 1.8 2.3 0 1.6-1.2 2.7-3 2.7H3.5zM3.5 11h4.4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M13.6 12.8h6.6c0-2.2-1.3-3.6-3.3-3.6s-3.4 1.5-3.4 3.6 1.4 3.6 3.4 3.6c1.4 0 2.4-.6 2.9-1.7M14.6 7h4.6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>',
 'ig': '<rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="12" cy="12" r="3.8" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="16.9" cy="7.1" r="1.1" fill="currentColor"/>',
 'pin': '<path d="M12 20.5s-6.5-6.1-6.5-10.8a6.5 6.5 0 0 1 13 0c0 4.7-6.5 10.8-6.5 10.8z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><circle cx="12" cy="9.8" r="2.3" fill="none" stroke="currentColor" stroke-width="1.7"/>',
}
def crow(icon, text):
    return f'<div><svg viewBox="0 0 24 24">{IC[icon]}</svg><span>{text}</span></div>'
page('obj_spiral2', f'''
<h1 class="xxl pos" style="left:96px;top:150px;font-size:160px"><b>Thanks</b><br><span class="light">for watching.</span></h1>
<p class="sub pos end-lead" style="left:100px;top:560px;width:640px">Thanks for going through this portfolio. If you have a brand, a campaign or a store in mind, let&rsquo;s create something {ellipse("together")}</p>
<div class="end-co pos" style="left:100px;top:812px;width:640px"><em>{STAR} My company</em><b>RAKS Office</b><span>raksoffice.com</span></div>
<div class="end-list pos" style="left:840px;top:548px;width:560px">
{crow('mail', 'andbonillalopez@gmail.com')}
{crow('phone', '+503 7911-9681')}
{crow('in', 'linkedin.com/in/andreabonilla-design')}
{crow('ig', '@andbonilla__')}
{crow('be', 'behance.net/andreabonilla3')}
{crow('pin', 'San Salvador, SV · Remote')}
</div>''', section='Contact', dark=0.2)

CSS = open(os.path.join(os.path.dirname(__file__), 'style.css'), encoding='utf-8').read()
# ---------- order: by brand weight — Siman, then global brands, then personal studies, then local identities
BLOCKS = {'ecom': ['ecom'],
          'adv': ['adv_div', 'loccitane', 'krispy', 'sesderma', 'cubalibre'],
          'motion': ['motion_div', 'loc_motion', 'ses_motion', 'mario', 'lipstick'],
          'branding': ['branding_div', 'kixon', 'teicita', 'nailsy', 'lebetique']}
ORDER = ['intro'] + [g for k in SEC_ORDER for g in BLOCKS[k]] + ['motion_index', 'thanks']
_bounds = marks + [('_end', len(pages))]
_groups = {n: pages[a:_bounds[k + 1][1]] for k, (n, a) in enumerate(marks)}
assert sorted(ORDER) == sorted(_groups), (sorted(ORDER), sorted(_groups))
pages = [p for n in ORDER for p in _groups[n]]
total = len(pages)
html = ['<!doctype html><html><head><meta charset="utf-8"><title>Andrea Bonilla — Portfolio 2026</title>',
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Poppins:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,600;1,700;1,800&family=Montserrat:wght@500;600;700;800&family=Inter:wght@400;600;800;900&family=Playfair+Display:ital,wght@1,500&display=swap" rel="stylesheet">',
        f'<style>{CSS}</style></head><body>']
for i, p in enumerate(pages, 1):
    hdr = ''
    if p['header']:
        hdr = (f'<header><span>Andrea Bonilla {STAR} Portfolio 2026</span>'
               f'<span class="hs">{p["section"]}</span><span>{i:02d} / {total:02d}</span></header>')
    bgcss = p['bg'][4:] if p['bg'].startswith('css:') else f'background-image:url(assets/{p["bg"]}.jpg)'
    html.append(f'<section class="page" style="{bgcss}">'
                f'<div class="shade" style="opacity:{p["dark"]}"></div>{hdr}{p["body"]}</section>')
FIT = """<script>
document.fonts.ready.then(() => {
  document.querySelectorAll('.fit').forEach(el => {
    const target = +el.dataset.w; let fs = 400; el.style.fontSize = fs + 'px';
    for (let i = 0; i < 6; i++) { fs = fs * target / el.getBoundingClientRect().width; el.style.fontSize = fs + 'px'; }
  });
  document.querySelectorAll('.glass').forEach(el => {
    const pg = el.closest('.page').getBoundingClientRect(), r = el.getBoundingClientRect();
    el.style.backgroundImage = `url(${el.dataset.bg})`;
    el.style.backgroundSize = '1920px 1080px';
    el.style.backgroundPosition = `${pg.left - r.left}px ${pg.top - r.top}px`;
  });
  document.body.dataset.ready = '1';
});
</script>"""
html.append(FIT)
html.append('</body></html>')
doc = '\n'.join(html)
LANG = os.environ.get('PF_LANG', 'en')
if LANG == 'es':
    # Spanish edition: whole-phrase fixes first, then every text node through the dictionary (names and artwork stay as they are)
    import json, re
    RAW = [('<title>Andrea Bonilla — Portfolio 2026</title>', '<title>Andrea Bonilla — Portafolio 2026</title>'),
           ('<html>', '<html lang="es">'),
           ('<b>Motion</b><br><span class="light">files.</span>', '<b>Archivos</b><br><span class="light">en motion.</span>'),
           ('<div><em>Type</em>Montserrat</div>', '<div><em>Tipografía</em>Montserrat</div>')]
    for a_, b_ in RAW:
        doc = doc.replace(a_, b_)
    ES = json.load(open(os.path.join(os.path.dirname(__file__), 'i18n', 'es.json'), encoding='utf-8'))
    head, body = doc.split('<body>', 1)
    def _tr(m):
        t = m.group(1); k = t.strip()
        if k in ES:
            t = t[:len(t) - len(t.lstrip())] + ES[k] + t[len(t.rstrip()):]
        return '>' + t + '<'
    parts = re.split(r'(<script.*?</script>)', body, flags=re.S)
    body = ''.join(x if x.startswith('<script') else re.sub(r'>([^<>]+)<', _tr, x) for x in parts)
    doc = head + '<body>' + body
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(doc)
print(total, 'pages')

# Cover letter — English and Spanish, same facts as the CV and portfolio.
# Usage: python3 cover.py <outdir> ["Company"]
#   With a company name the greeting becomes "Dear <Company> team," / "Estimado equipo de <Company>:".
import sys, os

OUT = sys.argv[1]
COMPANY = sys.argv[2].strip() if len(sys.argv) > 2 and sys.argv[2].strip() else ''

T = {
 'en': dict(
  lang='en', title='Andrea Bonilla — Cover Letter 2026',
  role='Senior Graphic &amp; Motion Designer <i>·</i> E-commerce, Advertising and Brand',
  loc='San Salvador, El Salvador <i>·</i> UTC&minus;6 <i>·</i> Available for remote work',
  port='Portfolio: <u>behance.net/andreabonilla3</u> <i>·</i> PDF and motion files attached',
  hello=f'Dear {COMPANY} team,' if COMPANY else 'Dear Hiring Team,',
  body=[
   "I&rsquo;m Andrea Bonilla, a graphic and motion designer based in San Salvador, El Salvador. I currently design "
   "campaigns for Almacenes Siman, one of Central America&rsquo;s largest department store chains, for its e-commerce, "
   "social media and e-mail in Guatemala, Nicaragua, El Salvador and Costa Rica. I would like to bring that experience "
   "to your team.",
   "Every week I deliver more than 80 pieces, localized for each country. Campaigns like Black Friday, Semana del "
   "Internet, Kiss Day and Bombazos have to work on the website, the app, a story and an e-mail at the same time. That "
   "taught me to design systems rather than single pieces &mdash; like a 6-format animated HTML5 display set &mdash; and to "
   "keep quality high at high volume. I have also worked within the global guidelines of Lanc&ocirc;me, "
   "Est&eacute;e Lauder and Elizabeth Arden.",
   "Beyond retail, I work in advertising, brand identity and motion: L&rsquo;Occitane&rsquo;s &ldquo;Follow the route&rdquo; "
   "campaign, from illustration to motion; Sesderma&rsquo;s Women&rsquo;s Day campaign for three countries; Krispy Kreme "
   "and Cuba Libre in Panama; and identities such as Kixon and LeBetique. I am also co-founder and creative director of "
   "RAKS Office. I use 3D and AI tools to explore more directions and move faster; the craft and the final call stay with me.",
   "My 2026 portfolio is attached, together with its motion files. If you are short on time, I suggest starting with "
   "the Siman campaigns and L&rsquo;Occitane. I would love to talk about what your team needs.",
  ],
  bye='Best regards,',
  att_h='Attached',
  att=[('Portfolio 2026', 'PDF &middot; 59 pages'), ('Motion files', 'M01&ndash;M22 &middot; MP4'), ('CV 2026', 'PDF &middot; 1 page')],
 ),
 'es': dict(
  lang='es', title='Andrea Bonilla — Carta de presentación 2026',
  role='Diseñadora Gráfica y de Motion Senior <i>·</i> E-commerce, Publicidad y Marca',
  loc='San Salvador, El Salvador <i>·</i> UTC&minus;6 <i>·</i> Disponible para trabajo remoto',
  port='Portafolio: <u>behance.net/andreabonilla3</u> <i>·</i> PDF y archivos de motion adjuntos',
  hello=f'Estimado equipo de {COMPANY}:' if COMPANY else 'Estimado equipo de selección:',
  body=[
   "Soy Andrea Bonilla, diseñadora gráfica y de motion en San Salvador, El Salvador. Actualmente diseño campañas para "
   "Almacenes Siman, una de las cadenas de tiendas por departamento más grandes de Centroamérica, para su e-commerce, "
   "redes sociales y e-mail en Guatemala, Nicaragua, El Salvador y Costa Rica. Me gustaría aportar esa experiencia a "
   "su equipo.",
   "Cada semana entrego más de 80 piezas, localizadas para cada país. Campañas como Black Friday, Semana del Internet, "
   "Kiss Day y Bombazos tienen que funcionar al mismo tiempo en la web, la app, una story y un e-mail. Eso me enseñó a "
   "diseñar sistemas y no piezas <span class='nw'>sueltas &mdash;como</span> un set display animado en HTML5 de 6 formatos&mdash; y a mantener la "
   "calidad alta a gran volumen. También he trabajado bajo los lineamientos globales de Lanc&ocirc;me, "
   "Est&eacute;e Lauder y Elizabeth Arden.",
   "Más allá del retail, trabajo en publicidad, identidad de marca y motion: la campaña &ldquo;Sigue la ruta&rdquo; de "
   "L&rsquo;Occitane, de la ilustración al motion; la campaña del Día de la Mujer de Sesderma para tres países; Krispy "
   "Kreme y Cuba Libre en Panamá; e identidades como Kixon y LeBetique. Además, soy cofundadora y directora creativa de "
   "RAKS Office. Uso 3D e IA para explorar más caminos y avanzar más rápido; el oficio y la decisión final siguen siendo míos.",
   "Adjunto mi portafolio 2026 junto con sus archivos de motion. Si tienen poco tiempo, les sugiero empezar por las "
   "campañas de Siman y por L&rsquo;Occitane. Me encantaría conversar sobre lo que necesita su equipo.",
  ],
  bye='Saludos cordiales,',
  att_h='Adjuntos',
  att=[('Portafolio 2026', 'PDF &middot; 59 páginas'), ('Archivos de motion', 'M01&ndash;M22 &middot; MP4'), ('CV 2026', 'PDF &middot; 1 página')],
 ),
}

STAR = '<svg class="star" viewBox="0 0 24 24"><path d="M12 0 C12.8 7.5 16.5 11.2 24 12 C16.5 12.8 12.8 16.5 12 24 C11.2 16.5 7.5 12.8 0 12 C7.5 11.2 11.2 7.5 12 0Z"/></svg>'
IC = {
 'phone': '<path d="M6.6 3.5h2.6l1.4 4-2 1.3a11 11 0 0 0 6.6 6.6l1.3-2 4 1.4v2.6a2 2 0 0 1-2.2 2A17 17 0 0 1 4.6 5.7a2 2 0 0 1 2-2.2Z"/>',
 'mail': '<rect x="3" y="5.5" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
 'ig': '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.8"/><circle cx="16.9" cy="7.1" r="1.1" fill="currentColor" stroke="none"/>',
 'in': '<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 10.5V16M8 7.8v.1M11.5 16v-5.5M11.5 13c0-1.6 1-2.6 2.4-2.6s2.1 1 2.1 2.6V16"/>',
}
def ci(icon, text): return f'<span><svg viewBox="0 0 24 24">{IC[icon]}</svg>{text}</span>'

CSS = """
@page { size: Letter; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #fff; }
body { font-family: 'Poppins', sans-serif; color: #1B1640; -webkit-font-smoothing: antialiased; }
.sheet { width: 816px; height: 1056px; position: relative; overflow: hidden; background: #FBFAFF; }
.top { position: relative; height: 196px; padding: 38px 64px 0; color: #F3F0FF;
  background: radial-gradient(60% 130% at 94% 0%, rgba(158,120,240,.45), transparent 70%), radial-gradient(40% 100% at 0% 100%, rgba(240,120,170,.20), transparent 70%), #110D33; }
.mark { position: absolute; right: 64px; top: 40px; width: 64px; height: 64px; fill: #BBA9FF; filter: drop-shadow(0 8px 22px rgba(158,120,240,.55)); }
.kick { font-size: 9.5px; letter-spacing: .22em; text-transform: uppercase; color: #BBA9FF; display: flex; align-items: center; gap: 7px; }
.kick .star { width: 9px; height: 9px; fill: #BBA9FF; }
h1 { font-size: 42px; font-weight: 700; letter-spacing: -.02em; line-height: 1.05; margin-top: 10px; }
.role { font-size: 14.5px; font-weight: 500; margin-top: 6px; }
.loc, .port { font-size: 11px; font-weight: 300; color: rgba(243,240,255,.82); margin-top: 4px; }
.port { margin-top: 3px; }
.top i { font-style: normal; color: #BBA9FF; padding: 0 3px; }
.port u { text-decoration: none; border-bottom: 1px solid rgba(187,169,255,.7); font-weight: 400; color: #fff; }
.strip { height: 38px; background: #5B3FD6; display: flex; align-items: center; gap: 26px; padding: 0 64px; color: #fff; font-size: 10.8px; }
.strip span { display: flex; align-items: center; gap: 7px; white-space: nowrap; }
.strip svg { width: 13px; height: 13px; fill: none; stroke: #DCD2FF; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; color: #DCD2FF; }
.letter { padding: 44px 104px 0; }
h2 { font-size: 26px; font-weight: 600; letter-spacing: -.01em; color: #5B3FD6; margin-bottom: 16px; }
.letter p { font-size: 12.9px; line-height: 1.66; color: #3A3460; margin-bottom: 13px; }
.nw { white-space: nowrap; }
.bye { margin-top: 16px; }
.sign { font-size: 15px; font-weight: 600; color: #1B1640; margin-top: 8px; }
.sign-role { font-size: 11px; color: #7A7499; margin-top: 2px; }
.att { position: absolute; left: 104px; right: 104px; bottom: 58px; display: grid; grid-template-columns: auto 1fr 1fr 1fr; align-items: center;
  gap: 0; background: #F1EDFF; border: 1px solid #E2DCF6; border-radius: 14px; padding: 13px 18px; }
.att em { font-style: normal; font-size: 9.5px; letter-spacing: .2em; text-transform: uppercase; color: #5B3FD6; font-weight: 600; display: flex; align-items: center; gap: 7px; padding-right: 18px; }
.att em .star { width: 9px; height: 9px; fill: #5B3FD6; }
.att div { border-left: 1px solid #DED6FA; padding-left: 14px; }
.att b { display: block; font-size: 11px; font-weight: 600; color: #1B1640; line-height: 1.3; }
.att span { display: block; font-size: 9.6px; color: #7A7499; line-height: 1.3; margin-top: 1px; }
.band { position: absolute; left: 0; right: 0; bottom: 0; height: 30px;
  background: radial-gradient(50% 220% at 95% 100%, rgba(158,120,240,.5), transparent 70%), #110D33; }
"""

def build(L):
    c = T[L]
    contact = (ci('phone', '+503 7911-9681') + ci('mail', 'andbonillalopez@gmail.com') + ci('ig', '@andbonilla__')
               + ci('in', 'linkedin.com/in/andreabonilla-design'))
    body = ''.join(f'<p>{p}</p>' for p in c['body']).replace('e-mail', '<span class="nw">e-mail</span>')
    att = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in c['att'])
    return f"""<!doctype html><html lang="{c['lang']}"><head><meta charset="utf-8"><title>{c['title']}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="sheet">
<div class="top">
  <svg class="mark" viewBox="0 0 24 24"><path d="M12 0 C12.8 7.5 16.5 11.2 24 12 C16.5 12.8 12.8 16.5 12 24 C11.2 16.5 7.5 12.8 0 12 C7.5 11.2 11.2 7.5 12 0Z"/></svg>
  <h1>Andrea Bonilla</h1>
  <div class="role">{c['role']}</div>
  <div class="loc">{c['loc']}</div>
  <div class="port">{c['port']}</div>
</div>
<div class="strip">{contact}</div>
<div class="letter">
  <h2>{c['hello']}</h2>
  {body}
  <p class="bye">{c['bye']}</p>
  <div class="sign">Andrea Bonilla</div>
  <div class="sign-role">{c['role'].split(' <i>')[0]}</div>
</div>
<div class="att"><em>{STAR} {c['att_h']}</em>{att}</div>
<div class="band"></div>
</div></body></html>"""

os.makedirs(OUT, exist_ok=True)
for L in T:
    open(os.path.join(OUT, f'cover_{L}.html'), 'w', encoding='utf-8').write(build(L))
print('ok')

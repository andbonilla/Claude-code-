# CV generator — English and Spanish, same facts as the portfolio. Usage: python3 cv.py <outdir>
import sys, os, base64

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO = base64.b64encode(open(os.path.join(HERE, 'photo_cv.jpg'), 'rb').read()).decode()

T = {
 'en': dict(
  lang='en', title='Andrea Bonilla — CV 2026',
  role='Senior Graphic &amp; Motion Designer',
  loc='San Salvador, El Salvador · Remote',
  stats=[('5+', 'years in retail, brands<br>and e-commerce'), ('80+', 'assets per week<br>at Siman'),
         ('4', 'countries in regional<br>campaigns'), ('3', 'roles at Siman<br>since 2023')],
  h_profile='Profile',
  profile=("Senior Graphic &amp; Motion Designer with 5+ years designing retail and e-commerce visuals that turn campaigns "
           "into clicks, visits and sales &mdash; for Siman, one of Central America&rsquo;s largest department store chains, and "
           "for brands like L&rsquo;Occitane, Lanc&ocirc;me, Sesderma, Krispy Kreme and Cuba Libre. I mix strategy with craft: "
           "clean systems, bold type, motion and 3D product visuals, with AI-assisted workflows that keep quality high at high volume."),
  h_exp='Experience',
  jobs=[
   ('RAKS Office', 'part-time', '2026 — Present', [('Co-founder &amp; Creative Director', '')], []),
   ('Almacenes Siman', 'Central America', '2023 — Present', [
       ('Strategic Design Specialist', 'Siman Nicaragua · 2025 — Present'),
       ('Regional Graphic Designer, Luxury Cosmetics', '2024 — 2025'),
       ('Digital Designer', '2023 — 2024')], [
       '80+ assets per week for e-commerce, social and e-mail, localized for Guatemala, Nicaragua, El Salvador and Costa Rica.',
       'Campaign and in-store visuals for Lanc&ocirc;me, Est&eacute;e Lauder and Elizabeth Arden, within strict global brand guidelines and adapted for multiple countries.',
       'Seasonal and flash-deal campaigns &mdash; Black Friday, Semana del Internet, Kiss Day, Bombazos &mdash; across stories, feed, reels, web showcases and the app.',
       'A 6-format animated HTML5 display system and 7 e-mail campaigns, each with its own look.']),
   ('Freelance', 'project-based', '2021 — Present', [('Graphic &amp; Motion Designer', '')], []),
   ('Only Events Corporation', 'Panama', '2021 — 2023', [('Graphic Designer', '')], []),
  ],
  h_proj='Selected projects',
  projects=[
   ("L&rsquo;Occitane", '&ldquo;Follow the route&rdquo; campaign for El Salvador &mdash; illustration, design and motion; e-commerce motion pieces for Switzerland.'),
   ('Sesderma', 'Women&rsquo;s Day campaign for El Salvador, Costa Rica and Guatemala; 3D Repaskin stand for Spain.'),
   ('Krispy Kreme Panam&aacute;', 'National-holiday doughnut box sleeve and social content.'),
   ('Cuba Libre Panam&aacute;', 'Point-of-sale, out-of-home and social artwork for the 30th anniversary.'),
   ('Brand identity', 'Kixon, Super Teicita, Nailsy Room and LeBetique &mdash; logos, systems and brand books.'),
   ('3D', 'Photoreal product render and a lipstick motion study in Blender.'),
  ],
  h_skills='What I do',
  skills=['E-commerce design', 'Retail campaigns', 'Brand identity', 'Motion graphics', '3D visualization',
          'AI-assisted creative', 'Editorial design', 'Art direction'],
  h_tools='Tools',
  tools=['Photoshop', 'Illustrator', 'InDesign', 'Figma', 'After Effects', 'Premiere Pro', 'Blender', 'Generative AI tools'],
  h_lang='Languages',
  langs=[('Spanish', 'Native'), ('English', 'Professional working proficiency')],
  h_edu='Education',
  edu=('B.A. Graphic Design', 'Universidad Don Bosco', '2019 — 2024'),
  h_brands='Brands in my work',
  brands=["L&rsquo;Occitane", 'Lanc&ocirc;me', 'Est&eacute;e Lauder', 'Elizabeth Arden', 'Calvin Klein', 'Sesderma',
          'Krispy Kreme', 'Cuba Libre', 'Siman'],
  h_port='Portfolio',
  port='Portfolio PDF and motion files (MP4) sent with this CV.',
 ),
 'es': dict(
  lang='es', title='Andrea Bonilla — CV 2026',
  role='Diseñadora Gráfica y de Motion Senior',
  loc='San Salvador, El Salvador · Remoto',
  stats=[('5+', 'años en retail, marcas<br>y e-commerce'), ('80+', 'piezas por semana<br>en Siman'),
         ('4', 'países en campañas<br>regionales'), ('3', 'cargos en Siman<br>desde 2023')],
  h_profile='Perfil',
  profile=("Diseñadora Gráfica y de Motion Senior con más de 5 años diseñando visuales de retail y e-commerce que convierten "
           "campañas en clics, visitas y ventas &mdash; para Siman, una de las cadenas de tiendas por departamento más grandes de "
           "Centroamérica, y para marcas como L&rsquo;Occitane, Lanc&ocirc;me, Sesderma, Krispy Kreme y Cuba Libre. Combino estrategia "
           "y oficio: sistemas limpios, tipografía con carácter, motion y visuales 3D de producto, con flujos asistidos por IA que "
           "mantienen la calidad alta a gran volumen."),
  h_exp='Experiencia',
  jobs=[
   ('RAKS Office', 'medio tiempo', '2026 — Actual', [('Cofundadora y Directora Creativa', '')], []),
   ('Almacenes Siman', 'Centroamérica', '2023 — Actual', [
       ('Especialista en Diseño Estratégico', 'Siman Nicaragua · 2025 — Actual'),
       ('Diseñadora Gráfica Regional, Cosméticos de Lujo', '2024 — 2025'),
       ('Diseñadora Digital', '2023 — 2024')], [
       'Más de 80 piezas por semana para e-commerce, redes y e-mail, localizadas para Guatemala, Nicaragua, El Salvador y Costa Rica.',
       'Visuales de campaña y punto de venta para Lanc&ocirc;me, Est&eacute;e Lauder y Elizabeth Arden, bajo lineamientos globales de marca, adaptados a varios países.',
       'Campañas de temporada y ofertas relámpago &mdash; Black Friday, Semana del Internet, Kiss Day, Bombazos &mdash; en stories, feed, reels, vitrinas web y app.',
       'Un sistema display animado en HTML5 de 6 formatos y 7 campañas de e-mail, cada una con su propio look.']),
   ('Freelance', 'por proyecto', '2021 — Actual', [('Diseñadora Gráfica y de Motion', '')], []),
   ('Only Events Corporation', 'Panamá', '2021 — 2023', [('Diseñadora Gráfica', '')], []),
  ],
  h_proj='Proyectos destacados',
  projects=[
   ("L&rsquo;Occitane", 'Campaña &ldquo;Sigue la ruta&rdquo; para El Salvador &mdash; ilustración, diseño y motion; motion e-commerce para Suiza.'),
   ('Sesderma', 'Campaña del Día de la Mujer para El Salvador, Costa Rica y Guatemala; stand 3D Repaskin para España.'),
   ('Krispy Kreme Panam&aacute;', 'Fajilla de fiestas patrias para la caja de donas y contenido para redes.'),
   ('Cuba Libre Panam&aacute;', 'Punto de venta, exteriores y redes para su 30 aniversario.'),
   ('Identidad de marca', 'Kixon, Super Teicita, Nailsy Room y LeBetique &mdash; logos, sistemas y manuales de marca.'),
   ('3D', 'Render fotorrealista de producto y un estudio de motion de un labial en Blender.'),
  ],
  h_skills='Qué hago',
  skills=['Diseño e-commerce', 'Campañas retail', 'Identidad de marca', 'Motion graphics', 'Visualización 3D',
          'Creatividad con IA', 'Diseño editorial', 'Dirección de arte'],
  h_tools='Herramientas',
  tools=['Photoshop', 'Illustrator', 'InDesign', 'Figma', 'After Effects', 'Premiere Pro', 'Blender', 'IA generativa'],
  h_lang='Idiomas',
  langs=[('Español', 'Nativo'), ('Inglés', 'Nivel profesional de trabajo')],
  h_edu='Educación',
  edu=('Licenciatura en Diseño Gráfico', 'Universidad Don Bosco', '2019 — 2024'),
  h_brands='Marcas en mi trabajo',
  brands=["L&rsquo;Occitane", 'Lanc&ocirc;me', 'Est&eacute;e Lauder', 'Elizabeth Arden', 'Calvin Klein', 'Sesderma',
          'Krispy Kreme', 'Cuba Libre', 'Siman'],
  h_port='Portafolio',
  port='Portafolio en PDF y archivos de motion (MP4) enviados junto a este CV.',
 ),
}

STAR = '<svg class="star" viewBox="0 0 24 24"><path d="M12 0 C12.8 7.5 16.5 11.2 24 12 C16.5 12.8 12.8 16.5 12 24 C11.2 16.5 7.5 12.8 0 12 C7.5 11.2 11.2 7.5 12 0Z"/></svg>'

CSS = """
@page { size: Letter; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #fff; }
body { font-family: 'Poppins', sans-serif; color: #1B1640; -webkit-font-smoothing: antialiased; }
.sheet { width: 816px; height: 1056px; position: relative; overflow: hidden; background: #FBFAFF; }
.top { position: relative; height: 214px; padding: 32px 48px 0 196px; color: #F3F0FF;
  background: radial-gradient(60% 120% at 92% 0%, rgba(158,120,240,.42), transparent 70%), radial-gradient(40% 90% at 0% 100%, rgba(240,120,170,.20), transparent 70%), #110D33; }
.photo { position: absolute; left: 48px; top: 30px; width: 120px; height: 150px; border-radius: 60px 60px 14px 14px; background-size: cover; background-position: 50% 18%; box-shadow: 0 14px 30px rgba(3,6,30,.45); }
.kick { font-size: 9.5px; letter-spacing: .22em; text-transform: uppercase; color: #BBA9FF; display: flex; align-items: center; gap: 7px; }
.star { width: 9px; height: 9px; fill: #BBA9FF; }
.kick i { font-style: normal; opacity: .6; }
h1 { font-size: 40px; font-weight: 700; letter-spacing: -.02em; line-height: 1.05; margin-top: 10px; }
.role { font-size: 15.5px; font-weight: 300; margin-top: 4px; }
.contact { display: grid; grid-template-columns: max-content max-content max-content; gap: 3px 22px; margin-top: 12px; font-size: 10.5px; color: rgba(243,240,255,.8); }
.contact span { white-space: nowrap; }
.stats { display: grid; grid-template-columns: repeat(4, 1fr); margin: 0 48px; transform: translateY(-24px); background: #fff; border-radius: 14px; box-shadow: 0 12px 30px rgba(17,13,51,.12); }
.stat { padding: 13px 16px 12px; border-left: 1px solid #ECE8F8; }
.stat:first-child { border-left: 0; }
.stat b { display: block; font-size: 24px; font-weight: 700; line-height: 1; color: #5B3FD6; letter-spacing: -.02em; }
.stat span { display: block; font-size: 9.5px; line-height: 1.35; color: #5A5478; margin-top: 5px; }
.cols { display: grid; grid-template-columns: 1fr 232px; gap: 34px; padding: 0 48px; margin-top: -6px; }
h2 { font-size: 10px; letter-spacing: .2em; text-transform: uppercase; color: #5B3FD6; font-weight: 600; margin: 0 0 9px; display: flex; align-items: center; gap: 8px; }
h2::after { content: ''; flex: 1; height: 1px; background: #E2DCF6; }
section + section { margin-top: 14px; }
p, li { font-size: 10.8px; line-height: 1.48; color: #3A3460; }
.job { margin-bottom: 9px; }
.job:last-child { margin-bottom: 0; }
.jh { display: flex; justify-content: space-between; align-items: baseline; gap: 10px; }
.jh b { font-size: 12.5px; font-weight: 600; color: #1B1640; }
.jh b small { font-size: 10px; font-weight: 400; color: #7A7499; margin-left: 6px; }
.jh i { font-style: normal; font-size: 9.8px; color: #7A7499; white-space: nowrap; }
.r { display: flex; justify-content: space-between; gap: 10px; font-size: 11px; margin-top: 3px; }
.r b { font-weight: 500; color: #2B2556; }
.r span { font-size: 9.8px; color: #7A7499; white-space: nowrap; }
ul { margin-top: 6px; padding-left: 14px; }
li { margin-bottom: 3px; }
li::marker { color: #9B85F0; }
.proj { display: grid; grid-template-columns: 128px 1fr; gap: 2px 12px; }
.proj b { font-size: 10.8px; font-weight: 600; color: #1B1640; line-height: 1.48; }
.side { background: #F1EDFF; border-radius: 14px; padding: 18px 18px 18px; align-self: start; }
.chips { display: flex; flex-wrap: wrap; gap: 5px; }
.chips span { font-size: 9.8px; padding: 3px 9px 4px; border-radius: 999px; background: #fff; color: #2B2556; border: 1px solid #DED6FA; }
.list p { font-size: 10.6px; line-height: 1.75; }
.lang p { line-height: 1.5; margin-bottom: 4px; }
.lang b, .edu b { font-weight: 600; color: #1B1640; }
.edu p { line-height: 1.5; }
.edu span { color: #7A7499; font-size: 9.8px; }
.foot { position: absolute; left: 48px; right: 48px; bottom: 26px; display: flex; justify-content: space-between; font-size: 9px; color: #9A94B8; }
"""

def build(L):
    c = T[L]
    jobs = ''
    for co, where, yrs, roles, bullets in c['jobs']:
        rr = ''.join(f'<div class="r"><b>{r}</b><span>{s}</span></div>' for r, s in roles) if len(roles) > 1 or roles[0][1] else ''
        head_role = '' if rr else roles[0][0]
        if head_role:
            jobs += (f'<div class="job"><div class="jh"><b>{head_role} <small>{co} · {where}</small></b><i>{yrs}</i></div></div>')
        else:
            ul = '<ul>' + ''.join(f'<li>{b}</li>' for b in bullets) + '</ul>' if bullets else ''
            jobs += (f'<div class="job"><div class="jh"><b>{co} <small>{where}</small></b><i>{yrs}</i></div>{rr}{ul}</div>')
    proj = ''.join(f'<b>{a}</b><p>{b}</p>' for a, b in c['projects'])
    contact = ''.join(f'<span>{x}</span>' for x in ['andbonillalopez@gmail.com', '+503 7911-9681', 'IG @andbonilla__',
                                                       'linkedin.com/in/andreabonilla-design', 'behance.net/andreabonilla3'])
    stats = ''.join(f'<div class="stat"><b>{n}</b><span>{t}</span></div>' for n, t in c['stats'])
    return f"""<!doctype html><html lang="{c['lang']}"><head><meta charset="utf-8"><title>{c['title']}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="sheet">
<div class="top">
  <div class="photo" style="background-image:url(data:image/jpeg;base64,{PHOTO})"></div>
  <div class="kick">{STAR} CV 2026 <i>·</i> {c['loc']}</div>
  <h1>Andrea Bonilla</h1>
  <div class="role">{c['role']}</div>
  <div class="contact">{contact}</div>
</div>
<div class="stats">{stats}</div>
<div class="cols">
  <main>
    <section><h2>{c['h_profile']}</h2><p>{c['profile']}</p></section>
    <section><h2>{c['h_exp']}</h2>{jobs}</section>
    <section><h2>{c['h_proj']}</h2><div class="proj">{proj}</div></section>
  </main>
  <aside class="side">
    <section class="list"><h2>{c['h_skills']}</h2>{''.join(f'<p>{s}</p>' for s in c['skills'])}</section>
    <section><h2>{c['h_tools']}</h2><div class="chips">{''.join(f'<span>{t}</span>' for t in c['tools'])}</div></section>
    <section class="lang"><h2>{c['h_lang']}</h2>{''.join(f'<p><b>{a}</b> &mdash; {b}</p>' for a, b in c['langs'])}</section>
    <section class="edu"><h2>{c['h_edu']}</h2><p><b>{c['edu'][0]}</b><br>{c['edu'][1]}<br><span>{c['edu'][2]}</span></p></section>
    <section><h2>{c['h_brands']}</h2><div class="chips">{''.join(f'<span>{b}</span>' for b in c['brands'])}</div></section>
  </aside>
</div>
<div class="foot"><span>Andrea Bonilla · {c['role']}</span><span>{c['port']}</span></div>
</div></body></html>"""

os.makedirs(OUT, exist_ok=True)
for L in T:
    open(os.path.join(OUT, f'cv_{L}.html'), 'w', encoding='utf-8').write(build(L))
print('ok')

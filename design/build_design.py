from pathlib import Path
import re,shutil
R=Path(__file__).resolve().parent.parent
D=R/'design'
source=(R/'docs/index.html').read_text(encoding='utf-8')
hero='''<section class="design-hero" aria-labelledby="design-title"><div class="wrap hero-panels"><div class="hero-copy-panel"><p class="hero-kicker">НЕВАСТРОЙ / ГЕНЕРАЛЬНЫЙ ПОДРЯД</p><h1 id="design-title">Строительная компания<br> полного цикла в Минске<span class="orange">.</span></h1><p class="hero-lead">Промышленные, коммерческие и гражданские объекты. От подготовки площадки до инженерных сетей и благоустройства.</p><button class="btn primary hero-action" data-inquiry="">Обсудить проект <span aria-hidden="true">↗</span></button><div class="hero-facts"><a href="uslugi/index.html"><img src="assets/photo-4.webp" alt=""><strong>13<span> /</span></strong><p>направлений<br>строительных работ</p></a><a href="nasha-tekhnika/index.html"><img src="assets/photo-2.webp" alt=""><strong>16<span> /</span></strong><p>позиций техники<br>в каталоге</p></a><a href="o-kompanii/index.html"><img src="assets/photo-0.webp" alt=""><strong>2004</strong><p>год основания<br>по данным компании</p></a></div></div><div class="hero-photo-panel"><img class="belexpo-photo" src="design/assets/belexpo-editorial.png" alt="Архитектурная визуализация выставочного центра BELEXPO на основе фотографии" fetchpriority="high"><a class="photo-phone" href="tel:+375296696620">+375 (29) 669-66-20</a><a class="photo-project" href="obekty/belexpo/index.html"><span>ОБЪЕКТ ИЗ ПОРТФОЛИО</span><strong>BELEXPO</strong><p>Благоустройство территории</p><span class="round-link" aria-hidden="true">↗</span></a></div></div></section>'''
source=re.sub(r'<section class="hero".*?(?=<section id="services")',hero,source,count=1,flags=re.S)
source=source.replace('<base href="./">','<base href="../">').replace('<link rel="stylesheet" href="assets/motion/motion.css">','<link rel="stylesheet" href="assets/motion/motion.css"><link rel="stylesheet" href="design/style.css">')
source=source.replace('href="index.html#','href="design/index.html#')
source=source.replace('href="index.html"','href="design/index.html"')
source=source.replace('Концепция нового сайта','Дизайн главной · Вариант 02')
source=source.replace('<title>Строительная компания полного цикла в Минске — НЕВАСТРОЙ · Прототип</title>','<title>НЕВАСТРОЙ — дизайн главной страницы</title>')
source=source.replace('Фотографии: neva.by · Независимый прототип','Фото: neva.by · BELEXPO на первом экране — AI-визуализация')
photos=[1,3,4,0,2,7]
count=[0]
def service(match):
 i=count[0];count[0]+=1
 return match[0].replace('<span class="service-bottom">',f'<img class="service-visual" src="assets/photo-{photos[i%6]}.webp" alt="" loading="lazy"><span class="service-bottom">')
source=re.sub(r'<a class="service-card card".*?</a>',service,source,flags=re.S)
(D/'index.html').write_text(source,encoding='utf-8')
target=R/'docs/design';target.mkdir(parents=True,exist_ok=True)
def design_links(page):
 def replace(m):
  href=m[1]
  if '.html' in href and not re.match(r'^[a-zA-Z]+:|//',href) and not href.startswith('design/'):
   href='design/'+href
  return 'href="'+href+'"'
 return re.sub(r'href="([^\"]+)"',replace,page)
pages=[p for p in (R/'docs').rglob('*.html') if 'design' not in p.relative_to(R/'docs').parts and 'assets' not in p.relative_to(R/'docs').parts]
for path in pages:
 rel=path.relative_to(R/'docs')
 if rel.as_posix()=='index.html':page=source
 else:
  page=path.read_text(encoding='utf-8');depth=len(rel.parts)-1
  page=re.sub(r'<base href="[^\"]*">','<base href="'+('../'*(depth+1))+'">',page)
  page=page.replace('<link rel="stylesheet" href="assets/motion/motion.css">','<link rel="stylesheet" href="assets/motion/motion.css"><link rel="stylesheet" href="design/style.css">')
  page=page.replace('Концепция нового сайта','Дизайн сайта · Вариант 02')
 page=design_links(page)
 for root in [D,target]:
  out=root/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(page,encoding='utf-8')
shutil.copy2(D/'style.css',target/'style.css')
if (D/'assets').exists():shutil.copytree(D/'assets',target/'assets',dirs_exist_ok=True)
print(f'Design built: {len(pages)} pages; original prototype preserved.')

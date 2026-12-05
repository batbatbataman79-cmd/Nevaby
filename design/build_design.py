from pathlib import Path
import re,shutil,hashlib
from company_page import render_company
from service_page import render_general_contract
from specialist_pages import render_specialist
from service_content import SERVICES
from objects_page import render_objects
from equipment_page import render_equipment
from preloader import preloader
from calculator import calculator
R=Path(__file__).resolve().parent.parent
D=R/'design'
source=(R/'docs/index.html').read_text(encoding='utf-8')
hero='''<section class="design-hero" aria-labelledby="design-title"><div class="wrap hero-panels"><div class="hero-copy-panel"><p class="hero-kicker">НЕВАСТРОЙ / ГЕНЕРАЛЬНЫЙ ПОДРЯД</p><div class="hero-message"><h1 id="design-title"><span class="hero-title-line">Строительная компания</span> <span class="hero-title-line">полного цикла</span> <span class="hero-title-line">в Минске<span class="orange">.</span></span></h1><p class="hero-lead">Промышленные, коммерческие и гражданские объекты. От подготовки площадки до инженерных сетей и благоустройства.</p><button class="btn primary hero-action" data-inquiry="">Обсудить проект <span aria-hidden="true">↗</span></button></div><div class="hero-facts"><a href="uslugi/index.html"><img src="assets/photo-4.webp" alt=""><strong>13<span> /</span></strong><p>направлений<br>строительных работ</p></a><a href="nasha-tekhnika/index.html"><img src="assets/photo-2.webp" alt=""><strong>16<span> /</span></strong><p>позиций техники<br>в каталоге</p></a><a href="o-kompanii/index.html"><img src="assets/photo-0.webp" alt=""><strong>2004</strong><p>год основания<br>по данным компании</p></a></div></div><div class="hero-photo-panel"><img class="belexpo-photo" src="design/assets/belexpo-editorial.webp" alt="Архитектурная визуализация выставочного центра BELEXPO на основе фотографии" fetchpriority="high"><a class="photo-phone" href="tel:+375296696620">+375 (29) 669-66-20</a><a class="photo-project" href="obekty/belexpo/index.html"><span>ОБЪЕКТ ИЗ ПОРТФОЛИО</span><strong>BELEXPO</strong><p>Благоустройство территории</p><span class="round-link" aria-hidden="true">↗</span></a></div></div></section>'''
source=re.sub(r'<section class="hero".*?(?=<section id="services")',hero,source,count=1,flags=re.S)
source=source.replace('<base href="./">','<base href="../">').replace('<link rel="stylesheet" href="assets/motion/motion.css">','<link rel="stylesheet" href="assets/motion/motion.css"><link rel="stylesheet" href="design/style.css">')
source=source.replace('href="index.html#','href="design/index.html#')
source=source.replace('href="index.html"','href="design/index.html"')
source=source.replace('Концепция нового сайта','Дизайн главной · Вариант 02')
source=source.replace('<title>Строительная компания полного цикла в Минске — НЕВАСТРОЙ · Прототип</title>','<title>НЕВАСТРОЙ — дизайн главной страницы</title>')
source=source.replace('Фотографии: neva.by · Независимый прототип','Фото: neva.by · Визуализации первого экрана созданы с AI')
about = '<section class="section about-section" aria-labelledby="about-title"><div class="wrap about-layout"><div class="about-intro"><h2 id="about-title">Строительство<br>как система.</h2><p>Объединяем общестроительные, монтажные и инженерные работы. Строим и реконструируем промышленные, коммерческие и гражданские объекты.</p><a class="about-company-link" href="o-kompanii/index.html">Подробнее о компании<span aria-hidden="true">↗</span></a></div><div class="about-directions"><a class="about-direction" href="uslugi/generalny-podryad/index.html"><img src="design/assets/about-structure.webp" alt="" loading="lazy" decoding="async"><div><h3>Строительные работы</h3><p>От фундаментов и каркаса до отделки здания.</p></div></a><a class="about-direction" href="uslugi/naruzhnoe-vodosnabzhenie/index.html"><img src="design/assets/about-networks.webp" alt="" loading="lazy" decoding="async"><div><h3>Инженерные сети</h3><p>Монтаж наружных сетей и внутренних инженерных систем.</p></div></a><a class="about-direction" href="uslugi/blagoustroystvo/index.html"><img src="design/assets/about-landscape.webp" alt="" loading="lazy" decoding="async"><div><h3>Благоустройство</h3><p>Дорожные покрытия, тротуарная плитка и озеленение территории.</p></div></a></div><img class="about-frame-model" src="design/assets/about-frame.webp" alt="Иллюстрация каркаса промышленного здания" loading="lazy" decoding="async"></div></section>'
source=re.sub(r'<section class="section about-section">.*?</section>',about,source,count=1,flags=re.S)
source=source.replace('Визуализации первого экрана созданы с AI','Визуализации первого экрана и иллюстрации о компании созданы с AI')
photos=[1,3,4,0,2,7]
count=[0]
def service(match):
 i=count[0];count[0]+=1
 return match[0].replace('<span class="service-bottom">',f'<img class="service-visual" src="assets/photo-{photos[i%6]}.webp" alt="" loading="lazy"><span class="service-bottom">')
source=re.sub(r'<a class="service-card card".*?</a>',service,source,flags=re.S)

form_markup = r'<form class="inline-inquiry"><div class="inline-fields"><label><span class="sr-only">Ваше имя</span><input name="name" autocomplete="name" required maxlength="100" placeholder="Имя"></label><label><span class="sr-only">Номер телефона</span><input name="phone" type="tel" autocomplete="tel" required pattern="(?=(?:[^0-9]*[0-9]){7,15}[^0-9]*$)[+]?[0-9\(\) .\-]{7,24}" title="Введите номер телефона: от 7 до 15 цифр" maxlength="25" placeholder="+375 (__) ___-__-__"></label></div><label class="inline-consent"><input type="checkbox" name="consent" required><span>Принимаю <button type="button" data-legal="terms">пользовательское соглашение</button> и <button type="button" data-legal="privacy">политику конфиденциальности</button>.</span></label><button class="btn primary" type="submit">Отправить заявку <span aria-hidden="true">↗</span></button><p class="inline-result" role="status">Демонстрационная форма. Данные не отправляются.</p></form>'
source=re.sub(r'(<section class="contact-band">.*?<div class="cta-row"><h2>.*?</h2>)<div>.*?</div>(</div></div></section>)',lambda m:m[1]+form_markup+m[2],source,count=1,flags=re.S)
legal_dialogs=''.join('<dialog id="legal-'+key+'" aria-labelledby="legal-'+key+'-title"><button class="dialog-close" aria-label="Закрыть окно">×</button><h2 id="legal-'+key+'-title">'+title+'</h2><p>Здесь будет размещён утверждённый компанией текст документа. В прототипе показан пример расположения ссылки; форма не отправляет и не сохраняет данные.</p><button class="btn primary" data-close>Закрыть</button></dialog>' for key,title in [('terms','Пользовательское соглашение'),('privacy','Политика конфиденциальности')])
source=source.replace('</body>',legal_dialogs+'</body>')

(D/'index.html').write_text(source,encoding='utf-8')
target=R/'docs/design';target.mkdir(parents=True,exist_ok=True)
def design_links(page):
 def replace(m):
  href=m[1]
  if '.html' in href and not re.match(r'^[a-zA-Z]+:|//',href) and not href.startswith('design/'):
   href='design/'+href
  return 'href="'+href+'"'
 return re.sub(r'href="([^\"]+)"',replace,page)
def remove_heading_periods(page):
 def clean(match):
  content=re.sub(r'\.(?=(?:\s|</[^>]+>)*$)','',match[2])
  content=re.sub(r'<span class="orange">\s*</span>','',content)
  return match[1]+content+match[3]
 return re.sub(r'(<h[1-6]\b[^>]*>)(.*?)(</h[1-6]>)',clean,page,flags=re.S|re.I)

def bind_prepositions(page):
 # Keep attributes, scripts and styles byte-for-byte; only typeset visible text.
 parts=re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<[^>]+>)',page,flags=re.S|re.I)
 for i in range(0,len(parts),2):
  parts[i]=re.sub(r'(?<![\w-])(в|во|к|ко|с|со|у|о|об|обо|на|по|из|от|до|за|под|над|при|про|для|без|через|перед|между|и|а)(?: |\t)+(?=\S)',lambda m:m[1]+'\u00a0',parts[i],flags=re.I)
  if i+1<len(parts) and re.match(r'<(?:a|button|strong|em|span)\b',parts[i+1],re.I):
   parts[i]=re.sub(r'(?<![\w-])(в|во|к|ко|с|со|у|о|об|обо|на|по|из|от|до|за|под|над|при|про|для|без|через|перед|между|и|а) +$',lambda m:m[1]+'\u00a0',parts[i],flags=re.I)
 return ''.join(parts)

versions={name:hashlib.sha256(path.read_bytes()).hexdigest()[:10] for name,path in [('design/style.css',D/'style.css'),('design/interactions.js',D/'interactions.js'),('assets/app.js',R/'docs/assets/app.js')]}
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
 page=re.sub(r'<div class="prototype-bar">.*?</div></div>','',page,flags=re.S)
 page=re.sub(r'<p class="(?:eyebrow|hero-kicker)">.*?</p>','',page,flags=re.S)
 page=re.sub(r'<span class="eyebrow">.*?</span>','',page,flags=re.S)
 page=re.sub(r'<span class="service-category">.*?</span>','',page,flags=re.S)
 page=page.replace(' data-moment="word-highlight"','')
 page=page.replace('<script src="assets/app.js" defer></script>','<script src="assets/app.js" defer></script><script src="design/interactions.js" defer></script>')
 if rel.as_posix()=='index.html':
  page=page.replace('<span>ОБЪЕКТ ИЗ ПОРТФОЛИО</span>','')
  page=page.replace('<div class="hero-photo-panel">','<div class="hero-photo-panel" role="region" aria-label="Проекты компании" aria-roledescription="карусель">')
  controls='<div class="hero-controls"><button data-slide="previous" aria-label="Предыдущий проект">←</button><button data-slide="next" aria-label="Следующий проект">→</button><span class="slide-status" aria-live="off">1 / 3</span></div>'
  page=page.replace('<span class="round-link" aria-hidden="true">↗</span></a></div></div></section>','<span class="round-link" aria-hidden="true">↗</span></a>'+controls+'</div></div></section>',1)
 if rel.as_posix()=='kontakty/index.html':
  page=re.sub(r'(<div class="legal-head"><h2>.*?</h2>)<p>.*?</p>',r'\1',page,count=1,flags=re.S)
 if rel.as_posix()=='sertifikaty/index.html':
  page=re.sub(r'<div class="notice"><strong>Сканы из действующей структуры старого сайта</strong><p>.*?</p></div>','',page,count=1,flags=re.S)
 if rel.as_posix()=='blog/index.html':
  page=re.sub(r'<p class="intro">.*?</p>','',page,count=1,flags=re.S)
 if rel.as_posix()=='o-kompanii/index.html':page=render_company(page)
 if rel.as_posix()=='obekty/index.html':page=render_objects(page)
 if rel.as_posix()=='nasha-tekhnika/index.html':page=render_equipment(page)
 if rel.as_posix()=='uslugi/generalny-podryad/index.html':page=render_general_contract(page)
 if len(rel.parts)==3 and rel.parts[0]=='uslugi' and rel.parts[1] in SERVICES:page=render_specialist(page,rel.parts[1])
 page=calculator(page)
 page=remove_heading_periods(page)
 page=bind_prepositions(page)
 page=preloader(page)
 for asset,version in versions.items():page=page.replace('"'+asset+'"','"'+asset+'?v='+version+'"')
 for root in [D,target]:
  out=root/rel;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(page,encoding='utf-8')
shutil.copy2(D/'style.css',target/'style.css')
shutil.copy2(D/'interactions.js',target/'interactions.js')
shutil.copy2(D/'company.css',target/'company.css')
shutil.copy2(D/'services.css',target/'services.css')
shutil.copy2(D/'services.js',target/'services.js')
for name in ['objects.css','objects.js','projects.json']:shutil.copy2(D/name,target/name)
shutil.copy2(D/'equipment.css',target/'equipment.css')
for name in ['preloader.css','preloader.js']:shutil.copy2(D/name,target/name)
for name in ['calculator.css','calculator.js']:shutil.copy2(D/name,target/name)
if (D/'assets').exists():shutil.copytree(D/'assets',target/'assets',dirs_exist_ok=True)
print(f'Design built: {len(pages)} pages; original prototype preserved.')

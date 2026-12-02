from pathlib import Path
import re,shutil
R=Path(__file__).resolve().parent.parent
D=R/'design'
source=(R/'docs/index.html').read_text(encoding='utf-8')
hero='''<section class="design-hero" aria-labelledby="design-title"><div class="wrap hero-stage"><p class="hero-kicker">ГЕНЕРАЛЬНЫЙ ПОДРЯДЧИК / МИНСК, БЕЛАРУСЬ</p><h1 id="design-title"><span>СТРОИТЕЛЬСТВО</span><span class="title-second">ПОЛНОГО ЦИКЛА<span class="orange">.</span></span></h1><div class="hero-description"><p>Промышленные, коммерческие<br>и гражданские объекты.<br>От площадки до благоустройства.</p><button class="btn primary" data-inquiry="">Обсудить проект</button></div><img class="belexpo-cutout" src="design/assets/belexpo-cutout.png" alt="Здание Минского международного выставочного центра BELEXPO на прозрачном фоне"><div class="hero-object-note"><span>ОБЪЕКТ ИЗ ПОРТФОЛИО</span><strong>BELEXPO</strong><p>Благоустройство территории<br>и инженерная инфраструктура</p><a href="obekty/belexpo/index.html">Посмотреть проект ↗</a></div><div class="hero-label"><span class="orange">/</span><p>Создаём основу<br>будущего.</p></div><div class="hero-bottom"><span>СТРОИТЕЛЬСТВО / РЕКОНСТРУКЦИЯ / ИНЖЕНЕРНЫЕ СЕТИ</span><a href="design/index.html#services">К направлениям ↓</a></div></div></section>'''
source=re.sub(r'<section class="hero".*?(?=<section id="services")',hero,source,count=1,flags=re.S)
source=source.replace('<base href="./">','<base href="../">').replace('<link rel="stylesheet" href="assets/motion/motion.css">','<link rel="stylesheet" href="assets/motion/motion.css"><link rel="stylesheet" href="design/style.css">')
source=source.replace('href="index.html#','href="design/index.html#')
source=source.replace('href="index.html"','href="design/index.html"')
source=source.replace('Концепция нового сайта','Дизайн главной · Вариант 01')
source=source.replace('<title>Строительная компания полного цикла в Минске — НЕВАСТРОЙ · Прототип</title>','<title>НЕВАСТРОЙ — дизайн главной страницы</title>')
photos=[1,3,4,0,2,7]
count=[0]
def service(match):
 i=count[0];count[0]+=1
 return match[0].replace('<span class="service-bottom">',f'<img class="service-visual" src="assets/photo-{photos[i%6]}.webp" alt="" loading="lazy"><span class="service-bottom">')
source=re.sub(r'<a class="service-card card".*?</a>',service,source,flags=re.S)
(D/'index.html').write_text(source,encoding='utf-8')
target=R/'docs/design';target.mkdir(parents=True,exist_ok=True)
for name in ['index.html','style.css']:shutil.copy2(D/name,target/name)
if (D/'assets').exists():shutil.copytree(D/'assets',target/'assets',dirs_exist_ok=True)
print('Design home built; prototype pages unchanged.')

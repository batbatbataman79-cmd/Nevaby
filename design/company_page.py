"""The about-page composition, reusing the site's header, dialogs and contacts."""
from pathlib import Path
import hashlib
import json
import re

URL = 'https://batbatbataman79-cmd.github.io/Nevaby/design/o-kompanii/index.html'
TITLE = 'О компании НЕВАСТРОЙ — строительная организация в Минске'
DESCRIPTION = 'НЕВАСТРОЙ (ООО «Авикомтрейд») — строительная компания из Минска. Генеральный подряд, строительство и реконструкция объектов в Беларуси. Опыт, компетенции и реализованные проекты.'


def render_company(page):
    contacts = re.search(r'<section class="location-section".*?</section>', page, re.S)[0]
    breadcrumbs = re.search(r'<div class="breadcrumbs">.*?</div>', page, re.S)[0]
    main = '''<main id="main">
<section class="co-hero" aria-labelledby="company-title"><div class="wrap">BREADCRUMBS
<div class="co-hero-copy"><h1 id="company-title">Строим сегодня.<br>Создаём основу будущего<span class="orange">.</span></h1><p>НЕВАСТРОЙ — строительная компания из Минска, специализирующаяся на генеральном подряде, строительстве и реконструкции объектов промышленного, гражданского и коммерческого назначения в Беларуси.</p></div>
<picture class="co-hero-picture"><img src="design/assets/company/hero-1920.webp" srcset="design/assets/company/hero-768.webp 768w, design/assets/company/hero-1280.webp 1280w, design/assets/company/hero-1920.webp 1920w" sizes="(max-width:639px) calc(100vw - 32px), (max-width:850px) calc(100vw - 48px), (max-width:1408px) calc(100vw - 80px), 1328px" width="1914" height="822" alt="Архитектурная AI-иллюстрация промышленного здания с бетонным и стальным каркасом" fetchpriority="high" decoding="async"></picture></div></section>
<section class="co-stats" aria-label="Компания в цифрах"><div class="wrap"><dl>
<div><dt>2013</dt><dd>Самые ранние проекты в опубликованном портфолио</dd></div>
<div><dt>5</dt><dd>Ключевых направлений строительной деятельности</dd></div>
<div><dt>18</dt><dd>Видов строительно-монтажных работ</dd></div>
<div><dt>3</dt><dd>Основных сегмента строительства</dd></div>
</dl></div></section>
<section class="co-section co-expertise" aria-labelledby="expertise-title"><div class="wrap co-expertise-grid"><div class="co-expertise-copy"><h2 id="expertise-title">Инженерная экспертиза.<br>Ответственность за результат.</h2>
<div class="co-prose"><p>НЕВАСТРОЙ — строительная компания, объединяющая компетенции в области генерального подряда, проектной подготовки, строительных и инженерных работ.</p>
<p>Мы работаем с объектами промышленного, гражданского и коммерческого назначения, обеспечивая комплексный подход к реализации строительных проектов.</p>
<p>Деятельность компании охватывает различные этапы строительства — от разработки проектно-сметной документации и подготовки строительной площадки до монтажа конструкций, инженерных систем и технологического оборудования.</p>
<p>Профессионализм специалистов, ответственность за выполнение обязательств и внимание к качеству работ лежат в основе подхода НЕВАСТРОЙ к строительству.</p></div></div>
<picture class="co-detail-picture"><img src="design/assets/company/detail-960.webp" srcset="design/assets/company/detail-480.webp 480w, design/assets/company/detail-960.webp 960w" sizes="(max-width:850px) calc(100vw - 48px), 42vw" width="960" height="1200" alt="AI-иллюстрация соединения стальных балок и бетонных колонн промышленного каркаса" loading="lazy" decoding="async"></picture></div></section>
<section class="co-section co-history" aria-labelledby="history-title"><div class="wrap"><div class="co-section-intro"><h2 id="history-title">Опыт, воплощённый<br>в строительных проектах.</h2><p>Портфолио НЕВАСТРОЙ объединяет проекты различных масштабов и назначений. Опубликованные работы охватывают строительство и реконструкцию коммерческих, промышленных, жилых и инфраструктурных объектов в Беларуси.</p></div>
<ol class="co-timeline">
<li><div class="co-period">2013–2015</div><div><h3>Развитие строительных компетенций</h3><p>Работы на административных, торговых, общественных и производственных объектах. Участие в строительстве и реконструкции зданий в Минске и регионах Беларуси.</p></div></li>
<li><div class="co-period">2016–2018</div><div><h3>Комплексные строительные проекты</h3><p>Генеральный подряд, строительство складских и торговых объектов, реконструкция зданий, фасадные работы и благоустройство территорий.</p></div></li>
<li><div class="co-period">2019–2020</div><div><h3>Жилые комплексы и инфраструктура</h3><p>Выполнение инженерных работ, наружного электроснабжения, благоустройства и озеленения на объекте жилого комплекса в агрогородке Ратомка.</p></div></li>
<li><div class="co-period">С 2020 года<span>по опубликованному портфолио</span></div><div><h3>Проекты городского масштаба</h3><p>Участие в реализации многофункционального комплекса «Минск-Мир», включая инженерные сети и благоустройство территории.</p></div></li>
</ol><p class="co-source">Периоды и объём участия — по <a href="https://www.neva.by/index-3.html" target="_blank" rel="noopener noreferrer">опубликованному портфолио компании</a>. 2013 год не является датой основания.</p></div></section>
<section class="co-section co-cta" aria-labelledby="dialogue-title"><div class="wrap"><div class="co-cta-panel"><h2 id="dialogue-title">Большие проекты<br>начинаются с диалога.</h2><div><p>Расскажите нам о вашем строительном проекте. Изучим поставленные задачи, исходную документацию и подготовим предложение с учётом специфики объекта.</p><button class="btn primary" data-inquiry="">Обсудить проект</button></div></div></div></section>
<section class="co-section co-resources" aria-labelledby="resources-title"><div class="wrap co-resources-grid"><div><h2 id="resources-title">Компетенции.<br>Ресурсы. Квалификация.</h2><ul class="co-service-links"><li><a href="design/uslugi/index.html">Строительно-монтажные работы</a></li><li><a href="design/uslugi/generalny-podryad/index.html">Организация и управление строительством</a></li><li><a href="design/uslugi/generalny-podryad/index.html#overview">Проектная подготовка</a></li><li><a href="design/uslugi/generalny-podryad/index.html#scope">Строительство объектов под ключ</a></li><li><a href="design/uslugi/montazh-metallokonstruktsiy/index.html">Монтаж конструкций и технологического оборудования</a></li></ul></div><div class="co-resource-links"><a href="design/sertifikaty/index.html"><h3>Сертификаты и аттестаты</h3><p>Документы компании для ознакомления и оценки подрядчика.</p></a><a href="design/nasha-tekhnika/index.html"><h3>Строительная техника</h3><p>Каталог машин, механизмов и оборудования.</p></a><a href="design/obekty/index.html"><h3>Реализованные объекты</h3><p>Портфолио и конкретные виды выполненных работ.</p></a></div></div></section>
<section class="co-section co-projects" aria-labelledby="work-title"><div class="wrap"><div class="co-section-intro"><h2 id="work-title">Разные объекты.<br>Конкретный вклад.</h2><p>Показываем реальные фотографии из портфолио и работы, выполненные компанией на объектах.</p></div><div class="co-project-grid"><a href="design/obekty/ratomka/index.html"><img src="design/assets/company/ratomka.webp" alt="Благоустроенный двор жилого комплекса в Ратомке из портфолио НЕВАСТРОЙ" width="370" height="322" loading="lazy" decoding="async"><h3>Жилой комплекс в Ратомке</h3><p>Инженерные сети, наружное электроснабжение, благоустройство и озеленение.</p></a><a href="design/obekty/minsk-mir/index.html"><img src="design/assets/company/minsk-mir.webp" alt="Монтаж наружной канализации на объекте Минск-Мир из портфолио НЕВАСТРОЙ" width="370" height="320" loading="lazy" decoding="async"><h3>Комплекс «Минск-Мир»</h3><p>Генплан, благоустройство и инженерные сети. Седьмая очередь строительства.</p></a></div></div></section>
CONTACTS
</main>'''.replace('BREADCRUMBS', breadcrumbs).replace('CONTACTS', contacts)
    page = re.sub(r'<main\b.*?</main>', lambda _: main, page, count=1, flags=re.S)
    page = page.replace('<body>', '<body class="company-page">')
    page = re.sub(r'<title>.*?</title>', '<title>'+TITLE+'</title>', page)
    page = re.sub(r'<meta name="description"[^>]+>', '<meta name="description" content="'+DESCRIPTION+'">', page)
    page = re.sub(r'<meta property="og:(?:title|description)"[^>]+>', '', page)
    assets_url = 'https://batbatbataman79-cmd.github.io/Nevaby/'
    schema = {'@context':'https://schema.org','@graph':[
        {'@type':'Organization','@id':'https://www.neva.by/#organization','name':'НЕВАСТРОЙ','legalName':'ООО «Авикомтрейд»','taxID':'191773148','url':'https://www.neva.by/','logo':assets_url+'assets/compact_color.svg','telephone':'+375296696620','email':'avik@neva.by','address':{'@type':'PostalAddress','addressCountry':'BY','addressLocality':'Минск','streetAddress':'пр-т Машерова, 25-3, комната 409','postalCode':'220002'}},
        {'@type':'AboutPage','@id':URL+'#webpage','url':URL,'name':TITLE,'description':DESCRIPTION,'inLanguage':'ru','about':{'@id':'https://www.neva.by/#organization'},'breadcrumb':{'@id':URL+'#breadcrumbs'}},
        {'@type':'BreadcrumbList','@id':URL+'#breadcrumbs','itemListElement':[{'@type':'ListItem','position':1,'name':'Главная','item':assets_url+'design/'},{'@type':'ListItem','position':2,'name':'О компании','item':URL}]}
    ]}
    version=hashlib.sha256((Path(__file__).parent/'company.css').read_bytes()).hexdigest()[:10]
    metadata = '<link rel="canonical" href="'+URL+'"><meta property="og:title" content="'+TITLE+'"><meta property="og:description" content="'+DESCRIPTION+'"><meta property="og:type" content="website"><meta property="og:locale" content="ru_BY"><meta property="og:url" content="'+URL+'"><meta property="og:image" content="'+assets_url+'design/assets/company/hero-1920.webp"><meta property="og:image:alt" content="Архитектурная AI-иллюстрация промышленного объекта"><link rel="stylesheet" href="design/company.css?v='+version+'"><script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>'
    page = page.replace('</head>', metadata+'</head>')
    page = page.replace('Фотографии: neva.by · Независимый прототип', 'Фото проектов: neva.by · Архитектурные иллюстрации: AI')
    return page

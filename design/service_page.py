"""Shared service-page components and the approved general-contracting reference."""
from pathlib import Path
from html import escape
import hashlib
import json
import re

ROOT = Path(__file__).parent
ASSET = 'design/assets/services/generalny-podryad/'
URL = 'https://batbatbataman79-cmd.github.io/Nevaby/design/uslugi/generalny-podryad/index.html'
TITLE = 'Генеральный подряд в Минске и Беларуси — НЕВАСТРОЙ'
DESCRIPTION = 'НЕВАСТРОЙ — генеральный подрядчик в Минске и Беларуси. Промышленное, гражданское и коммерческое строительство. Комплекс строительных и инженерных работ.'


def photo(name, alt, sizes='(max-width:850px) calc(100vw - 48px), 50vw', hero=False, *, folder='generalny-podryad'):
    from PIL import Image
    large = ROOT/'assets/services'/folder/f'{name}-large.webp'
    width, height = Image.open(large).size
    small_width = Image.open(large.with_name(f'{name}-small.webp')).width
    loading = 'fetchpriority="high"' if hero else 'loading="lazy"'
    asset = f'design/assets/services/{folder}/'
    return f'<picture class="sv-picture"><img src="{asset}{name}-large.webp" srcset="{asset}{name}-small.webp {small_width}w, {asset}{name}-large.webp {width}w" sizes="{sizes}" width="{width}" height="{height}" alt="{escape(alt)}" {loading} decoding="async"></picture>'


def section(id, content, kind=''):
    return f'<section class="sv-section {kind}" id="{id}" aria-labelledby="{id}-title"><div class="wrap">{content}</div></section>'


def heading(id, title, description='', split=True):
    return f'<div class="sv-heading{ " sv-heading-split" if split else ""}"><h2 id="{id}-title">{title}</h2>'+ (f'<p>{description}</p>' if description else '')+'</div>'


def inquiry(label='Обсудить проект', service='Генеральный подряд'):
    return f'<button class="btn primary" data-inquiry="{escape(service)}">{label}<span aria-hidden="true">↗</span></button>'


def cta(id, title, description, label='Запросить коммерческое предложение', final=False, service='Генеральный подряд'):
    return section(id,f'<div class="sv-cta-panel">{heading(id,title,split=False)}<div><p>{description}</p>{inquiry(label,service)}</div></div>','sv-cta'+(' sv-final' if final else ''))


BENEFITS = [
    ('Комплексный подход','Организация строительных и инженерных работ в рамках одного проекта.'),
    ('Единый подрядчик','Координация согласованного комплекса строительных задач.'),
    ('Разные типы объектов','Промышленное, гражданское и коммерческое строительство.'),
    ('Проектный подход','Выполнение работ с учётом технической документации и требований заказчика.')]
TYPES = [
    ('industrial','Промышленные объекты','Производственные здания, предприятия и промышленная инфраструктура.'),
    ('warehouse','Складские и логистические комплексы','Складские помещения, распределительные центры и логистическая инфраструктура.'),
    ('commercial','Коммерческая недвижимость','Торговые, административные и офисные здания.'),
    ('civil','Гражданское строительство','Жилые здания, общественные объекты и сопутствующая инфраструктура.'),
    ('reconstruction','Реконструкция зданий','Модернизация существующих объектов с учётом их назначения и технического состояния.')]
WORKS = [
    ('Подготовка проекта', [('Организация и управление строительством',None),('Проектно-сметная подготовка',None),('Подготовка строительной площадки','zemlyanye-raboty')]),
    ('Строительные конструкции', [('Общестроительные работы',None),('Устройство фундаментов',None),('Возведение строительных конструкций',None),('Монтаж металлоконструкций','montazh-metallokonstruktsiy')]),
    ('Инженерное оснащение и завершение', [('Наружные и внутренние инженерные сети','santekhnicheskie-raboty'),('Кровельные и отделочные работы',None),('Монтаж технологического оборудования',None),('Благоустройство территории','blagoustroystvo')])]
STEPS = [
    ('Изучение задачи','Анализ исходных данных, технического задания и проектной документации.'),
    ('Подготовка предложения','Определение предполагаемого состава работ, стоимости и условий сотрудничества.'),
    ('Согласование проекта','Уточнение технических решений, сроков и обязательств сторон.'),
    ('Реализация','Организация строительных и монтажных работ в соответствии с согласованным проектом.'),
    ('Приёмка','Завершение работ и передача предусмотренной договором документации.')]
FAQ = [
    ('Что входит в услуги генерального подрядчика?','Организация строительства, координация согласованного комплекса работ и выполнение предусмотренных проектом строительных и монтажных задач. Конкретный состав определяется договором.'),
    ('Какие объекты строит НЕВАСТРОЙ?','Компания работает с объектами промышленного, гражданского и торгового назначения, включая складские, административные и коммерческие здания.'),
    ('Как рассчитывается стоимость генерального подряда?','Стоимость зависит от объёма работ, назначения объекта, проектных решений, материалов, инженерного оснащения и условий строительства.'),
    ('Можно ли заказать реконструкцию существующего здания?','Реконструкция входит в заявленные направления деятельности компании. Возможность выполнения конкретных работ определяется после изучения объекта и проектной документации.'),
    ('Какие документы необходимы для подготовки предложения?','Для предварительной оценки желательно предоставить техническое задание, сведения об объекте, проектную документацию и предполагаемые сроки реализации.'),
    ('Можно ли заказать отдельные строительные работы?','Компания выполняет различные виды строительных и монтажных работ. Возможность отдельного заказа необходимо уточнять в зависимости от объёма и специфики проекта.')]
CASES = [
    ('rokossovskogo','Объект торговли на проспекте Рокоссовского','Минск','2017','Торговое здание','Генподрядчик. Комплекс работ подготовительного периода.','case-rokossovskogo',366,274),
    ('warehouse','Административно-складское здание с ПТО','Бобруйск, ул. Орджоникидзе','2016','Складской и сервисный комплекс','Генеральный подряд: весь комплекс работ, включая здание шиномонтажа.','case-warehouse',370,224),
    ('praktik','Магазин строительных материалов «Практик»','Бобруйск, ул. Гоголя, 170а','2016','Торговый объект','Генеральный подряд: весь комплекс работ.','case-praktik',370,224)]


def render_general_contract(page):
    contacts = re.search(r'<section class="location-section".*?</section>',page,re.S)[0]
    crumbs = '<div class="breadcrumbs"><a href="design/index.html">Главная</a><span>/</span><a href="design/uslugi/index.html">Услуги</a><span>/</span><span aria-current="page">Генеральный подряд</span></div>'
    hero = '<section class="sv-hero" aria-labelledby="service-title"><div class="wrap">'+crumbs+'<div class="sv-hero-copy"><h1 id="service-title">Генеральный подряд<br>в строительстве<span class="orange">.</span></h1><div><p>НЕВАСТРОЙ — генеральный подрядчик в Минске и Беларуси. Реализуем проекты промышленного, гражданского и коммерческого назначения, объединяя организацию строительства, общестроительные, монтажные и инженерные работы.</p><div class="sv-actions">'+inquiry()+'<a class="sv-text-link" href="design/obekty/index.html">Реализованные объекты<span aria-hidden="true">↗</span></a></div></div></div>'+photo('hero','Архитектурная AI-иллюстрация строительства промышленно-коммерческого комплекса','(max-width:639px) calc(100vw - 32px), (max-width:850px) calc(100vw - 48px), (max-width:1440px) calc(100vw - 112px), 1328px',hero=True)+'</div></section>'
    benefits = '<section class="sv-benefits" aria-label="Преимущества генерального подряда"><div class="wrap"><dl class="sv-benefit-grid">'+''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t,d in BENEFITS)+'</dl></div></section>'
    overview = section('overview','<div class="sv-overview-grid">'+photo('coordination','AI-иллюстрация координации работ на строительстве бетонного каркаса')+'<div>'+heading('overview','Комплексное управление строительством',split=False)+'<div class="sv-prose"><p>Генеральный подряд — комплексная организация строительного процесса, при которой генеральный подрядчик отвечает за выполнение согласованного объёма работ и координацию участников строительства.</p><p>НЕВАСТРОЙ реализует проекты различного назначения, объединяя общестроительные, монтажные, отделочные и инженерные работы.</p><p>Комплексный подход позволяет согласовать последовательность выполнения строительных задач, учитывать особенности объекта и организовывать работы в соответствии с проектной документацией.</p><p>Состав работ определяется техническим заданием, проектными решениями и договором с заказчиком.</p></div></div></div>')
    types = section('building-types',heading('building-types','Строим объекты<br>различного назначения','Реализуем строительные задачи для предприятий, девелоперов, торговых и логистических компаний.')+'<div class="sv-type-grid">'+''.join('<article>'+photo(name,'AI-иллюстрация: '+title.lower(),'(max-width:850px) calc(100vw - 48px), 50vw' if i==0 else '(max-width:639px) calc(100vw - 32px), 33vw')+f'<h3>{title}</h3><p>{desc}</p></article>' for i,(name,title,desc) in enumerate(TYPES))+'</div>')
    groups=''
    for title,items in WORKS:
        groups+=f'<div class="sv-work-group"><h3>{title}</h3><ul>'+''.join('<li>'+(f'<a href="design/uslugi/{slug}/index.html">{label}<span aria-hidden="true">↗</span></a>' if slug else label)+'</li>' for label,slug in items)+'</ul></div>'
    scope=section('scope',heading('scope','Что входит<br>в генеральный подряд','Состав работ формируется индивидуально в зависимости от назначения объекта, проектной документации и задач заказчика.')+'<div class="sv-works">'+groups+'</div>','sv-scope')
    mid=cta('proposal','Есть проект, который необходимо реализовать?','Предоставьте техническое задание или проектную документацию. Изучим исходные данные и определим состав работ для подготовки коммерческого предложения.')
    cases=''
    for slug,title,location,year,kind,role,img,w,h in CASES:
        cases+=f'<article class="sv-case" id="case-{slug}"><img src="{ASSET}{img}.webp" width="{w}" height="{h}" alt="{escape(title)} — реальная фотография из портфолио НЕВАСТРОЙ" loading="lazy" decoding="async"><div><h3>{title}</h3><dl><div><dt>Место</dt><dd>{location}</dd></div><div><dt>Год</dt><dd>{year}</dd></div><div><dt>Объект</dt><dd>{kind}</dd></div></dl><p>{role}</p></div></article>'
    portfolio=section('portfolio',heading('portfolio','Опыт, подтверждённый<br>проектами','Строительные проекты НЕВАСТРОЙ в Минске и регионах Беларуси.')+'<div class="sv-case-list">'+cases+'</div><div class="sv-tail"><p>Роль компании указана по <a href="https://www.neva.by/index-3.html" target="_blank" rel="noopener noreferrer">официальному портфолио</a>.</p><a class="btn outline" href="design/obekty/index.html#archive-period">Все реализованные объекты</a></div>')
    steps=section('cooperation',heading('cooperation','От проектной задачи<br>до результата','Предлагаем обсудить такую последовательность работы. Конкретные этапы, состав документации и обязательства сторон согласуются в договоре.')+'<ol class="sv-step-list">'+''.join(f'<li><span aria-hidden="true">{i:02}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for i,(t,d) in enumerate(STEPS,1))+'</ol>')
    factors=['Назначение и площадь объекта','Сложность проектных решений','Объём строительных и монтажных работ','Характеристики материалов и конструкций','Инженерное оснащение','Условия строительной площадки','Сроки реализации проекта']
    price=section('price','<div class="sv-price-grid"><div>'+heading('price','От чего зависит<br>стоимость строительства',split=False)+'<p>Стоимость генерального подряда рассчитывается индивидуально для каждого объекта. При подготовке коммерческого предложения учитываются технические характеристики здания, проектные решения, объём работ и условия их выполнения.</p></div><ul class="sv-factor-list">'+''.join(f'<li>{f}</li>' for f in factors)+'</ul></div><div class="sv-price-bottom"><p>Для подготовки более точного расчёта необходимо предоставить техническое задание, проектную документацию и информацию об объекте.</p>'+inquiry('Получить расчёт стоимости')+'</div>','sv-price')
    trust=[('Комплекс строительных компетенций','Объединение общестроительных, инженерных и специализированных работ.','design/uslugi/index.html'),('Практический опыт','Участие в строительстве и реконструкции объектов различного назначения.','design/obekty/index.html'),('Технические ресурсы','Использование строительных машин, механизмов и оборудования.','design/nasha-tekhnika/index.html'),('Профессиональный подход','Выполнение работ с учётом проектных требований и согласованных обязательств.','design/o-kompanii/index.html')]
    expertise=section('expertise',heading('expertise','Инженерная экспертиза<br>на каждом этапе',split=False)+'<div class="sv-trust-list">'+''.join(f'<a href="{href}"><h3>{t}</h3><p>{d}</p><span aria-hidden="true">↗</span></a>' for t,d,href in trust)+'</div><a class="sv-text-link" href="design/sertifikaty/index.html">Сертификаты и аттестаты компании<span aria-hidden="true">↗</span></a>')
    faq=section('faq',heading('faq','Ответы на вопросы<br>о генеральном подряде',split=False)+'<div class="sv-faq">'+''.join(f'<details><summary>{q}<span aria-hidden="true">+</span></summary><div class="sv-answer"><p>{a}</p></div></details>' for q,a in FAQ)+'</div>')
    related=[('Монтаж металлоконструкций','montazh-metallokonstruktsiy'),('Земляные работы','zemlyanye-raboty'),('Монтаж инженерных систем','santekhnicheskie-raboty'),('Благоустройство территории','blagoustroystvo')]
    relations=section('related',heading('related','Другие направления<br>строительных работ',split=False)+'<div class="sv-related-links">'+''.join(f'<a href="design/uslugi/{slug}/index.html">{name}<span aria-hidden="true">↗</span></a>' for name,slug in related)+'</div>')
    final=cta('contact-project','Обсудим ваш<br>строительный проект.','Расскажите о задаче, которую необходимо реализовать. Предоставьте исходные данные для подготовки коммерческого предложения. К форме можно прикрепить техническое задание.',final=True)
    main='<main id="main">'+hero+benefits+overview+types+scope+mid+portfolio+steps+price+expertise+faq+relations+final+contacts+'</main>'
    return finish_service_page(page, main)


def finish_service_page(page, main, *, name='Генеральный подряд', h1='Генеральный подряд в строительстве', url=URL, title=TITLE, description=DESCRIPTION, asset=ASSET):
    URL, TITLE, DESCRIPTION, ASSET = url, title, description, asset
    page=re.sub(r'<main\b.*?</main>',lambda _:main,page,count=1,flags=re.S).replace('<body>','<body class="service-page">')
    page=re.sub(r'<title>.*?</title>','<title>'+TITLE+'</title>',page)
    page=re.sub(r'<meta name="description"[^>]+>','<meta name="description" content="'+DESCRIPTION+'">',page)
    page=re.sub(r'<meta property="og:(?:title|description)"[^>]+>','',page)
    site='https://batbatbataman79-cmd.github.io/Nevaby/'
    graph={'@context':'https://schema.org','@graph':[
        {'@type':'Service','@id':URL+'#service','name':h1,'serviceType':name,'description':DESCRIPTION,'url':URL,'areaServed':{'@type':'Country','name':'Беларусь'},'provider':{'@type':'Organization','@id':'https://www.neva.by/#organization','name':'НЕВАСТРОЙ','legalName':'ООО «Авикомтрейд»','url':'https://www.neva.by/'}},
        {'@type':'BreadcrumbList','@id':URL+'#breadcrumbs','itemListElement':[{'@type':'ListItem','position':i,'name':label,'item':href} for i,(label,href) in enumerate([('Главная',site+'design/'),('Услуги',site+'design/uslugi/'),(name,URL)],1)]}]}
    version=hashlib.sha256((ROOT/'services.css').read_bytes()).hexdigest()[:10]
    metadata=f'<link rel="canonical" href="{URL}"><meta property="og:title" content="{TITLE}"><meta property="og:description" content="{DESCRIPTION}"><meta property="og:type" content="website"><meta property="og:url" content="{URL}"><meta property="og:locale" content="ru_BY"><meta property="og:image" content="{site}{ASSET}hero-large.webp"><meta property="og:image:alt" content="Архитектурная AI-иллюстрация строительства промышленного комплекса"><link rel="stylesheet" href="design/services.css?v={version}"><script type="application/ld+json">'+json.dumps(graph,ensure_ascii=False)+'</script>'
    if name!='Генеральный подряд':metadata=metadata.replace('Архитектурная AI-иллюстрация строительства промышленного комплекса',escape('AI-иллюстрация: '+name))
    js_version=hashlib.sha256((ROOT/'services.js').read_bytes()).hexdigest()[:10]
    page=page.replace('</head>',metadata+'</head>').replace('</body>',f'<script src="design/services.js?v={js_version}" defer></script></body>')
    # Extend the existing demo form only on this service page.
    page=page.replace('Телефон или email<input name="contact" required maxlength="150" placeholder="Удобный способ связи">','Телефон<input name="contact" type="tel" autocomplete="tel" required maxlength="25" pattern="(?=(?:[^0-9]*[0-9]){7,15}[^0-9]*$)[+]?[0-9\\(\\) .\\-]{7,24}" title="Введите номер телефона: от 7 до 15 цифр" placeholder="+375 (__) ___-__-__">')
    page=page.replace('<label>Направление<select','<label>Email — при необходимости<input name="email" type="email" autocomplete="email" maxlength="150" placeholder="Для ответа на запрос"></label><label>Направление<select')
    consent='<label class="sv-consent"><input type="checkbox" name="consent" required><span>Согласен с <button type="button" data-legal="privacy">политикой обработки персональных данных</button>.</span></label>'
    page=page.replace('<button class="btn primary" type="submit">Проверить заявку</button>',consent+'<button class="btn primary" type="submit">Запросить коммерческое предложение</button>')
    home=(ROOT.parent/'docs/design/index.html').read_text(encoding='utf-8')
    legal=re.search(r'<dialog id="legal-privacy".*?</dialog>',home,re.S)[0]
    page=page.replace('</body>',legal+'</body>')
    page=page.replace('Фотографии: neva.by · Независимый прототип','Фото объектов: neva.by · Иллюстрации услуги: AI')
    return page

"""Compose specialist landing pages from their own briefs and shared service components."""
from html import escape
from pathlib import Path
import json
import re

from service_content import SERVICES, DESCRIPTIONS
from service_page import section, heading, photo, inquiry, cta, finish_service_page

ROOT = Path(__file__).parent
BASE = {item['url'].strip('/').split('/')[-1]:item for item in json.loads((ROOT.parent/'docs/assets/services.json').read_text(encoding='utf-8'))}
PROJECTS = {
 'warehouse':dict(title='Административно-складской комплекс с ПТО',place='Бобруйск · 2016',text='Строительство комплекса. В официальном портфолио указан генеральный подряд.',image='design/assets/services/generalny-podryad/case-warehouse.webp',href='design/obekty/index.html#archive-period'),
 'ratomka-electric':dict(title='Жилой комплекс в Ратомке',place='Минский район · 2019–2020',text='Наружное электроснабжение в составе работ на объекте.',image='assets/source/9b3acfc3c350b5.jpg',href='design/obekty/ratomka/index.html'),
 'ratomka-heat':dict(title='Жилой комплекс в Ратомке',place='Минский район · 2019–2020',text='Теплотрасса в составе инженерной инфраструктуры комплекса.',image='assets/source/9b3acfc3c350b5.jpg',href='design/obekty/ratomka/index.html'),
 'ratomka-nvk':dict(title='Жилой комплекс в Ратомке',place='Минский район · 2019–2020',text='Наружные сети водопровода и канализации в составе инфраструктуры.',image='assets/source/9b3acfc3c350b5.jpg',href='design/obekty/ratomka/index.html'),
 'ratomka-landscape':dict(title='Жилой комплекс в Ратомке',place='Минский район · 2019–2020',text='Благоустройство, озеленение и малые архитектурные формы.',image='assets/source/9b3acfc3c350b5.jpg',href='design/obekty/ratomka/index.html'),
 'belexpo-light':dict(title='Минский международный выставочный центр BELEXPO',place='Минск · 2024–2025',text='Освещение территории в составе опубликованного перечня работ.',image='assets/source/9b271265860099.jpg',href='design/obekty/belexpo/index.html'),
 'belexpo-landscape':dict(title='Минский международный выставочный центр BELEXPO',place='Минск · 2024–2025',text='Благоустройство, озеленение, подъездные пути и оснащение территории.',image='assets/source/262fcb8f8cc290.jpg',href='design/obekty/belexpo/index.html'),
 'belexpo-asphalt':dict(title='Минский международный выставочный центр BELEXPO',place='Минск · 2024–2025',text='Асфальтобетонные покрытия, парковки и подъездные пути.',image='assets/source/b8fa04810a8457.jpg',href='design/obekty/belexpo/index.html'),
 'belexpo-storm':dict(title='Минский международный выставочный центр BELEXPO',place='Минск · 2024–2025',text='Ливневая канализация в составе работ по территории объекта.',image='assets/source/088afbc1b27e06.jpg',href='design/obekty/belexpo/index.html'),
}


def portfolio(config):
    from PIL import Image
    cases=[]
    for key in config['cases']:
        case=PROJECTS[key]
        file=ROOT.parent/'docs'/case['image']
        if not file.exists():file=ROOT.parent/case['image']
        width,height=Image.open(file).size
        cases.append(f'<a class="sv-evidence" href="{case["href"]}"><img src="{case["image"]}" width="{width}" height="{height}" alt="{escape(case["title"])} — реальное фото из портфолио НЕВАСТРОЙ" loading="lazy" decoding="async"><div><h3>{case["title"]}</h3><p class="sv-case-place">{case["place"]}</p><p>{case["text"]}</p><span class="sv-text-link">Подробнее об объекте<span aria-hidden="true">↗</span></span></div></a>')
    title=config.get('case_heading','Работы в опубликованном портфолио')
    return section('portfolio',heading('portfolio',title,split=False)+'<div class="sv-evidence-list">'+''.join(cases)+'</div><p class="sv-evidence-source">Сведения о роли и составе работ — по <a href="https://www.neva.by/index-3.html" target="_blank" rel="noopener noreferrer">портфолио компании</a>.</p>') if cases else ''


def render_specialist(page, slug):
    config,base=SERVICES[slug],BASE[slug]
    name=base['name']
    contacts=re.search(r'<section class="location-section".*?</section>',page,re.S)[0]
    crumbs=f'<div class="breadcrumbs"><a href="design/index.html">Главная</a><span>/</span><a href="design/uslugi/index.html">Услуги</a><span>/</span><span aria-current="page">{name}</span></div>'
    hero='<section class="sv-hero" aria-labelledby="service-title"><div class="wrap">'+crumbs+'<div class="sv-hero-copy"><h1 id="service-title">'+base['h1']+'<span class="orange">.</span></h1><div><p>'+base['intro']+'</p><div class="sv-actions">'+inquiry(config['cta'],name)+'<a class="sv-text-link" href="design/uslugi/'+slug+'/index.html#scope">Состав работ<span aria-hidden="true">↓</span></a></div></div></div>'+photo('hero','AI-иллюстрация: '+name.lower(),'(max-width:639px) calc(100vw - 32px), (max-width:850px) calc(100vw - 48px), (max-width:1440px) calc(100vw - 112px), 1328px',hero=True,folder=slug)+'</div></section>'
    benefits='<section class="sv-benefits" aria-label="Особенности услуги"><div class="wrap"><dl class="sv-benefit-grid">'+''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t,d in config['benefits'])+'</dl></div></section>'
    overview=section('overview','<div class="sv-overview-grid">'+photo('detail','AI-иллюстрация технической детали: '+name.lower(),folder=slug)+'<div>'+heading('overview',config['overview'],split=False)+f'<div class="sv-prose"><p>{base["details"]}</p><p>{config["focus"]}</p><p>Работаем с задачами строительства и реконструкции в Минске и Беларуси. Технический состав услуги и границы ответственности фиксируются в предложении и договоре.</p></div></div></div>')
    scope_groups=''
    for title,items in config['scope']:
        lines=[]
        for item in items:
            lines.append('<li>'+(f'<a href="design/uslugi/{item[1]}/index.html">{item[0]}<span aria-hidden="true">↗</span></a>' if isinstance(item,tuple) else item)+'</li>')
        scope_groups+=f'<div class="sv-work-group"><h3>{title}</h3><ul>'+''.join(lines)+'</ul></div>'
    scope=section('scope',heading('scope','Состав выполняемых работ','Перечень уточняется по проекту и условиям объекта. В предложение включаются согласованные операции и материалы.')+'<div class="sv-works">'+scope_groups+'</div>','sv-scope')
    technology=section('technology',heading('technology',config['technology'],split=False)+'<ol class="sv-process-list">'+''.join(f'<li><h3>{title}</h3><p>{text}</p></li>' for title,text in config['process'])+'</ol>','sv-technology')
    applications=section('applications',heading('applications','Где применяется услуга',split=False)+'<div class="sv-application-list">'+''.join(f'<div><h3>{title}</h3><p>{text}</p></div>' for title,text in config['applications'])+'</div>')
    request=cta('proposal','Подготовим предложение<br>по вашей задаче.','Пришлите проект, ведомость объёмов или исходные сведения об объекте. Уточним состав работ и данные, необходимые для расчёта.',service=name)
    price_intro=config.get('price_note',base['price'])
    price=section('price','<div class="sv-price-grid"><div>'+heading('price','От чего зависит стоимость',split=False)+f'<p>{price_intro}</p></div><ul class="sv-factor-list">'+''.join(f'<li>{factor}</li>' for factor in config['factors'])+'</ul></div><div class="sv-price-bottom"><p>Окончательный состав и стоимость определяются после изучения документации и условий объекта. Фиксированная цена без исходных данных не назначается.</p>'+inquiry(config['cta'],name)+'</div>','sv-price')
    inputs=section('initial-data',heading('initial-data','Что нужно для расчёта','Если часть документов ещё не готова, опишите задачу и приложите имеющиеся материалы. Перечень недостающих данных уточним при обсуждении.')+'<ul class="sv-input-list">'+''.join(f'<li>{item}</li>' for item in config['inputs'])+'</ul>')
    faq=section('faq',heading('faq','Вопросы об услуге',split=False)+'<div class="sv-faq">'+''.join(f'<details><summary>{q}<span aria-hidden="true">+</span></summary><div class="sv-answer"><p>{a}</p></div></details>' for q,a in [*base['faq'],*config['extra_faq']])+'</div>')
    related=section('related',heading('related','Смежные строительные работы',split=False)+'<div class="sv-related-links">'+''.join(f'<a href="design/uslugi/{target}/index.html">{BASE[target]["name"]}<span aria-hidden="true">↗</span></a>' for target in config['related'])+'</div><div class="sv-resource-tail"><a class="sv-text-link" href="design/nasha-tekhnika/index.html">Техника компании<span aria-hidden="true">↗</span></a><a class="sv-text-link" href="design/sertifikaty/index.html">Сертификаты и аттестаты<span aria-hidden="true">↗</span></a></div>')
    final=cta('contact-project','Обсудим состав<br>и условия работ.','Расскажите об объекте и планируемом объёме. В форме можно указать детали и прикрепить техническое задание.',label=config['cta'],final=True,service=name)
    evidence=portfolio(config)
    # The sequence follows the work: linear services explain the method first,
    # finishing services show applications first, complex sites lead with scope.
    middle={'linear':technology+applications+scope,'networks':technology+scope+applications,'finish':applications+scope+technology,'frame':scope+applications+technology,'systems':scope+technology+applications,'ground':scope+technology+applications}[config['group']]
    lower=evidence+inputs+price if config['group'] in ('finish','frame') else inputs+price+evidence
    main='<main id="main">'+hero+benefits+overview+middle+request+lower+faq+related+final+contacts+'</main>'
    url='https://batbatbataman79-cmd.github.io/Nevaby/design/uslugi/'+slug+'/index.html'
    title=name+' в Минске и Беларуси — НЕВАСТРОЙ'
    description=DESCRIPTIONS[slug]
    page=finish_service_page(page,main,name=name,h1=base['h1'],url=url,title=title,description=description,asset='design/assets/services/'+slug+'/')
    page=page.replace('<body class="service-page">',f'<body class="service-page sv-page-{config["group"]}" data-service-name="{escape(name)}">')
    return page

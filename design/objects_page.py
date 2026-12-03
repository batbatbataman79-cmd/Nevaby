"""Server-rendered catalogue; JavaScript only enhances filtering and detail views."""
from pathlib import Path
from html import escape as E
import json,re,hashlib
from PIL import Image

ROOT=Path(__file__).parent
DATA=json.loads((ROOT/'projects.json').read_text(encoding='utf-8'))
URL='https://batbatbataman79-cmd.github.io/Nevaby/design/obekty/index.html'
TITLE='Реализованные строительные объекты — НЕВАСТРОЙ'
DESCRIPTION='Портфолио строительной компании НЕВАСТРОЙ. Проекты строительства и реконструкции промышленных, коммерческих и гражданских объектов в Минске и регионах Беларуси.'
SERVICES=json.loads((ROOT.parent/'docs/assets/services.json').read_text(encoding='utf-8'))

def placeholder(hidden=False):
    return '<div class="oc-placeholder"'+(' aria-hidden="true"' if hidden else '')+'><svg width="44" height="38" viewBox="0 0 44 38" fill="none" aria-hidden="true"><path d="M5 10h8l3-5h12l3 5h8v23H5z" stroke="currentColor" stroke-width="1.5"/><circle cx="22" cy="21" r="7" stroke="currentColor" stroke-width="1.5"/></svg><span>Фото скоро будут</span></div>'

def photo(src,alt):
    w,h=Image.open(ROOT.parent/'docs'/src).size
    return f'<div class="oc-image">{placeholder(hidden=True)}<img src="{E(src)}" alt="{E(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></div>'

def details(p):
    facts=[('Период работ',p['period']),('Местоположение',p['location']),('Заказчик',p['customer']),('Роль НЕВАСТРОЙ',p['role']),('Категория',p['category'])]
    html='<dl class="oc-facts">'+''.join(f'<div><dt>{k}</dt><dd>{E(v)}</dd></div>' for k,v in facts if v)+'</dl>'
    if p['gallery']:html+='<div class="oc-detail-gallery">'+''.join(photo(s,p['title']+f' — фотография {i+1}') for i,s in enumerate(p['gallery']))+'</div>'
    else:html+='<div class="oc-image">'+placeholder()+'</div>'
    if p['works']:html+='<h3>Выполненные работы</h3><ul>'+''.join(f'<li>{E(w)}</li>' for w in p['works'])+'</ul>'
    if p['characteristics']:html+='<h3>Характеристики</h3><ul>'+''.join(f'<li>{E(w)}</li>' for w in p['characteristics'])+'</ul>'
    html+='<h3>Описание объекта</h3>'+''.join(f'<p class="oc-stage-period">{E(s["period"])}</p><p>{E(s["description"])}</p>' for s in p['stages'])
    related=[]
    for slug in p['relatedServices']:
        service=next(s for s in SERVICES if s['url']==f'/uslugi/{slug}/')
        related.append(f'<a href="design/uslugi/{slug}/index.html">{E(service["name"])}<span aria-hidden="true">↗</span></a>')
    if related:html+='<h3>Связанные услуги</h3><div class="oc-related">'+''.join(related)+'</div>'
    return html

def card(p):
    visual=photo(p['photo'],p['title']+' — выполненные работы') if p['photo'] else '<div class="oc-image">'+placeholder()+'</div>'
    content=f'<p class="oc-period">{E(p["period"])}</p><h3 id="oc-title-{p["id"]}">{E(p["title"])}</h3>'
    if p['location']:content+=f'<p class="oc-location">{E(p["location"])}</p>'
    content+=f'<p class="oc-summary">{E(p["summary"])}</p>'
    if p['url']:
        action=f'<a class="oc-more" href="{E(p["url"])}" aria-label="Подробнее: {E(p["title"])}">Подробнее<span aria-hidden="true">↗</span></a>'
    else:
        action=f'<details class="oc-details"><summary class="oc-more" aria-label="Подробнее: {E(p["title"])}">Подробнее<span aria-hidden="true">↗</span></summary><div class="oc-detail-body"><h2>{E(p["officialName"])}</h2>{details(p)}</div></details>'
    return f'<article class="oc-card" id="project-{p["id"]}" data-years="{",".join(map(str,p["years"]))}" aria-labelledby="oc-title-{p["id"]}">{visual}<div class="oc-card-copy">{content}{action}</div></article>'

def render_objects(page):
    projects=DATA['projects'];years=sorted({y for p in projects for y in p['years']},reverse=True)
    # Keep the legacy anchor for incoming links from the service portfolio.
    filters='<div class="oc-controls" hidden><div class="oc-years" id="archive-period" role="group" aria-label="Год выполнения работ"><button type="button" data-oc-year="all" aria-pressed="true">Все годы</button>'+''.join(f'<button type="button" data-oc-year="{y}" aria-pressed="false">{y}</button>' for y in years)
    if any(not p['years'] for p in projects):filters+='<button type="button" data-oc-year="unknown" aria-pressed="false">Год не указан</button>'
    filters+='</div><div class="oc-status-row"><p id="oc-status" role="status" aria-live="polite" aria-atomic="true"></p><button class="oc-reset" type="button" hidden>Сбросить фильтр<span aria-hidden="true">↗</span></button></div></div>'
    grid='<div class="oc-grid">'+''.join(card(p) for p in projects)+'</div><div class="oc-load-row"><button type="button" class="btn outline oc-load" hidden>Показать ещё<span aria-hidden="true">↓</span></button></div>'
    archive='<details class="oc-source-photos"><summary>Архивные фотографии из портфолио<span aria-hidden="true">+</span></summary><p>Фотографии опубликованы в общих годовых блоках. Их принадлежность отдельным объектам не подтверждена, поэтому они сохранены отдельно от карточек.</p>'
    for group in DATA['unassignedGalleries']:
        archive+=f'<h3>{E(group["period"])}</h3><div class="oc-source-grid">'+''.join(f'<button class="source-photo" data-image="{E(src)}" aria-label="Увеличить фотографию архива за {E(group["period"])} — {i+1}"><img src="{E(src)}" width="370" height="240" loading="lazy" decoding="async" alt="Архив портфолио за {E(group["period"])} — фотография {i+1}"></button>' for i,src in enumerate(group['images']))+'</div>'
    archive+='</details>'
    hero=re.search(r'<section class="section catalog">.*?<div class="project-grid',page,re.S)[0].rsplit('<div class="project-grid',1)[0]
    hero=re.sub(r'<h1>.*?</h1>','<h1>Реализованные<br>объекты<span class="orange">.</span></h1>',hero,flags=re.S)
    hero=re.sub(r'<p class="intro">.*?</p>','<p class="intro">Промышленные, коммерческие и гражданские объекты. <br>Строительство, реконструкция, инженерные сети и благоустройство.</p>',hero,flags=re.S)
    html=hero+'<div class="oc-catalog" aria-labelledby="oc-catalog-title"><h2 class="sr-only" id="oc-catalog-title">Каталог строительных объектов</h2>'+filters+grid+archive+'</div></div></section>'
    page=re.sub(r'<section class="section catalog">.*?(?=<section class="contact-band")',lambda _:html,page,count=1,flags=re.S)
    page=page.replace('<body>','<body class="objects-page">')
    page=re.sub(r'<title>.*?</title>',f'<title>{TITLE}</title>',page,count=1)
    page=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{DESCRIPTION}">',page,count=1)
    page=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{TITLE}">',page,count=1)
    page=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{DESCRIPTION}">',page,count=1)
    schema={'@context':'https://schema.org','@type':'CollectionPage','name':TITLE,'url':URL,'description':DESCRIPTION,'mainEntity':{'@type':'ItemList','numberOfItems':len(projects),'itemListElement':[{'@type':'ListItem','position':i+1,'name':p['title'],'url':'https://batbatbataman79-cmd.github.io/Nevaby/'+p['url'] if p['url'] else URL+'#project-'+p['id']} for i,p in enumerate(projects)]}}
    breadcrumb={'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Главная','item':'https://batbatbataman79-cmd.github.io/Nevaby/design/'},{'@type':'ListItem','position':2,'name':'Объекты','item':URL}]}
    extra=f'<link rel="canonical" href="{URL}"><meta property="og:url" content="{URL}"><script type="application/ld+json">{json.dumps([schema,breadcrumb],ensure_ascii=False)}</script>'
    for name in ['objects.css','objects.js']:
        version=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()[:10]
        extra+=f'<link rel="stylesheet" href="design/{name}?v={version}">' if name.endswith('.css') else ''
        if name.endswith('.js'):page=page.replace('</body>',f'<script src="design/{name}?v={version}" defer></script></body>')
    page=page.replace('</head>',extra+'</head>')
    dialog='<dialog id="object-detail" class="oc-dialog" aria-labelledby="oc-dialog-title"><button class="dialog-close" aria-label="Закрыть описание объекта">×</button><div class="oc-dialog-content"></div></dialog>'
    page=page.replace('<dialog id="image-viewer"',dialog+'<dialog id="image-viewer"')
    return page

"""Present the existing equipment inventory without changing filters or enquiry wiring."""
from pathlib import Path
from html import escape
import json,re,hashlib
from PIL import Image

ROOT=Path(__file__).parent

def render_equipment(page):
    assets=json.loads((ROOT/'equipment-assets.json').read_text(encoding='utf-8'))
    page=page.replace('бульдозеры.<br>','бульдозеры. <br>',1)
    def update_grid(match):
        grid=match[0]
        for asset in assets:
            width,height=Image.open(ROOT/'assets/equipment'/asset['file']).size
            old=f'src="{asset["original"]}"'
            src='design/assets/equipment/'+asset['file']
            alt=('Изображение, подготовленное по фотографии: ' if asset['method']=='reference-edit' else 'Техника с фотографии компании: ')+asset['name']
            replacement=f'<img src="{src}" width="{width}" height="{height}" alt="{escape(alt)}" loading="lazy" decoding="async" data-preparation="{asset["method"]}">'
            grid=re.sub(r'<img\b[^>]*'+re.escape(old)+r'[^>]*>',lambda _:replacement,grid,count=1)
        return grid.replace('aria-label="Увеличить:','aria-label="Открыть исходное фото:').replace('<span>Увеличить</span>','<span>Исходное фото</span>')
    page=re.sub(r'<div class="equipment-grid filter-grid">.*?(?=<p class="source-note">)',update_grid,page,count=1,flags=re.S)
    page=page.replace('<body>','<body class="equipment-page">')
    note='<p class="source-note equipment-image-note">Для карточек удалён фон с фотографий; часть изображений подготовлена с AI по исходным снимкам. По нажатию на изображение открывается оригинальная фотография компании.</p>'
    page=page.replace('</div></section><section class="contact-band">',note+'</div></section><section class="contact-band">',1)
    version=hashlib.sha256((ROOT/'equipment.css').read_bytes()).hexdigest()[:10]
    return page.replace('</head>',f'<link rel="stylesheet" href="design/equipment.css?v={version}"></head>')

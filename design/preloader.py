"""Helmet reveal with the supplied company symbol."""
from pathlib import Path
import hashlib,re
import xml.etree.ElementTree as ET

ROOT=Path(__file__).parent

def preloader(page):
    image_version=hashlib.sha256((ROOT/'assets/preloader-helmet.webp').read_bytes()).hexdigest()[:10]
    image_url=f'design/assets/preloader-helmet.webp?v={image_version}'
    original=ET.fromstring((ROOT.parent/'docs/assets/compact_color.svg').read_text(encoding='utf-8'))
    ns={'s':'http://www.w3.org/2000/svg'}
    wordmark=list(original.find('s:g',ns))[1]
    contours=''.join('<path '+' '.join(f'{key}="{value}"' for key,value in node.attrib.items() if key!='fill')+' fill="#1F1F1F"/>' for node in wordmark)
    watermark=f'<svg class="pl-watermark" xmlns="http://www.w3.org/2000/svg" viewBox="0 -40 1051 168" width="1051" height="168" focusable="false">{contours}</svg>'
    graphic=f'<img class="pl-helmet" src="{image_url}" width="1274" height="1234" alt="" decoding="sync" fetchpriority="high">'
    overlay='<div id="brand-preloader" aria-hidden="true"><div class="pl-scene">'+watermark+'<div class="pl-line pl-line-top">ЗА КАЖДЫМ ОБЪЕКТОМ</div><div class="pl-line pl-line-bottom">СИСТЕМА РЕШЕНИЙ</div>'+graphic+'</div></div>'
    bootstrap='''<style>#brand-preloader{display:none}html.preloader-active{overflow:hidden;scrollbar-gutter:stable}html.preloader-active #brand-preloader{display:grid;place-items:center;position:fixed;inset:0;z-index:10000;background:#f6f4ef}</style><script>(()=>{try{const preview=new URLSearchParams(location.search).get('preloader')==='preview';if(matchMedia('(prefers-reduced-motion: reduce)').matches||(!preview&&sessionStorage.getItem('nevaby-preloader-v2')))return;}catch{}document.documentElement.classList.add('preloader-active');setTimeout(()=>{document.documentElement.classList.remove('preloader-active');document.getElementById('brand-preloader')?.remove();document.querySelectorAll('[data-preloader-inert]').forEach(node=>{node.inert=false;node.removeAttribute('data-preloader-inert');});dispatchEvent(new Event('nevaby-preloader-timeout'));},3800);})();</script>'''
    css_version=hashlib.sha256((ROOT/'preloader.css').read_bytes()).hexdigest()[:10]
    js_version=hashlib.sha256((ROOT/'preloader.js').read_bytes()).hexdigest()[:10]
    page=page.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1">'+bootstrap,1)
    page=page.replace('</head>',f'<link rel="preload" as="image" href="{image_url}"><link rel="stylesheet" href="design/preloader.css?v={css_version}"><script src="design/preloader.js?v={js_version}" defer></script></head>',1)
    return re.sub(r'(<body\b[^>]*>)',lambda m:m[1]+overlay,page,count=1)

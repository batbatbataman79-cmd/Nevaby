"""Animate the original SVG contours without redrawing the company identity."""
from pathlib import Path
import hashlib,re
import xml.etree.ElementTree as ET

ROOT=Path(__file__).parent

def preloader(page):
    svg=ET.fromstring((ROOT.parent/'docs/assets/compact_color.svg').read_text(encoding='utf-8'))
    namespace={'s':'http://www.w3.org/2000/svg'}
    groups=svg.find('s:g',namespace)
    emblem,wordmark=list(groups)
    black,orange=list(emblem)
    frame,column=black.attrib['d'].split(' Z M',1)
    paths=f'<path class="pl-part pl-frame" fill="#1F1F1F" d="{frame} Z"/><path class="pl-part pl-column" fill="#1F1F1F" d="M{column}"/><path class="pl-part pl-beam" fill="#FF6A00" d="{orange.attrib["d"]}"/>'
    def path(node):
        return '<path '+' '.join(f'{key}="{value}"' for key,value in node.attrib.items())+'/>'
    letters=''.join(path(node) for node in list(wordmark)[:-1])
    accent=path(list(wordmark)[-1])
    graphic=f'<svg class="pl-logo" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1313 230" width="1313" height="230" focusable="false"><g class="pl-emblem"><g transform="translate(24 24) scale(.48)">{paths}</g></g><g transform="translate(238 73)"><g class="pl-wordmark">{letters}</g><g class="pl-accent">{accent}</g></g></svg>'
    overlay='<div id="brand-preloader" aria-hidden="true">'+graphic+'</div>'
    bootstrap='''<style>#brand-preloader{display:none}html.preloader-active{overflow:hidden;scrollbar-gutter:stable}html.preloader-active #brand-preloader{display:grid;place-items:center;position:fixed;inset:0;z-index:10000;background:#f6f4ef}.pl-logo{width:min(680px,86vw);height:auto;overflow:visible}</style><script>(()=>{try{const preview=new URLSearchParams(location.search).get('preloader')==='preview';if(matchMedia('(prefers-reduced-motion: reduce)').matches||(!preview&&sessionStorage.getItem('nevaby-preloader-v1')))return;}catch{}document.documentElement.classList.add('preloader-active');setTimeout(()=>{document.documentElement.classList.remove('preloader-active');document.getElementById('brand-preloader')?.remove();document.querySelectorAll('[data-preloader-inert]').forEach(node=>{node.inert=false;node.removeAttribute('data-preloader-inert');});dispatchEvent(new Event('nevaby-preloader-timeout'));},3800);})();</script>'''
    css_version=hashlib.sha256((ROOT/'preloader.css').read_bytes()).hexdigest()[:10]
    js_version=hashlib.sha256((ROOT/'preloader.js').read_bytes()).hexdigest()[:10]
    page=page.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1">'+bootstrap,1)
    page=page.replace('</head>',f'<link rel="stylesheet" href="design/preloader.css?v={css_version}"><script src="design/preloader.js?v={js_version}" defer></script></head>',1)
    return re.sub(r'(<body\b[^>]*>)',lambda m:m[1]+overlay,page,count=1)

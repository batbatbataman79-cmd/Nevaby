"""Helmet reveal with the supplied company symbol."""
from pathlib import Path
import hashlib,re
import xml.etree.ElementTree as ET

ROOT=Path(__file__).parent

def preloader(page):
    svg=ET.fromstring((ROOT/'assets/preloader-symbol.svg').read_text(encoding='utf-8'))
    namespace={'s':'http://www.w3.org/2000/svg'}
    def path(node):
        return '<path '+' '.join(f'{key}="{value}"' for key,value in node.attrib.items())+'/>'
    symbol=''.join(path(node) for node in svg.findall('.//s:path',namespace))
    graphic=f'''<svg class="pl-helmet" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 390" width="520" height="390" focusable="false">
<defs>
 <linearGradient id="pl-shell" x1=".1" y1=".1" x2=".9" y2=".85" gradientUnits="objectBoundingBox"><stop stop-color="#ffb34e"/><stop offset=".42" stop-color="#ff790b"/><stop offset=".78" stop-color="#f56400"/><stop offset="1" stop-color="#c94800"/></linearGradient>
 <linearGradient id="pl-rib" x2="1" y2=".1"><stop stop-color="#f06a00"/><stop offset=".45" stop-color="#ffb34c"/><stop offset=".7" stop-color="#ff8e1c"/><stop offset="1" stop-color="#e65a00"/></linearGradient>
 <linearGradient id="pl-brim" x2="0" y2="1"><stop stop-color="#ff9a2c"/><stop offset=".5" stop-color="#ff7800"/><stop offset="1" stop-color="#d55100"/></linearGradient>
 <radialGradient id="pl-shadow"><stop stop-color="#332216" stop-opacity=".2"/><stop offset="1" stop-color="#332216" stop-opacity="0"/></radialGradient>
</defs>
<ellipse cx="260" cy="346" rx="214" ry="25" fill="url(#pl-shadow)"/>
<path d="M83 281C82 170 130 77 218 63L302 63C390 77 438 170 437 281Z" fill="url(#pl-shell)"/>
<path d="M110 254C111 168 144 106 199 86" fill="none" stroke="#ffd08a" stroke-opacity=".48" stroke-width="5" stroke-linecap="round"/>
<path d="M320 84C378 115 405 177 408 253" fill="none" stroke="#bf4600" stroke-opacity=".22" stroke-width="7" stroke-linecap="round"/>
<path d="M227 67Q227 49 243 48H277Q293 49 293 67L310 263H210Z" fill="url(#pl-rib)"/>
<path d="M242 67L235 186" fill="none" stroke="#ffd08a" stroke-opacity=".65" stroke-width="3" stroke-linecap="round"/>
<path d="M84 268Q260 244 436 268L448 294Q260 321 72 294Z" fill="#e45a00"/>
<path d="M82 279Q260 255 438 279L487 307Q496 318 474 323Q260 353 46 323Q24 318 33 307Z" fill="url(#pl-brim)"/>
<path d="M46 323Q260 353 474 323" fill="none" stroke="#ac3e00" stroke-width="4" stroke-linecap="round"/>
<path d="M72 294Q260 270 448 294" fill="none" stroke="#ffc070" stroke-opacity=".7" stroke-width="3"/>
<g class="pl-helmet-symbol" transform="translate(229 185) scale(.16)">{symbol}</g>
</svg>'''
    overlay='<div id="brand-preloader" aria-hidden="true"><div class="pl-scene"><div class="pl-line pl-line-top">За каждым объектом</div><div class="pl-line pl-line-bottom">система решений</div>'+graphic+'</div></div>'
    bootstrap='''<style>#brand-preloader{display:none}html.preloader-active{overflow:hidden;scrollbar-gutter:stable}html.preloader-active #brand-preloader{display:grid;place-items:center;position:fixed;inset:0;z-index:10000;background:#f6f4ef}</style><script>(()=>{try{const preview=new URLSearchParams(location.search).get('preloader')==='preview';if(matchMedia('(prefers-reduced-motion: reduce)').matches||(!preview&&sessionStorage.getItem('nevaby-preloader-v2')))return;}catch{}document.documentElement.classList.add('preloader-active');setTimeout(()=>{document.documentElement.classList.remove('preloader-active');document.getElementById('brand-preloader')?.remove();document.querySelectorAll('[data-preloader-inert]').forEach(node=>{node.inert=false;node.removeAttribute('data-preloader-inert');});dispatchEvent(new Event('nevaby-preloader-timeout'));},3800);})();</script>'''
    css_version=hashlib.sha256((ROOT/'preloader.css').read_bytes()).hexdigest()[:10]
    js_version=hashlib.sha256((ROOT/'preloader.js').read_bytes()).hexdigest()[:10]
    page=page.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1">'+bootstrap,1)
    page=page.replace('</head>',f'<link rel="stylesheet" href="design/preloader.css?v={css_version}"><script src="design/preloader.js?v={js_version}" defer></script></head>',1)
    return re.sub(r'(<body\b[^>]*>)',lambda m:m[1]+overlay,page,count=1)

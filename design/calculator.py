"""Shared, client-side work estimate on every design route."""
from pathlib import Path
import hashlib

ROOT=Path(__file__).parent

def calculator(page):
    icon='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="5" y="2.5" width="14" height="19" rx="3"/><path d="M8 6.5h8M8 11h2m4 0h2m-8 4h2m4 0h2m-8 4h2m4 0h2"/></svg>'
    widget='''<button type="button" class="cost-trigger" aria-label="Рассчитать стоимость работ" aria-haspopup="dialog" aria-controls="work-calculator" hidden>ICON<span>Рассчитать стоимость</span></button>
<dialog id="work-calculator" class="cost-dialog" aria-labelledby="cost-title">
<button type="button" class="cost-close" aria-label="Закрыть калькулятор">×</button>
<div class="cost-layout"><aside class="cost-aside"><span class="cost-kicker">НЕВАСТРОЙ / РАСЧЁТ</span><div class="cost-aside-copy"><p>Сначала цифры<br>Потом решения</p><span>Три шага, чтобы наметить бюджет работ для вашего объекта</span></div><span class="cost-aside-note">Предварительный ориентир<br>в белорусских рублях</span></aside>
<div class="cost-content"><div class="cost-progress" aria-hidden="true"><i></i><i></i><i></i></div><p class="cost-step-count">Шаг 1 из 3</p><h2 id="cost-title" tabindex="-1">Какие работы нужны</h2>
<form class="cost-form" novalidate>
<section data-cost-step="0"><fieldset><legend class="sr-only">Вид работ</legend><div class="cost-choices">
<label><input type="radio" name="work" value="concrete" required><span><b>Монолитные работы</b><small>Ленты и перекрытия · м³</small></span></label>
<label><input type="radio" name="work" value="masonry" required><span><b>Кладка блоков</b><small>Наружные и несущие стены · м³</small></span></label>
<label><input type="radio" name="work" value="paving" required><span><b>Тротуарная плитка</b><small>На готовое основание · м²</small></span></label>
<label><input type="radio" name="work" value="pipes" required><span><b>Наружные трубы</b><small>В готовой траншее · пог. м</small></span></label>
</div></fieldset><p class="cost-help">Для комплексного строительства и нестандартных задач составим индивидуальную смету</p></section>
<section data-cost-step="1" hidden><label class="cost-volume-label" for="cost-volume">Объём работ, м³</label><div class="cost-volume-wrap"><input id="cost-volume" name="volume" type="text" inputmode="decimal" autocomplete="off" required aria-describedby="cost-volume-hint"><span class="cost-unit">м³</span></div><p id="cost-volume-hint" class="cost-help"></p><p class="cost-scope"></p></section>
<section data-cost-step="2" hidden><label class="cost-field">Где находится объект<select name="location"><option value="minsk">Минск и до 30 км от города</option><option value="region">Минская область, дальше 30 км</option><option value="belarus">Другой регион Беларуси</option></select></label><label class="cost-field">Доступ техники и условия работы<select name="access"><option value="normal">Свободный доступ, обычные условия</option><option value="limited">Ограниченный подъезд или доступ</option><option value="tight">Стеснённый участок, много ручного труда</option></select></label><label class="cost-field">Когда планируете начать<select name="timing"><option value="planned">Сроки можно согласовать</option><option value="urgent">В ближайшие две недели</option></select></label><p class="cost-help">Эти условия корректируют ориентир. Точную стоимость определим по проекту и осмотру объекта</p></section>
<section class="cost-result" hidden aria-label="Результат расчёта"><p class="cost-result-label">Ориентировочная стоимость работ</p><p class="cost-total"></p><p class="cost-result-scope">Только работы · без материалов и НДС</p><dl class="cost-breakdown"></dl><p class="cost-exclusions"></p><details class="cost-method"><summary>Как получилась эта сумма</summary><p class="cost-formula"></p><p>Демонстрационная модель на основе открытых рыночных ориентиров. Это не прайс НЕВАСТРОЙ и не коммерческое предложение</p></details><button type="button" class="btn primary cost-discuss">Обсудить расчёт <span aria-hidden="true">↗</span></button><button type="button" class="cost-restart">Новый расчёт</button></section>
<div class="cost-actions"><button type="button" class="cost-back" hidden>← Назад</button><button type="submit" class="btn primary cost-next">Далее <span aria-hidden="true">→</span></button></div>
</form><p class="cost-footnote">Предварительная оценка без материалов и НДС. Не является сметой</p></div></div></dialog>'''.replace('ICON',icon)
    for name in ['calculator.css','calculator.js']:
        version=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()[:10]
        tag=f'<link rel="stylesheet" href="design/{name}?v={version}">' if name.endswith('.css') else f'<script src="design/{name}?v={version}" defer></script>'
        page=page.replace('</head>',tag+'</head>',1)
    return page.replace('</body>',widget+'</body>',1)

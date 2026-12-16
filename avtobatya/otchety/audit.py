# -*- coding: utf-8 -*-
import io
CSS = """
:root{
  --paper:#E8EAED;--card:#F7F8F9;--ink:#0D1014;--muted:#59606A;--line:#CDD2D8;
  --accent:#5BC46A;--accent-deep:#2F9A48;--accent-soft:#E1F4DF;--on-acc:#0D1014;--on-acc-m:rgba(13,16,20,.68);
  --dark:#0D1014;--dark2:#171B21;--dark-line:#262B33;--dark-muted:#98A0AA;
  --bad:#D8442F;--bad-soft:#FBE4E0;--warn:#C97A16;--warn-soft:#FBF0DC;
  --f-display:"Unbounded","Arial Black",system-ui,sans-serif;
  --f-body:"Onest",system-ui,-apple-system,sans-serif;
  --f-mono:"JetBrains Mono",ui-monospace,Menlo,monospace;
  --r:22px;color-scheme:light;
}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--f-body);font-size:17px;line-height:1.55;-webkit-font-smoothing:antialiased;overflow-x:clip}
.wrap{max-width:1160px;margin:0 auto;padding:0 28px}
@media(max-width:700px){.wrap{padding:0 16px}}
section{padding-block:88px}
@media(max-width:640px){section{padding-block:56px}}
.dark{background:var(--dark);color:#fff}
.white{background:var(--card)}
h1,h2,h3{font-family:var(--f-display);letter-spacing:-.02em;line-height:1.04;margin:0;text-wrap:balance}
h2{font-size:clamp(28px,5vw,54px);font-weight:800}
h3{font-size:clamp(19px,2.1vw,25px);font-weight:700;line-height:1.15}
p{margin:0 0 14px}
.label{font-family:var(--f-mono);font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.dark .label{color:var(--dark-muted)}
.label b{color:var(--accent-deep);font-weight:600}
.dark .label b{color:var(--accent)}
.lead{font-size:clamp(17px,1.6vw,20px);font-weight:300;color:var(--muted);max-width:760px}
.dark .lead{color:var(--dark-muted)}
.acc{color:var(--accent-deep)}
.dark .acc{color:var(--accent)}
.num{font-variant-numeric:tabular-nums}
.head{display:grid;gap:16px;margin-bottom:44px}
/* hero */
.hero{background:var(--dark);color:#fff;padding-block:0}
.hero .wrap{padding-block:30px 60px;display:grid;gap:40px}
.topbar{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center}
.hero h1{font-weight:800;font-size:clamp(30px,5.6vw,68px);line-height:1.08;max-width:940px;margin-top:14px}
.spec{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));border-top:1px solid rgba(255,255,255,.18)}
.spec>div{padding:20px 18px 4px 0;min-width:0}
.spec>div+div{padding-left:18px;border-left:1px solid rgba(255,255,255,.18)}
.spec .v{font-family:var(--f-display);font-weight:800;font-size:clamp(28px,3.8vw,48px);line-height:1;letter-spacing:-.04em;white-space:nowrap}
.spec>div:first-child .v{color:var(--accent)}
.spec .k{font-family:var(--f-mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--dark-muted);margin-top:10px;line-height:1.45}
@media(max-width:760px){.spec{grid-template-columns:1fr 1fr}.spec>div{padding:16px 10px 10px 0}.spec>div:nth-child(3),.spec>div:nth-child(4){border-top:1px solid rgba(255,255,255,.18)}.spec>div:nth-child(3){border-left:0;padding-left:0}}
/* steps */
.steps{display:grid;gap:18px;counter-reset:st}
.step{background:var(--card);border-radius:var(--r);padding:32px;display:grid;gap:14px}
.step.dk{background:var(--dark);color:#fff}
.step.dk .lead{color:var(--dark-muted)}
.st-h{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}
.st-n{font-family:var(--f-mono);font-size:12px;letter-spacing:.14em;color:var(--accent-deep);white-space:nowrap}
.dk .st-n{color:var(--accent)}
.tag{font-family:var(--f-mono);font-size:11px;letter-spacing:.08em;text-transform:uppercase;padding:5px 11px;border-radius:999px;background:var(--paper);color:var(--muted);white-space:nowrap}
.tag.bad{background:var(--bad-soft);color:var(--bad)}
.tag.warn{background:var(--warn-soft);color:var(--warn)}
.tag.ok{background:var(--accent-soft);color:var(--accent-deep)}
.dk .tag{background:var(--dark2);color:var(--dark-muted)}
@media(max-width:640px){.step{padding:22px 18px}}
/* table */
table{width:100%;border-collapse:collapse;font-size:14.5px;margin:6px 0 2px}
th{text-align:left;font-family:var(--f-mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);padding:0 10px 10px 0;font-weight:600}
.dk th{color:var(--dark-muted)}
th.r,td.r{text-align:right}
td{padding:11px 10px 11px 0;border-top:1px solid var(--line);vertical-align:top}
.dk td{border-top-color:var(--dark-line)}
td.num{font-variant-numeric:tabular-nums;white-space:nowrap;font-family:var(--f-mono);font-size:13.5px}
td.hot{color:var(--bad);font-weight:600}
td.good{color:var(--accent-deep);font-weight:600}
.dk td.good{color:var(--accent)}
tr.tot td{border-top:2px solid var(--ink);font-weight:700}
.dk tr.tot td{border-top-color:#fff}
.scroll{overflow-x:auto;margin:0 -4px;padding:0 4px}
/* stats */
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:6px}
.stats>div{background:var(--paper);border-radius:16px;padding:16px;min-width:0}
.dk .stats>div{background:var(--dark2)}
.stats .v{font-family:var(--f-display);font-weight:800;font-size:clamp(20px,2.4vw,30px);line-height:1.05;letter-spacing:-.03em;white-space:nowrap}
.stats>div.hl{background:var(--accent);color:var(--on-acc)}
.stats>div.hl .l{color:var(--on-acc-m)}
.stats>div.rd{background:var(--bad-soft)}.stats>div.rd .v{color:var(--bad)}
.stats .l{font-family:var(--f-mono);font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-top:8px;line-height:1.4}
.dk .stats .l{color:var(--dark-muted)}
@media(max-width:820px){.stats{grid-template-columns:1fr 1fr}}
/* misc */
.did{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.did li{display:grid;grid-template-columns:16px 1fr;gap:10px;font-size:16px}
.did li::before{content:"";width:11px;height:2px;background:var(--accent);margin-top:12px}
.soul{margin-top:4px;font-size:clamp(16.5px,1.6vw,19px);border-left:3px solid var(--accent);padding-left:16px;max-width:720px}
.soul b{font-weight:600;box-shadow:inset 0 -.45em 0 var(--accent-soft)}
.dk .soul b{box-shadow:none;color:var(--accent)}
.bars{display:grid;gap:8px;margin-top:4px}
.bar{display:grid;grid-template-columns:minmax(120px,210px) 1fr auto;gap:12px;align-items:center;font-size:14.5px}
.bar i{display:block;height:11px;border-radius:999px;background:var(--accent)}
.bar .t{height:11px;border-radius:999px;background:var(--line);overflow:hidden}
.dk .bar .t{background:var(--dark-line)}
.bar b{font-family:var(--f-mono);font-size:13px;font-weight:600;white-space:nowrap}
.bar i.r{background:var(--bad)}.bar i.w{background:var(--warn)}
@media(max-width:560px){.bar{grid-template-columns:1fr;gap:4px}.bar b{justify-self:start}}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:18px}
@media(max-width:860px){.grid2{grid-template-columns:1fr}}
.box{background:var(--paper);border-radius:16px;padding:20px;display:grid;gap:8px;align-content:start}
.dk .box{background:var(--dark2)}
.box.acc{background:var(--accent);color:var(--on-acc)}
.box.acc .label{color:var(--on-acc-m)}
.box.red{background:var(--bad-soft)}
.box h3{font-size:19px}
.flowline{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-family:var(--f-mono);font-size:13px;margin-top:4px}
.flowline span{padding:8px 13px;border-radius:999px;background:var(--paper)}
.dk .flowline span{background:var(--dark2)}
.flowline i{width:14px;height:2px;background:var(--accent)}
.flowline span:last-child{background:var(--accent);color:var(--on-acc)}
.foot{padding-block:40px;color:var(--muted);font-size:13px;font-family:var(--f-mono)}
code{font-family:var(--f-mono);font-size:13.5px;background:var(--paper);padding:2px 7px;border-radius:6px}
.dk code{background:var(--dark2);color:#fff}
"""

def rows(data, cls=None):
    out=[]
    for r in data:
        tds=[]
        for i,c in enumerate(r):
            k=(cls or {}).get(i,'')
            tds.append('<td class="%s">%s</td>'%(k,c) if k else '<td>%s</td>'%c)
        out.append('<tr>'+''.join(tds)+'</tr>')
    return '\n'.join(out)

def bar(label, pct, val, kind=''):
    return ('<div class="bar"><span>%s</span><span class="t"><i class="%s" style="width:%.1f%%"></i></span><b>%s</b></div>'
            %(label, kind, max(min(pct,100),0), val))

H = []
A = H.append
A('''<!doctype html><html lang="ru"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Аудит Google Ads — АвтоБатя, Гомель</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;800&family=Onest:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">
<style>%s</style></head><body>''' % CSS)

# ---------- HERO ----------
A('''<header class="hero"><div class="wrap">
<div class="topbar"><div class="label">Аудит кабинета <b>Google Ads</b></div>
<div class="label">14 декабря 2026</div></div>
<h1>АвтоБатя, Гомель.<br>Что в кабинете и где <span class="acc">деньги лежат</span></h1>
<p class="lead">Аккаунт 358-996-0105, сайт avtobatya.by. Смотрел последние 30 дней: 19 ноября — 12 декабря. Всё по фактическим данным из кабинета, ничего не менял.</p>
<div class="spec">
<div><div class="v">2,54 $</div><div class="k">за одну запись<br>(не за «конверсию»)</div></div>
<div><div class="v">460,80 $</div><div class="k">расход<br>за 30 дней</div></div>
<div><div class="v">181</div><div class="k">записи<br>за 30 дней</div></div>
<div><div class="v">5,88</div><div class="k">средний показатель<br>качества</div></div>
</div></div></header>''')

# ---------- ГЛАВНОЕ ----------
A('''<section class="white"><div class="wrap">
<div class="head"><div class="label">Коротко</div>
<h2>Кабинет живой и зарабатывает. Но половина рычагов не нажата</h2>
<p class="lead">Аккаунт не сломан — он собран аккуратно, минус-слова проработаны, запросы чистые. Проблемы не в том, что что-то горит, а в том, что несколько простых вещей не сделаны, и каждая стоит денег.</p></div>
<div class="stats">
<div class="hl"><div class="v">7</div><div class="l">точек роста<br>нашёл</div></div>
<div class="rd"><div class="v">40 из 40</div><div class="l">групп с одним<br>объявлением</div></div>
<div class="rd"><div class="v">18 из 40</div><div class="l">объявлений ведут<br>на главную</div></div>
<div><div class="v">23 %</div><div class="l">«конверсий» —<br>это клик по карте</div></div>
</div>
<p class="soul" style="margin-top:26px">По Минску мы уже прошли этот путь: там заявка стоила 11,97 $ в октябре и 1,80 $ на прошлой неделе. <b>Лечилось ровно тем же: вторые объявления, точные посадочные, гео в ключах.</b> Здесь стартовая позиция лучше — значит и ход будет короче.</p>
</div></section>''')

# ---------- СТРУКТУРА ----------
A('''<section><div class="wrap">
<div class="head"><div class="label">Что вообще в кабинете</div><h2>Структура</h2></div>
<div class="scroll"><table>
<tr><th>Кампания</th><th>Статус</th><th class="r">Бюджет/день</th><th class="r">Расход 30 дн</th><th class="r">Клики</th><th class="r">CTR</th><th class="r">Конверсии</th><th class="r">Доля показов</th></tr>''')
A(rows([
 ['СТО + Электрика','<span class="tag ok">работает</span>','11,00 $','277,14 $','730','11,33 %','173,2','59,1 %'],
 ['Подвеска + Тормозная','<span class="tag ok">работает</span>','10,00 $','183,66 $','312','14,16 %','63,5','62,5 %'],
 ['Двигатель + Охлаждение','<span class="tag">пауза</span>','2,00 $','0,00 $','0','—','0','—'],
 ['Трансмиссия + Рулевое','<span class="tag">пауза</span>','2,00 $','0,00 $','0','—','0','—'],
 ['Двигатель + Охлаждение (NEW)','<span class="tag">пауза</span>','2,00 $','0,00 $','0','—','0','—'],
 ['Подвеска + Тормозная (NEW)','<span class="tag">пауза</span>','2,00 $','0,00 $','0','—','0','—'],
 ['СТО + Электрика (NEW)','<span class="tag">пауза</span>','2,00 $','0,00 $','0','—','0','—'],
 ['ПОИСК — автосервис (общие)','<span class="tag">пауза</span>','14,00 $','0,00 $','0','—','0','—'],
], {2:'num r',3:'num r',4:'num r',5:'num r',6:'num r',7:'num r'}))
A('''<tr class="tot"><td>Итого</td><td></td><td class="num r">21,00 $</td><td class="num r">460,80 $</td><td class="num r">1042</td><td class="num r">12,08 %</td><td class="num r">236,7</td><td class="num r">—</td></tr>
</table></div>
<ul class="did" style="margin-top:22px">
<li>Работают две кампании из восьми. Шесть на паузе — это дубли тех же направлений, собранные под другую стратегию и брошенные.</li>
<li>Гео: только город Гомель, по присутствию. КМС и поисковые партнёры выключены — правильно, весь бюджет в поиске.</li>
<li>Минус-слова: 5 общих списков и 240 слов на уровне кампаний и групп. Проработано серьёзно — в поисковых запросах мусора почти нет.</li>
<li>Показы по будням 7:00–21:00 и в субботу, воскресенье выключено.</li>
<li>94 % расхода и 93 % конверсий — с мобильных. Десктоп практически не даёт ничего.</li>
</ul>
</div></section>''')

# ---------- ШАГИ ----------
A('''<section class="white"><div class="wrap">
<div class="head"><div class="label">Пошагово</div><h2>Что нашёл и что с этим делать</h2>
<p class="lead">Семь точек. Порядок — по тому, сколько денег это приносит и как быстро видно результат.</p></div>
<div class="steps">''')

# шаг 1
A('''<div class="step dk">
<div class="st-h"><div class="st-n">ШАГ 01</div><span class="tag bad">бьёт по всему</span><span class="tag warn">нужно твоё решение</span></div>
<h3>Google учится не на записях, а на кликах по карте</h3>
<p class="lead">В аккаунте два конверсионных действия, и оба помечены как основные. Значит стратегия «Максимум конверсий» считает их равноценными и оптимизируется на оба.</p>
<div class="scroll"><table>
<tr><th>Действие</th><th class="r">За 30 дней</th><th class="r">Доля</th><th>Категория в кабинете</th><th>Это заявка?</th></tr>''')
A(rows([
 ['Запись','181,3','77 %','<code>Покупка</code>','<span class="tag ok">да</span>'],
 ['Проложить маршрут','55,3','23 %','<code>Покупка</code>','<span class="tag bad">нет, клик по карте</span>'],
], {1:'num r',2:'num r'}))
A('''</table></div>
<p class="soul"><b>Каждая четвёртая «конверсия» — это человек, который нажал «проложить маршрут».</b> Он может и не доехать. Алгоритм же считает это таким же успехом, как запись, и гонит трафик туда, где люди чаще жмут карту.</p>
<ul class="did">
<li>Цена «конверсии» в отчётах — 1,95 $. Реальная цена записи — <b>2,54 $</b>. Разница в 30 % и есть эти клики по карте.</li>
<li>Обе конверсии стоят в категории «Покупка». Для записи на сервис правильная категория — «Заявка» или «Запись на приём»: Google по-разному оценивает ценность таких действий.</li>
<li>Что предлагаю: «Проложить маршрут» перевести из основных в дополнительные. Данные продолжат собираться, но стратегия перестанет считать это целью.</li>
</ul>
</div>''')

# шаг 2
A('''<div class="step">
<div class="st-h"><div class="st-n">ШАГ 02</div><span class="tag bad">дешёвая победа</span></div>
<h3>В каждой группе ровно одно объявление. Сила — «средняя» у всех сорока</h3>
<p class="lead">Google ротирует объявления внутри группы и учится, какое работает лучше. Когда объявление одно, ротировать нечего, и прогноз CTR остаётся слабым.</p>
<div class="stats">
<div class="rd"><div class="v">40</div><div class="l">активных<br>объявлений</div></div>
<div class="rd"><div class="v">40</div><div class="l">групп, и в каждой<br>только одно</div></div>
<div class="rd"><div class="v">0</div><div class="l">объявлений с силой<br>«отличная»</div></div>
<div><div class="v">3</div><div class="l">описания из 4<br>возможных</div></div>
</div>
<p>Второй момент: во всех сорока группах стоит <b>один и тот же набор заголовков</b>. Меняется только последний. Группа «Замена сайлентблоков» показывает то же, что и «Компьютерная диагностика».</p>
<div class="scroll"><table>
<tr><th>Что видит человек по запросу «замена сайлентблоков»</th></tr>
<tr><td><code>{KeyWord:СТО Автосервис в Гомеле}</code> · Ремонт и Обслуживание Авто · Автосервис в Гомеле · ул. Текстильная д. 8, к. 9 · Удобное Месторасположение · Комфортное Ожидание · Опытные Механики со Стажем · Скидки % для Клиентов</td></tr>
</table></div>
<ul class="did">
<li>Ни одного заголовка про сайлентблоки, кроме подставленного ключа. Человек ищет конкретную работу — видит общий сервис.</li>
<li>«Скидки % для Клиентов» — знак процента без числа выглядит как недозаполненный шаблон.</li>
<li>Что предлагаю: добавить в десяток самых дорогих групп по второму объявлению, где первые три заголовка — про саму услугу и её цену. По Минску это подняло CTR с 8,7 % до 12,8 % за один день.</li>
</ul>
</div>''')

# шаг 3
A('''<div class="step">
<div class="st-h"><div class="st-n">ШАГ 03</div><span class="tag bad">держит качество</span></div>
<h3>Восемнадцать объявлений из сорока ведут на главную — при живых профильных страницах</h3>
<p class="lead">На сайте есть страницы под подвеску, тормоза и диагностику. Но почти половина групп всё равно отправляет людей на главную.</p>
<div class="scroll"><table>
<tr><th>Группа</th><th>Куда ведёт сейчас</th><th>Куда просится</th></tr>''')
A(rows([
 ['Замена тормозной жидкости','<code>/</code>','<code>/tormoz</code>'],
 ['Прокачка тормозов','<code>/</code>','<code>/tormoz</code>'],
 ['Замена тормозных барабанов','<code>/</code>','<code>/tormoz</code>'],
 ['Замена тормозного цилиндра','<code>/</code>','<code>/tormoz</code>'],
 ['Замена тормозного шланга','<code>/</code>','<code>/tormoz</code>'],
 ['Замена тормозных трубок','<code>/</code>','<code>/tormoz</code>'],
 ['Замена главного тормозного цилиндра','<code>/</code>','<code>/tormoz</code>'],
 ['Замена амортизаторов','<code>/</code>','<code>/podveska</code>'],
 ['Замена стоек амортизаторов','<code>/</code>','<code>/podveska</code>'],
 ['Замена сайлентблоков','<code>/</code>','<code>/podveska</code>'],
 ['Замена втулок стабилизатора','<code>/</code>','<code>/podveska</code>'],
 ['Замена подшипника ступицы','<code>/</code>','<code>/podveska</code>'],
 ['Замена шруса','<code>/</code>','<code>/podveska</code>'],
 ['Ремонт ручника','<code>/</code>','<code>/tormoz</code>'],
]))
A('''</table></div>
<p>Ещё четыре группы — карданный вал, редуктор моста, замена датчика, лямбда-зонд — ведут на главную, и отдельной страницы под них нет. Это нормально, пока их мало.</p>
<div class="plain" style="margin-top:4px;background:var(--bad-soft)"><b>А вот это важнее.</b> На сайте девять страниц под услуги, а реклама ведёт только на четыре. Пять готовых страниц стоят вообще без трафика: <code>/motor</code>, <code>/mkpp</code>, <code>/electric</code>, <code>/rulevoe</code>, <code>/to</code>. Их не надо создавать — они уже написаны и ждут.</div>
<p class="soul">Самое дорогое в этом списке — <b>«Замена сайлентблоков»: 18,81 $ за месяц</b>. Человек ищет замену сайлентблоков, попадает на главную страницу автосервиса и ищет нужное сам. Часть уходит сразу.</p>
<ul class="did">
<li>Что предлагаю: переставить ссылки у этих четырнадцати групп на профильные страницы и запустить рекламу на пять простаивающих. Правка механическая, риска никакого.</li>
</ul>
</div>''')

# шаг 4
A('''<div class="step dk">
<div class="st-h"><div class="st-n">ШАГ 04</div><span class="tag warn">долгая игра</span></div>
<h3>Показатель качества 5,88. Тянет вниз оценка страницы</h3>
<p class="lead">Разложил качество на три части по всем ключам, у которых есть оценка. Объявления Google считает неплохими, а вот страницы — слабыми.</p>
<div class="bars">''')
A(bar('Объявления выше среднего', 100*206/283, '206 из 283'))
A(bar('Прогноз CTR выше среднего', 100*119/283, '119 из 283', 'w'))
A(bar('Страница выше среднего', 100*12/283, '12 из 283', 'r'))
A('''</div>
<div class="stats" style="margin-top:20px">
<div><div class="v">283</div><div class="l">ключей<br>имеют оценку</div></div>
<div class="rd"><div class="v">105</div><div class="l">ключей: страница<br>ниже среднего</div></div>
<div><div class="v">166</div><div class="l">ключей: страница<br>средняя</div></div>
<div class="hl"><div class="v">12</div><div class="l">ключей: страница<br>выше среднего</div></div>
</div>
<p style="margin-top:18px">Технически с сайтом всё в порядке: отвечает за 184–262 мс, на телефоне главное изображение рисуется за 1,0–2,0 секунды. Хостинг не при чём, и трогать его не надо.</p>
<ul class="did">
<li>Оценка страницы у Google — это сравнение с конкурентами по той же теме, а не абсолютная годность. Страницы есть под все направления, но реклама пользуется четырьмя из девяти.</li>
<li>На страницах нет ни одного тега <code>h2</code> и нет микроразметки. Для Tilda это обычное дело, но Google из-за этого хуже понимает, о чём страница.</li>
<li>Шаг 03 (точные посадочные) уже чинит часть этого — бесплатно и сразу.</li>
</ul>
</div>''')

# шаг 5
A('''<div class="step">
<div class="st-h"><div class="st-n">ШАГ 05</div><span class="tag warn">упираемся в ранг</span></div>
<h3>Треть аукционов проигрываем по рангу. Бюджет почти не мешает</h3>
<div class="scroll"><table>
<tr><th>Кампания</th><th class="r">Доля показов</th><th class="r">Потеря по рангу</th><th class="r">Потеря по бюджету</th><th class="r">Доля верхних позиций</th></tr>''')
A(rows([
 ['СТО + Электрика','59,1 %','35,2 %','5,7 %','45,9 %'],
 ['Подвеска + Тормозная','62,5 %','37,5 %','0,0 %','46,7 %'],
], {1:'num r good',2:'num r hot',3:'num r',4:'num r'}))
A('''</table></div>
<p>Для сравнения: по Минску мы держим 33–45 % доли показов. Здесь <b>почти 60 %</b> — это сильно, конкуренция в Гомеле мягче.</p>
<ul class="did">
<li>Потеря по бюджету почти нулевая — деньги не кончаются. Два дня были исключением: 2 декабря 40,3 % и 5 декабря 33,1 % потеряно из-за бюджета.</li>
<li>Оставшиеся 35–37 % уходят по рангу, то есть из-за качества и ставки. Это и лечится шагами 02–04.</li>
<li>Поднимать бюджет сейчас смысла мало: упираемся не в деньги, а в ранг.</li>
</ul>
</div>''')

# шаг 6
A('''<div class="step">
<div class="st-h"><div class="st-n">ШАГ 06</div><span class="tag">на будущее</span></div>
<h3>Из 904 ключей за месяц показывались 248</h3>
<div class="stats">
<div><div class="v">904</div><div class="l">активных<br>ключа</div></div>
<div class="hl"><div class="v">248</div><div class="l">реально<br>показывались</div></div>
<div class="rd"><div class="v">653</div><div class="l">молчат<br>весь месяц</div></div>
<div><div class="v">610 / 294</div><div class="l">точное /<br>фразовое</div></div>
</div>
<p style="margin-top:18px">Сами по себе молчащие ключи денег не тратят и вреда не наносят — это не дыра в бюджете. Но они маскируют картину: по отчёту кажется, что охвачено всё, а работают два с половиной десятка фраз.</p>
<div class="scroll"><table>
<tr><th>Группа</th><th class="r">Расход</th><th class="r">Клики</th><th class="r">Конверсии</th><th class="r">Цена конверсии</th></tr>''')
A(rows([
 ['СТО Гомель','212,27 $','580','143,2','1,48 $'],
 ['Диагностика подвески','45,66 $','80','20,7','2,21 $'],
 ['Автосервис Гомель','31,33 $','56','13,5','2,32 $'],
 ['Ремонт подвески','28,04 $','36','3,0','9,35 $'],
 ['Компьютерная диагностика авто','22,40 $','67','11,7','1,91 $'],
 ['Замена сайлентблоков','18,81 $','26','5,0','3,76 $'],
], {1:'num r',2:'num r',3:'num r',4:'num r'}))
A('''</table></div>
<p class="soul">Одна группа — <b>«СТО Гомель» — забирает 46 % всего расхода и даёт 60 % всех конверсий по 1,48 $.</b> Это ядро аккаунта. А «Ремонт подвески» при схожем расходе даёт конверсию за 9,35 $ — в шесть раз дороже.</p>
<ul class="did">
<li>Что предлагаю: в «Ремонт подвески» заглянуть отдельно — там либо объявление не то, либо запросы слишком общие. Пока ничего не выключаю, нужно твоё слово.</li>
</ul>
</div>''')

# шаг 7
A('''<div class="step">
<div class="st-h"><div class="st-n">ШАГ 07</div><span class="tag warn">мелочь, но важная</span></div>
<h3>Две кампании настроены по-разному, хотя должны одинаково</h3>
<div class="grid2">
<div class="box red"><div class="label">Подвеска + Тормозная</div><h3>Присутствие <u>или интерес</u></h3>
<p style="margin:0">Объявления видят и те, кто просто интересуется Гомелем — например, ищет из другого города. Для сервиса, куда надо физически приехать, это лишние показы.</p></div>
<div class="box"><div class="label">СТО + Электрика</div><h3>Только присутствие</h3>
<p style="margin:0">Показы только тем, кто находится в Гомеле. Так и должно быть.</p></div>
</div>
<ul class="did" style="margin-top:18px">
<li>Косвенное подтверждение: в поисковых запросах нашёлся <code>ремонт абс минск</code> за 1,53 $. Минск — не наш город.</li>
<li>Расписание у кампаний тоже разное: «СТО + Электрика» работает до 21:00, «Подвеска» — до 19:00. Решить, какое правильно, и выровнять.</li>
<li>Ещё: тега ремаркетинга Google Ads на сайте нет — аудитории не собираются, вернуть ушедших нечем.</li>
<li>На сайте в шапке ссылка «проложить маршрут» ведёт на карту <b>Минска</b>, а не Гомеля. Внизу страницы — правильная. Мелочь, но человек, который жмёт маршрут, видит чужой город.</li>
<li>Акция на страницах разъехалась: на главной «скидка 10 % до 18 декабря», на <code>/podveska</code> висит <b>«до 8 октября»</b> — просрочена на два месяца. На <code>/tormoz</code> и <code>/diagnost</code> акции нет вообще. Человек с объявления про скидку попадает на страницу с чужой датой или без скидки.</li>
</ul>
</div>''')

A('</div></div></section>')

# ---------- ДИНАМИКА ----------
A('''<section><div class="wrap">
<div class="head"><div class="label">Что происходит сейчас</div><h2>С 7 декабря трафик упал вдвое</h2>
<p class="lead">Это не поломка: доля показов держится на месте, бюджет не кончается. Аукционов стало меньше — спрос просел сам.</p></div>
<div class="scroll"><table>
<tr><th>Период</th><th class="r">Расход в день</th><th class="r">Кликов в день</th><th class="r">Показов в день</th><th class="r">Доля показов</th></tr>''')
A(rows([
 ['19.11 — 05.12','20,51 $','47','386','60,8 %'],
 ['07.12 — 12.12','13,13 $','27','240','59,8 %'],
], {1:'num r',2:'num r',3:'num r',4:'num r'}))
A('''</table></div>
<div class="grid2" style="margin-top:24px">
<div class="box"><div class="label">Что не изменилось</div><h3>Доля показов 60 %</h3><p style="margin:0">Если бы нас выдавливали конкуренты, доля бы упала. Она на месте — значит мы берём ту же долю от меньшего пирога.</p></div>
<div class="box red"><div class="label">Что изменилось</div><h3>Подвеска просела сильнее</h3><p style="margin:0">CTR с 14,8 % до 10,5 %, цена клика с 0,59 $ до 0,73 $, конверсии с 37,5 до 8. Здесь уже не только сезон.</p></div>
</div>
<p style="margin-top:22px">4 и 5 декабря конверсий ноль при расходе 14,77 $ и 22,57 $. Два дня подряд без единой записи — стоит проверить, работал ли в эти дни приём звонков.</p>
</div></section>''')

# ---------- ПЛАН ----------
A('''<section class="dark"><div class="wrap">
<div class="head"><div class="label">Итог</div><h2>Что делаем и в каком порядке</h2>
<p class="lead">Сначала то, что не требует ни денег, ни времени на обучение. Ничего из этого я без твоего слова не трогаю.</p></div>
<div class="scroll"><table>
<tr><th>Что</th><th>Зачем</th><th>Когда видно</th><th>Риск</th></tr>''')
A(rows([
 ['Переставить 14 посадочных на профильные страницы','Растёт оценка страницы и конверсия в запись','3–5 дней','нет'],
 ['«Проложить маршрут» — из основных в дополнительные','Алгоритм начнёт учиться только на записях','7–10 дней','низкий'],
 ['Вторые объявления в 10 дорогих групп','Google получает что ротировать, растёт прогноз CTR','2–4 дня','нет'],
 ['Заголовки под услугу вместо общих','Человек видит в объявлении то, что искал','сразу','нет'],
 ['Выровнять гео и расписание у двух кампаний','Убрать показы людям вне Гомеля','сразу','нет'],
 ['Разобрать группу «Ремонт подвески»','Конверсия там 9,35 $ против 1,48 $ у ядра','неделя','нет'],
 ['Поставить тег ремаркетинга','Начать собирать аудитории на будущее','месяц','нет'],
], {2:'num',3:''}))
A('''</table></div>
<div class="flowline"><span>посадочные</span><i></i><span>вторые объявления</span><i></i><span>конверсии</span><i></i><span>смотрим неделю</span></div>
<p class="soul" style="margin-top:28px">Чего делать <b>не</b> надо: трогать хостинг (сайт быстрый), поднимать бюджет (упираемся в ранг, а не в деньги), чистить молчащие ключи (они ничего не стоят) и расширять минус-слова — их уже 11 тысяч, запросы чистые.</p>
</div></section>''')

A('<div class="wrap foot">Данные: Google Ads API v26, аккаунт 358-996-0105, период 19.11–12.12.2026. Мусорных конверсий в аккаунте нет, все 236,7 — это «Запись» и «Проложить маршрут». Замеры скорости сайта — в браузере, не через curl.</div>')
A('</body></html>')

open('audit-avtobatya-14-12.html','w',encoding='utf-8').write('\n'.join(H))
print('ok')

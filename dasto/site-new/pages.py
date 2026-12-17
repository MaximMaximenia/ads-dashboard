# -*- coding: utf-8 -*-
from build import page, request_block, fix
import re

TEL='+375296606560'; TELV='+375 (29) 660-65-60'
ADDR='г. Минск, Подлесная ул., 81'
ORG={"@type":"AutoRepair","name":"Дасто","telephone":TEL,
     "address":{"@type":"PostalAddress","streetAddress":"Подлесная ул., 81",
                "addressLocality":"Минск","addressCountry":"BY"}}

def faq_block(title, lead, qa):
    """FAQ в разметке сайта + JSON-LD отдаём отдельно"""
    items=''.join(
      '<details class="faq-item"><summary><b>%02d</b><span>%s</span></summary>'
      '<div class="faq-ans"><p>%s</p></div></details>'%(i+1,q,a)
      for i,(q,a) in enumerate(qa))
    return ('<section class="faq-sec" id="faq"><div class="wrap">'
            '<h2>%s</h2><p class="faq-lead">%s</p>'
            '<div class="faq-list">%s</div></div></section>'%(title,lead,items))

def faq_ld(qa):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qa]}

def crumbs_ld(name, url):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Главная","item":"https://dasto.by/"},
      {"@type":"ListItem","position":2,"name":name,"item":url}]}

def proc(h2, steps, photos):
    li=''.join('<li><b>%02d</b><div><h3>%s</h3><p>%s</p></div></li>'%(i+1,t,p)
               for i,(t,p) in enumerate(steps))
    im=''.join('<img src="../img/%s" alt="%s" width="900" height="600" loading="lazy">'%(s,a)
               for s,a in photos)
    return ('<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
            '<h2>%s</h2><ol class="sv-steps">%s</ol></div>'
            '<div class="sv-proc-photos">%s</div></div></section>'%(h2,li,im))

# ─────────────────────────── О КОМПАНИИ ───────────────────────────
qa_about=[
 ("Сколько лет вы работаете?",
  "Мастера, которые стоят за подъёмниками в Дасто, в ремонте больше десяти лет. Сервис работает в Минске на Подлесной, 81."),
 ("Вы чините только определённые марки?",
  "Нет. Берём легковые автомобили любых марок — европейские, японские, корейские, американские. Если по вашей машине нужен специнструмент, которого у нас нет, скажем об этом сразу, а не после разборки."),
 ("Даёте ли гарантию?",
  "Да. На выполненные работы даём гарантию и выдаём акт выполненных работ — бумагу, с которой можно вернуться, если что-то пошло не так."),
 ("Можно забрать старые детали?",
  "Да, отдаём. Это обычная практика: вы видите, что именно меняли и в каком состоянии была деталь."),
 ("Вы делаете что-то без согласования?",
  "Нет. Сначала осматриваем машину, показываем проблему и называем цену. Работы начинаются только после вашего «да»."),
]
about_body = (
 '<section class="mini-lead"><div class="wrap ml-in"><div class="ml-text">'
 '<b>Автосервис на Подлесной, 81 — без «ой, тут ещё нашли»</b>'
 '<span>Осмотр, цена, ваше согласие — и только потом ремонт</span>'
 '</div></div></section>'
 + proc('Как устроена работа в Дасто', [
    ("Записываетесь","Звоните, пишете в Viber или оставляете заявку на сайте. Подбираем время, чтобы вы приехали и сразу заехали на подъёмник, а не стояли в очереди."),
    ("Смотрим машину","Поднимаем, осматриваем, показываем вам то, что нашли. Не на словах — вы стоите рядом и видите деталь."),
    ("Называем цену","Говорим стоимость работ и запчастей до начала ремонта. Если по ходу вскрывается что-то ещё, останавливаемся и звоним вам."),
    ("Делаем и отдаём","Работаем только по согласованному списку. Старые детали отдаём, на работы выдаём акт и гарантию."),
   ], [("hero-garage.webp","Бокс автосервиса Дасто в Минске"),
       ("galereya/17-s.webp","Подъёмник в боксе СТО Дасто"),
       ("galereya/04-s.webp","Мастер за работой в автосервисе Дасто")])
 + '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
   '<h2>Что мы делаем</h2>'
   '<p>Обслуживаем и ремонтируем легковые автомобили: ходовая часть, тормоза, двигатель, '
   'выхлопная система, замена масла и ремня ГРМ, компьютерная диагностика. '
   'Отдельно — развал-схождение на 3D-стенде и регулировка фар на оптическом приборе: '
   'эти два поста у нас работают каждый день, с ними чаще всего и приезжают.</p>'
   '<p>Диагностика подвески и тормозной системы — бесплатно. Это не маркетинговый ход: '
   'нам проще потратить пятнадцать минут и показать вам, что именно стучит, '
   'чем потом спорить о списке работ.</p>'
   '<ul class="sv-list">'
   '<li><a href="../razval-shozhdenie/">Развал схождение 3D</a></li>'
   '<li><a href="../regulirovka-far/">Регулировка света фар</a></li>'
   '<li><a href="../remont-podveski/">Ремонт подвески</a></li>'
   '<li><a href="../remont-tormozov/">Ремонт тормозной системы</a></li>'
   '<li><a href="../zamena-kolodok/">Замена тормозных колодок</a></li>'
   '<li><a href="../protochka-diskov/">Проточка тормозных дисков</a></li>'
   '<li><a href="../remont-dvigatelya/">Ремонт и замена двигателя</a></li>'
   '<li><a href="../zamena-grm/">Замена ремня и цепи ГРМ</a></li>'
   '<li><a href="../remont-glushiteley/">Ремонт и замена глушителя</a></li>'
   '<li><a href="../zamena-masla/">Замена масла</a></li>'
   '<li><a href="../kompyuternaya-diagnostika/">Компьютерная диагностика</a></li>'
   '</ul></div></div></section>'
 + '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
   '<h2>Реквизиты</h2>'
   '<p>ООО «ДАСТО», УНП 193517013.<br>'
   'Юридический адрес: 220138, г. Минск, ул. Подлесная, 81, каб. 7.<br>'
   'Сервис работает по будням с 9:00 до 19:00.</p>'
   '</div></div></section>'
)
p,n = page(slug='o-kompanii', d=1,
  title='О компании — автосервис Дасто в Минске | СТО Дасто',
  desc='СТО Дасто на Подлесной, 81 в Минске: мастера с опытом больше 10 лет, работы только после согласования, гарантия и акт, старые детали отдаём. Диагностика подвески бесплатно.',
  h1='Автосервис, в который', h1hl='возвращаются',
  crumb='О компании', hero='hero-garage.webp',
  heroalt='Бокс автосервиса Дасто в Минске на Подлесной, 81',
  points=['Мастера с опытом больше 10 лет','Цену называем до начала работ',
          'Гарантия и акт выполненных работ','Старые детали отдаём вам'],
  body=about_body,
  req=request_block(d=1, img='hero-garage.webp', alt='Бокс автосервиса Дасто на Подлесной, 81',
                    h2='Запишитесь в&nbsp;Дасто', service='О компании (форма на странице)',
                    btn='Записаться на осмотр'),
  faq=faq_block('Частые вопросы о сервисе','Коротко отвечаем на то, что спрашивают при первом звонке.',qa_about),
  ld=[{"@context":"https://schema.org", **ORG, "url":"https://dasto.by/o-kompanii/"},
      crumbs_ld('О компании','https://dasto.by/o-kompanii/'), faq_ld(qa_about)])
print('о компании: %s (%d символов)'%(p,n))

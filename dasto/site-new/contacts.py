# -*- coding: utf-8 -*-
from build import page, request_block
from pages import faq_block, faq_ld, crumbs_ld, ORG

qa=[
 ("Как до вас доехать?",
  "Минск, Подлесная улица, 81. Ориентир — съезд с МКАД в сторону Колодищ. На карте выше есть кнопки маршрута в Яндекс Картах и Google Картах: нажмите, и навигатор проложит дорогу от вашего места."),
 ("Когда вы работаете?",
  "С понедельника по пятницу, с 9:00 до 19:00. Суббота и воскресенье — выходные."),
 ("Нужно ли записываться заранее?",
  "Лучше записаться: так вы приедете ко времени и сразу заедете на подъёмник. Если есть свободный пост, примем и без записи, но тогда возможно ожидание."),
 ("Можно написать, а не звонить?",
  "Да. Пишите в Viber или Telegram на тот же номер — отвечаем в рабочее время. Можно оставить заявку в форме, перезвоним сами."),
 ("Есть ли у вас парковка?",
  "Да, у сервиса есть место, где оставить машину, пока мы её смотрим."),
]

body = (
 '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
 '<h2>Связаться с нами</h2>'
 '<ol class="sv-steps">'
 '<li><b>01</b><div><h3>Позвонить</h3><p>'
 '<a href="tel:+375296606560">+375 (29) 660-65-60</a> — самый быстрый способ. '
 'Отвечаем в будни с 9:00 до 19:00.</p></div></li>'
 '<li><b>02</b><div><h3>Написать в мессенджер</h3><p>'
 '<a href="https://msngr.link/vi/375296606560" target="_blank" rel="noopener">Viber</a> или '
 '<a href="https://t.me/dacto_cto" target="_blank" rel="noopener">Telegram</a> на тот же номер. '
 'Удобно, если вы за рулём или на работе: опишите проблему, ответим текстом.</p></div></li>'
 '<li><b>03</b><div><h3>Написать на почту</h3><p>'
 '<a href="mailto:ooo.dasto@gmail.com">ooo.dasto@gmail.com</a> — для документов, счетов и вопросов от организаций.</p></div></li>'
 '<li><b>04</b><div><h3>Оставить заявку</h3><p>'
 'Заполните форму ниже — перезвоним в течение 15 минут в рабочее время '
 'и подберём время без очереди.</p></div></li>'
 '</ol></div>'
 '<div class="sv-proc-photos">'
 '<img src="../img/galereya/17-s.webp" alt="Бокс СТО Дасто на Подлесной, 81" width="480" height="480" loading="lazy">'
 '<img src="../img/hero-garage.webp" alt="Автосервис Дасто в Минске" width="900" height="600" loading="lazy">'
 '</div></div></section>'
 '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
 '<h2>Режим работы и реквизиты</h2>'
 '<p><b>Адрес:</b> г. Минск, Подлесная ул., 81<br>'
 '<b>Телефон:</b> <a href="tel:+375296606560">+375 (29) 660-65-60</a><br>'
 '<b>Почта:</b> <a href="mailto:ooo.dasto@gmail.com">ooo.dasto@gmail.com</a><br>'
 '<b>Часы работы:</b> понедельник — пятница, 9:00–19:00. Суббота и воскресенье — выходные.</p>'
 '<p>ООО «ДАСТО», УНП 193517013.<br>'
 'Юридический адрес: 220138, г. Минск, ул. Подлесная, 81, каб. 7.</p>'
 '</div></div></section>'
)

LD_ORG = {"@context":"https://schema.org","@type":"AutoRepair","name":"Дасто",
  "url":"https://dasto.by/kontakty/","telephone":"+375296606560","email":"ooo.dasto@gmail.com",
  "image":"https://dasto.by/img/og-dasto.jpg",
  "address":{"@type":"PostalAddress","streetAddress":"Подлесная ул., 81",
             "addressLocality":"Минск","postalCode":"220138","addressCountry":"BY"},
  "geo":{"@type":"GeoCoordinates","latitude":53.921070,"longitude":27.672493},
  "openingHoursSpecification":[{"@type":"OpeningHoursSpecification",
     "dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],
     "opens":"09:00","closes":"19:00"}],
  "priceRange":"BYN"}

p,n = page(slug='kontakty', d=1,
  title='Контакты СТО Дасто в Минске — Подлесная, 81 | Телефон и режим работы',
  desc='Автосервис Дасто: Минск, Подлесная ул., 81. Телефон +375 (29) 660-65-60, Viber и Telegram, почта ooo.dasto@gmail.com. Работаем в будни с 9:00 до 19:00.',
  h1='Как нас', h1hl='найти',
  crumb='Контакты', hero='galereya/06.webp',
  heroalt='Автосервис Дасто в Минске, Подлесная улица, 81',
  points=['Минск, Подлесная ул., 81','+375 (29) 660-65-60','Будни с 9:00 до 19:00','Viber и Telegram на тот же номер'],
  body=body, with_map=True,
  req=request_block(d=1, img='zayavka.webp', alt='Запись в автосервис Дасто',
                    h2='Оставьте заявку — перезвоним', service='Контакты (форма на странице)',
                    btn='Отправить заявку'),
  faq=faq_block('Частые вопросы','То, что чаще всего спрашивают перед первым визитом.',qa),
  ld=[LD_ORG, crumbs_ld('Контакты','https://dasto.by/kontakty/'), faq_ld(qa)])
print('контакты: %s (%d символов)'%(p,n))

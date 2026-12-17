# -*- coding: utf-8 -*-
from build import page, request_block
from pages import faq_block, faq_ld
from marki_data import MARKI, HEROES

SERVICES = [('razval-shozhdenie','Развал схождение 3D'),('regulirovka-far','Регулировка света фар'),
            ('remont-podveski','Ремонт подвески'),('remont-tormozov','Ремонт тормозной системы'),
            ('zamena-kolodok','Замена тормозных колодок'),('protochka-diskov','Проточка тормозных дисков'),
            ('remont-dvigatelya','Ремонт и замена двигателя'),('zamena-grm','Замена ремня и цепи ГРМ'),
            ('remont-glushiteley','Ремонт и замена глушителя'),('zamena-masla','Замена масла'),
            ('kompyuternaya-diagnostika','Компьютерная диагностика')]

GAL = ['04','06','08','11','13','15','17','19','21','23','25','27','29','31','33','35']

def crumbs3(name, url):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Главная","item":"https://dasto.by/"},
      {"@type":"ListItem","position":2,"name":"Ремонт по маркам","item":"https://dasto.by/marki/"},
      {"@type":"ListItem","position":3,"name":name,"item":url}]}

made=[]
for i,m in enumerate(MARKI):
    slug='marki/%s'%m['slug']; url='https://dasto.by/%s/'%slug
    steps=''.join('<li><b>%02d</b><div><h3>%s</h3><p>%s</p></div></li>'%(j+1,t,p)
                  for j,(t,p) in enumerate(m['works']))
    g1,g2 = GAL[i%len(GAL)], GAL[(i+5)%len(GAL)]
    body = (
      '<section class="mini-lead"><div class="wrap ml-in"><div class="ml-text">'
      '<b>%s</b><span>Осмотр и цена до начала работ, гарантия и акт</span>'
      '</div></div></section>'%m['lead']
      + '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
        '<h2>Что чаще всего делаем по %s</h2><ol class="sv-steps">%s</ol></div>'
        '<div class="sv-proc-photos">'
        '<img src="../../img/galereya/%s-s.webp" alt="Ремонт автомобиля в сервисе Дасто" width="480" height="480" loading="lazy">'
        '<img src="../../img/galereya/%s-s.webp" alt="Бокс СТО Дасто на Подлесной, 81" width="480" height="480" loading="lazy">'
        '</div></div></section>'%(m['gen'],steps,g1,g2)
      + '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
        '<h2>Услуги для вашего %s</h2>'
        '<p>Все работы делаем на Подлесной, 81. Диагностика подвески и тормозной системы — бесплатно, '
        'компьютерная диагностика — от 20 BYN. Цену по вашей машине назовём после осмотра.</p>'
        '<ul class="sv-list">%s</ul>'
        '<p><a href="../">Другие марки</a> · <a href="../../o-kompanii/">О сервисе</a> · '
        '<a href="../../kontakty/">Контакты и схема проезда</a></p>'
        '</div></div></section>'%(m['gen'],
          ''.join('<li><a href="../../%s/">%s</a></li>'%(s,t) for s,t in SERVICES))
    )
    ld_serv={"@context":"https://schema.org","@type":"Service",
      "name":"Ремонт %s"%m['gen'],"serviceType":"Ремонт и обслуживание автомобилей %s"%m['gen'],
      "areaServed":"Минск","url":url,
      "provider":{"@type":"AutoRepair","name":"Дасто","telephone":"+375296606560",
        "address":{"@type":"PostalAddress","streetAddress":"Подлесная ул., 81",
                   "addressLocality":"Минск","addressCountry":"BY"}}}
    p,n = page(slug=slug, d=2,
      title='Ремонт %s в Минске — СТО Дасто на Подлесной, 81'%m['gen'],
      desc='%s Ходовая, тормоза, двигатель, развал-схождение 3D. Цену называем до начала работ, старые детали отдаём. Минск, Подлесная, 81.'%m['lead'],
      h1='Ремонт %s'%m['gen'], h1hl='в Минске',
      crumb='Ремонт %s'%m['gen'], hero=HEROES[i%len(HEROES)],
      heroalt='Автосервис Дасто в Минске — ремонт %s'%m['gen'],
      points=['Осмотр и цена до начала работ','Гарантия и акт выполненных работ',
              'Старые детали отдаём вам','Диагностика подвески бесплатно'],
      body=body,
      req=request_block(d=2, img='zayavka.webp', alt='Запись в автосервис Дасто',
            h2='Запишитесь на&nbsp;осмотр %s'%m['gen'],
            service='Марка: %s (форма на странице)'%m['gen'], btn='Записаться на осмотр'),
      faq=faq_block('Вопросы по %s'%m['gen'],'Коротко о том, что спрашивают владельцы этой марки.',m['faq']),
      ld=[ld_serv, crumbs3('Ремонт %s'%m['gen'], url), faq_ld(m['faq'])])
    made.append((m['gen'],n))

print('собрано страниц марок:', len(made))
for g,n in made: print('  %-14s %d символов'%(g,n))

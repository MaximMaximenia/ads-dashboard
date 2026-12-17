# -*- coding: utf-8 -*-
from build import page, request_block
from pages import faq_block, faq_ld

def crumbs_art(name, url):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Главная","item":"https://dasto.by/"},
      {"@type":"ListItem","position":2,"name":"Блог","item":"https://dasto.by/blog/"},
      {"@type":"ListItem","position":3,"name":name,"item":url}]}

CTA = ('<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
       '<h2>Если нужна помощь</h2>'
       '<p>Мы на Подлесной, 81 в Минске. Осмотрим машину на подъёмнике, покажем, что нашли, '
       'и назовём цену до начала работ. Диагностика подвески и тормозной системы — бесплатно.</p>'
       '<p>Звоните <a href="tel:+375296606560">+375 (29) 660-65-60</a> или пишите в '
       '<a href="https://msngr.link/vi/375296606560" target="_blank" rel="noopener">Viber</a>. '
       'Можно и <a href="../../kontakty/">оставить заявку</a> — перезвоним.</p>'
       '</div></div></section>')

def sect(h2, paras):
    inner=''.join(p for p in paras)
    return ('<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
            '<h2>%s</h2>%s</div></div></section>'%(h2,inner))

def ul(items):   return '<ul class="sv-list">%s</ul>'%''.join('<li>%s</li>'%i for i in items)
def ol(steps):
    return '<ol class="sv-steps">%s</ol>'%''.join(
      '<li><b>%02d</b><div><h3>%s</h3><p>%s</p></div></li>'%(i+1,t,p) for i,(t,p) in enumerate(steps))
def p_(t):       return '<p>%s</p>'%t

def article(a, date):
    """a — словарь статьи, date — дата публикации YYYY-MM-DD"""
    slug='blog/%s'%a['slug']; url='https://dasto.by/%s/'%slug
    body=''.join(a['body'])+CTA
    ld_art={"@context":"https://schema.org","@type":"Article","headline":a['h1full'],
      "description":a['desc'],"datePublished":date,"dateModified":date,
      "image":"https://dasto.by/img/%s"%a['hero'],"mainEntityOfPage":url,
      "author":{"@type":"Organization","name":"СТО Дасто"},
      "publisher":{"@type":"Organization","name":"СТО Дасто",
        "logo":{"@type":"ImageObject","url":"https://dasto.by/img/logo-dasto.webp"}}}
    ld=[ld_art, crumbs_art(a['h1full'], url)]
    faq=None
    if a.get('faq'):
        faq=faq_block('Коротко','Ответы на то, что спрашивают по этой теме.',a['faq'])
        ld.append(faq_ld(a['faq']))
    p,n = page(slug=slug, d=2, title=a['title'], desc=a['desc'],
      h1=a['h1'], h1hl=a['hl'], crumb=a['crumb'], hero=a['hero'], heroalt=a['heroalt'],
      points=a['points'], body=body,
      req=request_block(d=2, img='zayavka.webp', alt='Запись в автосервис Дасто',
            h2='Запишитесь в&nbsp;Дасто', service='Блог: %s'%a['slug'], btn='Записаться'),
      faq=faq, ld=ld)
    return n

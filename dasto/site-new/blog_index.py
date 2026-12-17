# -*- coding: utf-8 -*-
from build import page, request_block
from pages import faq_block, faq_ld, crumbs_ld
from blog_index_data import POSTS
import os, json

php_posts = "[\n" + ",\n".join(
  "  ['%s','%s',%s,%s,'%s']"%(d,s,json.dumps(t,ensure_ascii=False),json.dumps(x,ensure_ascii=False),img)
  for d,s,t,x,img in POSTS) + "\n]"

PHP_LIST = """<?php
$posts = %s;
$today = date('Y-m-d');
$live = array_values(array_filter($posts, function($p) use ($today) { return $p[0] <= $today; }));
usort($live, function($a,$b){ return strcmp($b[0],$a[0]); });
$months = ['01'=>'января','02'=>'февраля','03'=>'марта','04'=>'апреля','05'=>'мая','06'=>'июня',
           '07'=>'июля','08'=>'августа','09'=>'сентября','10'=>'октября','11'=>'ноября','12'=>'декабря'];
?>
<ul class="sv-list blog-list">
<?php foreach ($live as $p): 
  $d = explode('-', $p[0]);
  $human = intval($d[2]).' '.$months[$d[1]].' '.$d[0];
?>
  <li><a href="<?php echo $p[1]; ?>/"><b><?php echo htmlspecialchars($p[2], ENT_QUOTES, 'UTF-8'); ?></b>
  <span><?php echo htmlspecialchars($p[3], ENT_QUOTES, 'UTF-8'); ?></span>
  <em><?php echo $human; ?></em></a></li>
<?php endforeach; ?>
</ul>
<?php if (!count($live)): ?><p>Первые материалы появятся совсем скоро.</p><?php endif; ?>""" % php_posts

qa=[
 ("Как часто выходят статьи?","Новый материал появляется каждый день. Пишем о том, с чем к нам чаще всего приезжают."),
 ("Можно ли задать вопрос по теме статьи?","Да, звоните или пишите в Viber: +375 (29) 660-65-60. Отвечаем в рабочее время."),
 ("Вы пишете только про свои услуги?","Нет. Многое из того, о чём мы пишем, можно проверить и сделать самому — так и пишем, без попыток продать лишнее."),
]

body = (
 '<section class="mini-lead"><div class="wrap ml-in"><div class="ml-text">'
 '<b>Разбираем то, с чем чаще всего приезжают</b>'
 '<span>Простым языком, без попыток продать лишнее</span>'
 '</div></div></section>'
 '<section class="sv-proc"><div class="wrap sv-proc-in"><div class="sv-proc-text">'
 '<h2>Статьи</h2>' + PHP_LIST +
 '<p>Нужна помощь с машиной — мы на Подлесной, 81. '
 '<a href="../kontakty/">Контакты и схема проезда</a> · '
 '<a href="../marki/">Ремонт по маркам</a></p>'
 '</div></div></section>'
)

p,n = page(slug='blog', d=1,
  title='Блог автосервиса Дасто — советы по ремонту автомобилей | Минск',
  desc='Понятные разборы: когда делать развал, почему скрипят тормоза, как часто менять масло, что проверить перед техосмотром. Опыт автосервиса в Минске.',
  h1='Блог', h1hl='автосервиса', crumb='Блог', hero='hero-garage.webp',
  heroalt='Автосервис Дасто в Минске',
  points=['Новая статья каждый день','Простым языком, по делу','Опыт сервиса на Подлесной, 81'],
  body=body,
  req=request_block(d=1, img='zayavka.webp', alt='Запись в автосервис Дасто',
        h2='Нужна помощь с&nbsp;машиной?', service='Блог — общая страница', btn='Записаться'),
  faq=faq_block('О блоге','Коротко о том, как это устроено.',qa),
  ld=[crumbs_ld('Блог','https://dasto.by/blog/'), faq_ld(qa)])

# переименовываем в index.php — внутри PHP-код
os.rename(p, os.path.join(os.path.dirname(p),'index.php'))
print('индекс блога: index.php, %d символов'%n)

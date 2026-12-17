# -*- coding: utf-8 -*-
import os, re, json
from marki_data import MARKI
from blog_index_data import POSTS

BK=os.path.expanduser('~/Desktop/Реклама/dasto/site-backup-17-12')
old=open(os.path.join(BK,'sitemap.xml'),encoding='utf-8').read()
TODAY='2026-12-18'

def u(loc, freq, pri, mod=TODAY):
    return ('  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n'
            '    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>\n'%(loc,mod,freq,pri))

add  = u('https://dasto.by/o-kompanii/','monthly','0.8')
add += u('https://dasto.by/kontakty/','monthly','0.8')
add += u('https://dasto.by/marki/','weekly','0.8')
for m in MARKI:
    add += u('https://dasto.by/marki/%s/'%m['slug'],'monthly','0.7')
add += u('https://dasto.by/blog/','daily','0.7')

new = old.rstrip()
assert new.endswith('</urlset>'), 'неожиданный конец sitemap'
new = new[:-len('</urlset>')].rstrip('\n') + '\n' + add + '</urlset>\n'
open('sitemap.xml','w',encoding='utf-8').write(new)
print('sitemap.xml: было %d адресов, стало %d'%(old.count('<loc>'), new.count('<loc>')))

# динамическая карта блога — показывает только вышедшие статьи
php_posts = "[\n" + ",\n".join("  ['%s','%s']"%(d,s) for d,s,_,_,_ in POSTS) + "\n]"
php = """<?php
header('Content-Type: application/xml; charset=UTF-8');
$posts = %s;
$today = date('Y-m-d');
echo '<?xml version="1.0" encoding="UTF-8"?>' . "\\n";
?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<?php foreach ($posts as $p): if ($p[0] > $today) continue; ?>
  <url>
    <loc>https://dasto.by/blog/<?php echo $p[1]; ?>/</loc>
    <lastmod><?php echo $p[0]; ?></lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>
<?php endforeach; ?>
</urlset>
""" % php_posts
open('sitemap-blog.php','w',encoding='utf-8').write(php)
print('sitemap-blog.php: %d статей в расписании'%len(POSTS))

# robots.txt — добавляем вторую карту, остальное не трогаем
rb=open(os.path.join(BK,'robots.txt'),encoding='utf-8').read()
if 'sitemap-blog.php' not in rb:
    rb=rb.rstrip('\n')+'\nSitemap: https://dasto.by/sitemap-blog.php\n'
open('robots.txt','w',encoding='utf-8').write(rb)
print('robots.txt:'); print('   '+rb.replace('\n','\n   ').strip())

<?php
header('Content-Type: application/xml; charset=UTF-8');
$posts = [
  ['2026-12-18','kogda-delat-razval-shozhdenie'],
  ['2026-12-19','mashinu-vedyot-v-storonu'],
  ['2026-12-20','stuk-v-podveske'],
  ['2026-12-21','skripyat-tormoza'],
  ['2026-12-22','kogda-menyat-tormoznye-kolodki'],
  ['2026-12-23','protochka-ili-zamena-diskov'],
  ['2026-12-24','kak-chasto-menyat-maslo'],
  ['2026-12-25','zachem-regulirovat-fary'],
  ['2026-12-26','fary-svetyat-tusklo'],
  ['2026-12-27','kogda-menyat-remen-grm'],
  ['2026-12-28','gorit-check-engine'],
  ['2026-12-29','chto-proverit-pered-tehosmotrom'],
  ['2026-12-30','podgotovka-mashiny-k-zime'],
  ['2026-12-31','mashina-zhryot-maslo'],
  ['2027-01-01','kak-vybrat-avtoservis']
];
$today = date('Y-m-d');
echo '<?xml version="1.0" encoding="UTF-8"?>' . "\n";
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

<?php
// Klientų pasiūlymai: askavi.lt/<vardas>. Kur guli puslapis, parašyta serveryje,
// šalia public_html, faile pasiulymas-<vardas>.txt, todėl saugykloje klientų nėra.
$p = $_GET['p'] ?? '';
$k = dirname(__DIR__) . "/pasiulymas-$p.txt";
$s = preg_match('/^[a-z0-9-]+$/D', $p) && is_readable($k) ? trim(file_get_contents($k)) : '';
$f = preg_match('/^[a-z0-9.-]+$/D', $s) ? dirname(__DIR__, 2) . "/$s/public_html/index.html" : '';
header('X-Robots-Tag: noindex, nofollow, noarchive');
header('Cache-Control: no-cache');
if ($f === '' || !is_readable($f)) {
    http_response_code(404);
    header('Content-Type: text/plain; charset=utf-8');
    exit('Puslapio nėra.');
}
header('Content-Type: text/html; charset=utf-8');
readfile($f);

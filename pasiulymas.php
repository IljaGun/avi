<?php
// Klientų pasiūlymai: askavi.lt/<vardas>. Kur guli puslapis, parašyta serveryje,
// šalia public_html, faile pasiulymas-<vardas>.txt, todėl saugykloje klientų nėra.
// 1 eilutė – svetainės aplankas. 2 eilutė (nebūtina) – vartotojas:slaptažodžio maiša
// (password_hash), tada puslapis atidaromas tik su slaptažodžiu.
$p = $_GET['p'] ?? '';
$k = dirname(__DIR__) . "/pasiulymas-$p.txt";
[$s, $a] = array_pad(array_map('trim', explode("\n", preg_match('/^[a-z0-9-]+$/D', $p) && is_readable($k) ? trim(file_get_contents($k)) : '', 2)), 2, '');
$f = preg_match('/^[a-z0-9.-]+$/D', $s) ? dirname(__DIR__, 2) . "/$s/public_html/index.html" : '';
header('X-Robots-Tag: noindex, nofollow, noarchive');
header('Cache-Control: private, no-store');
if ($f === '' || !is_readable($f)) {
    http_response_code(404);
    header('Content-Type: text/plain; charset=utf-8');
    exit('Puslapio nėra.');
}
if ($a !== '') {
    [$v, $h] = array_pad(explode(':', $a, 2), 2, '');
    $ok = password_verify($_SERVER['PHP_AUTH_PW'] ?? '', $h);
    if (!$ok || !hash_equals($v, $_SERVER['PHP_AUTH_USER'] ?? '')) {
        http_response_code(401);
        header('WWW-Authenticate: Basic realm="askavi", charset="UTF-8"');
        header('Content-Type: text/plain; charset=utf-8');
        exit('Reikia vartotojo vardo ir slaptažodžio.');
    }
}
header('Content-Type: text/html; charset=utf-8');
readfile($f);

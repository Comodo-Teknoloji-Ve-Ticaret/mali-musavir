<?php
// İletişim formu: mesajı büro e-postasına iletir, sunucuda kayıt tutmaz.
header('Content-Type: application/json; charset=utf-8');
function bitir($kod, $ok) { http_response_code($kod); echo json_encode(array('ok' => $ok)); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') bitir(405, false);
if (!empty($_POST['web'])) bitir(200, true); // otomatik gönderim tuzağı
$al = function ($k, $n) { return isset($_POST[$k]) && is_string($_POST[$k]) ? substr(trim($_POST[$k]), 0, $n) : ''; };
$tek = function ($s) { return trim(preg_replace('/[\r\n\t]+/', ' ', $s)); }; // başlık enjeksiyonunu önler
$ad = $tek($al('ad', 200)); $konu = $tek($al('konu', 300)); $mesaj = $al('mesaj', 10000);
$eposta = filter_var($al('eposta', 200), FILTER_VALIDATE_EMAIL);
if ($ad === '' || $konu === '' || $mesaj === '' || !$eposta || empty($_POST['kvkk'])) bitir(422, false);
$alici = 'info@tanjutas.com.tr';
$baslik = "From: $alici\r\nReply-To: $eposta\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64";
$govde = chunk_split(base64_encode("Ad soyad: $ad\r\nE-posta: $eposta\r\n\r\n$mesaj"));
$ok = mail($alici, '=?UTF-8?B?' . base64_encode('Site: ' . $konu) . '?=', $govde, $baslik);
bitir($ok ? 200 : 500, $ok);

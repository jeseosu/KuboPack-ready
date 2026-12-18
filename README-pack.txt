KuboPack — ресурспак для Kachalka + Charonchik

КАК ПОДКЛЮЧИТЬ К СЕРВЕРУ
1. Заархивируй СОДЕРЖИМОЕ этой папки (pack.mcmeta должен лежать в корне zip),
   или возьми готовый KuboPack-ready.zip.
2. Залей zip туда, где есть прямая ссылка на скачивание
   (например, GitHub → Releases, или mc-packs.net — он сразу даёт ссылку и SHA-1).
3. В server.properties:
     resource-pack=<прямая ссылка на zip>
     resource-pack-sha1=<SHA-1 файла>
     require-resource-pack=true
4. Перезапусти сервер.
5. В config.yml обоих плагинов поставь resourcepack-models: true и сделай /gym reload и /charon reload
   (уже выданные предметы сохранят старый вид — выдай новые).

ЗВУКИ МГЕ: assets/kachalka/sounds/mge/ — brotok.ogg, status1.ogg ... (инструкция там же).

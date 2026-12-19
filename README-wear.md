# KuboWear — одежда BrayDone (Paper 26.2)

Вся одежда описывается в `plugins/KuboWear/config.yml`, код трогать не нужно.

## Команды (op)
- `/wear give <вещь> [игрок]` — выдать
- `/wear list` — список вещей
- `/wear reload` — перечитать конфиг (новые вещи и крафты появятся сразу)

## Новая одежда — 3 шага

### 1. Блок в config.yml
```yaml
clothes:
  hoodie:
    slot: CHEST                 # HEAD / CHEST / LEGS / FEET
    base: LEATHER_CHESTPLATE    # от него защита и прочность
    name: "<red>Худи <bold>BD</bold>"
    lore:
      - "<red>BrayDone"
    fallback-color: "#202020"   # цвет без ресурспака
    recipe:
      shape: ["W W", "WRW", "WWW"]
      keys: {W: BLACK_WOOL, R: RED_DYE}
    warmth: 3.0                 # для плагина Klimat: + греет, - холодит
```
Бесформенный крафт: `recipe: { shapeless: [LEATHER_BOOTS, WHITE_DYE] }`.

### 2. Текстуры в ресурспак
```
python3 tools/new_clothes.py KuboPack hoodie CHEST
```
Скрипт создаст все json и две картинки-заготовки (иконку 16×16 и развёртку с подписанными зонами).
Перерисуй их. Развёртка — 512×256 (высокое разрешение); можно и 64×32.

**Важно:** левая рука и левая нога рисуются зеркально, поэтому буквы и логотипы ставь на тело или голову.

Проще всего — скинь Claude описание вещи, он нарисует текстуры сам.

### 3. Обновить пак на сервере
Пересобери zip пака, залей, обнови `resource-pack` и `resource-pack-sha1` в server.properties, затем `/wear reload`.

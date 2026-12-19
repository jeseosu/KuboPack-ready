# KuboPack

Ресурспак и плагины для сервера (Paper 26.2).

- `pack.mcmeta` + `assets/` — ресурспак (текстуры качалки и чарончика, звуки МГЕ статусов).
  Готовый zip — `KuboPack-v6.zip` в корне репозитория.
- `plugins/` — джары плагинов: Kubobryanka, Charonchik, Kachalka, FoodHyperfocus, KuboWear, Peregruz. Кидать в `plugins/` сервера.

## server.properties
```
resource-pack=https://raw.githubusercontent.com/jeseosu/KuboPack-ready/main/KuboPack-v6.zip
resource-pack-sha1=7f65a2ac0eedff68161b4947dac2672cf399f067
require-resource-pack=https://raw.githubusercontent.com/jeseosu/KuboPack-ready/main/KuboPack-v6.zip
```

## Крафты

![Крафты](crafts.png)

## Одежда BrayDone

Как добавлять новые вещи — `README-wear.md`, скрипт-заготовка — `tools/new_clothes.py`.

## Перегруз и рюкзаки

См. `README-peregruz.md`.

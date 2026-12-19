# KuboPack

Ресурспак и плагины для сервера (Paper 26.2).

- `pack.mcmeta` + `assets/` — ресурспак (текстуры качалки и чарончика, звуки МГЕ статусов).
  Готовый zip — `KuboPack-v7.zip` в корне репозитория.
- `plugins/` — джары плагинов: Kubobryanka, Charonchik, Kachalka, FoodHyperfocus, KuboWear, Peregruz, Travma. Кидать в `plugins/` сервера.

## server.properties
```
resource-pack=https://raw.githubusercontent.com/jeseosu/KuboPack-ready/main/KuboPack-v7.zip
resource-pack-sha1=541fddcf96fb3fef53d3456d4412dc9a80032c79
require-resource-pack=https://raw.githubusercontent.com/jeseosu/KuboPack-ready/main/KuboPack-v7.zip
```

## Крафты

![Крафты](crafts.png)

## Одежда BrayDone

Как добавлять новые вещи — `README-wear.md`, скрипт-заготовка — `tools/new_clothes.py`.

## Перегруз и рюкзаки

См. `README-peregruz.md`.

## Травмы и лечение

См. `README-travma.md`, крафты — `crafts-travma.png`.

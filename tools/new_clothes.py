#!/usr/bin/env python3
"""
Заготовка новой вещи для ресурспака KuboPack.

    python3 new_clothes.py <папка_пака> <id> <slot>

  slot: HEAD | CHEST | LEGS | FEET
  пример: python3 new_clothes.py KuboPack hoodie CHEST

Создаёт:
  assets/kubo/equipment/<id>.json                       — как вещь рисуется на игроке
  assets/kubo/items/<id>.json + models/item/<id>.json   — иконка в инвентаре
  assets/kubo/textures/item/<id>.png                    — иконка 16x16 (заглушка, перерисуй)
  assets/kubo/textures/entity/equipment/<слой>/<id>.png — текстура на игроке (шаблон с подписанными зонами)
Нужен Pillow:  pip install pillow
"""
import json, os, sys
from PIL import Image, ImageDraw

if len(sys.argv) != 4:
    print(__doc__); sys.exit(1)
pack, cid, slot = sys.argv[1], sys.argv[2].lower(), sys.argv[3].upper()
layer = "humanoid_leggings" if slot == "LEGS" else "humanoid"
K = 8  # 8 = текстура 512x256 (высокое разрешение); 1 = ванильные 64x32
A = os.path.join(pack, "assets", "kubo")
for sub in ("equipment", "items", "models/item", "textures/item", f"textures/entity/equipment/{layer}"):
    os.makedirs(os.path.join(A, sub), exist_ok=True)

json.dump({"layers": {layer: [{"texture": f"kubo:{cid}"}]}}, open(f"{A}/equipment/{cid}.json", "w"), indent=2)
json.dump({"model": {"type": "minecraft:model", "model": f"kubo:item/{cid}"}}, open(f"{A}/items/{cid}.json", "w"), indent=2)
json.dump({"parent": "minecraft:item/generated", "textures": {"layer0": f"kubo:item/{cid}"}},
          open(f"{A}/models/item/{cid}.json", "w"), indent=2)

icon = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
ImageDraw.Draw(icon).rectangle([3, 3, 12, 12], fill=(200, 40, 50, 255), outline=(20, 20, 26, 255))
icon.save(f"{A}/textures/item/{cid}.png")

# Шаблон развёртки: зоны подписаны, рисуй поверх
im = Image.new("RGBA", (64 * K, 32 * K), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
zones = {
    "HEAD":  [("верх", 8, 0, 16, 8), ("низ", 16, 0, 24, 8), ("право", 0, 8, 8, 16), ("лицо", 8, 8, 16, 16), ("лево", 16, 8, 24, 16), ("зад", 24, 8, 32, 16)],
    "CHEST": [("тело перед", 20, 20, 28, 32), ("тело зад", 32, 20, 40, 32), ("бок", 16, 20, 20, 32), ("бок", 28, 20, 32, 32),
              ("рука перед", 44, 20, 48, 32), ("рука зад", 52, 20, 56, 32), ("рука нар.", 40, 20, 44, 32), ("рука внутр.", 48, 20, 52, 32)],
    "LEGS":  [("пояс перед", 20, 27, 28, 32), ("пояс зад", 32, 27, 40, 32), ("нога нар.", 0, 20, 4, 32), ("нога перед", 4, 20, 8, 32),
              ("нога внутр.", 8, 20, 12, 32), ("нога зад", 12, 20, 16, 32)],
    "FEET":  [("ступня нар.", 0, 26, 4, 32), ("ступня перед", 4, 26, 8, 32), ("ступня внутр.", 8, 26, 12, 32), ("ступня зад", 12, 26, 16, 32)],
}[slot]
for i, (name, x0, y0, x1, y1) in enumerate(zones):
    col = [(200, 60, 60, 110), (60, 140, 200, 110), (80, 180, 90, 110), (200, 160, 60, 110)][i % 4]
    d.rectangle([x0 * K, y0 * K, x1 * K - 1, y1 * K - 1], fill=col, outline=(255, 255, 255, 200))
    d.text((x0 * K + 3, y0 * K + 3), name, fill=(255, 255, 255, 255))
im.save(f"{A}/textures/entity/equipment/{layer}/{cid}.png")
print(f"Готово: {cid} ({slot}). Перерисуй две png, добавь блок '{cid}' в config.yml плагина и пересобери zip пака.")
print("Помни: левая рука и левая нога рисуются зеркально — буквы и логотипы ставь на тело/голову.")

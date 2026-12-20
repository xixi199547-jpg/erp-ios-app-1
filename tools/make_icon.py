#!/usr/bin/env python3
"""生成 1024x1024 的 iOS 应用图标（蓝底 ERP）。"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 1024
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "ERPSystem", "Assets.xcassets", "AppIcon.appiconset", "AppIcon-1024.png")

img = Image.new("RGB", (S, S), (9, 88, 217))
d = ImageDraw.Draw(img)
top = (37, 118, 255)
bot = (9, 88, 217)
for y in range(S):
    t = y / (S - 1)
    c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
    d.line([(0, y), (S, y)], fill=c)

font_candidates = [
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/System/Library/Fonts/Helvetica.ttc",
    "C:/Windows/Fonts/arialbd.ttf",
]
font_path = next((p for p in font_candidates if os.path.exists(p)), None)
if font_path:
    font = ImageFont.truetype(font_path, 420)
else:
    font = ImageFont.load_default()

text = "ERP"
bbox = d.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
x = (S - tw) // 2 - bbox[0]
y = (S - th) // 2 - bbox[1] - 40
d.text((x, y), text, font=font, fill=(255, 255, 255))

bar_w, bar_h = 300, 26
bx = (S - bar_w) // 2
by = y + th + 100
d.rounded_rectangle([bx, by, bx + bar_w, by + bar_h], radius=13, fill=(235, 243, 255))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT)
print("icon saved:", OUT, os.path.getsize(OUT))

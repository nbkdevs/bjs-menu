#!/usr/bin/env python3
"""Chocolate Chunk static Firefox theme: dark cocoa frame, cookie-dough toolbar, chunk header art."""
import json, os, random, zipfile
from PIL import Image, ImageDraw, ImageFilter
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = os.path.join(R, 'themes/firefox-chocolate-chunk'); os.makedirs(out + '/images', exist_ok=True)
W, H = 1920, 200
img = Image.new('RGB', (W, H), (43, 29, 20))
d = ImageDraw.Draw(img)
for x in range(W):  # cocoa -> warm cookie gradient toward the right
    t = max(0, (x - 0.35 * W) / (0.65 * W))
    c = tuple(round(a + (b - a) * t) for a, b in zip((43, 29, 20), (120, 72, 38)))
    d.line([(x, 0), (x, H)], fill=c)
rnd = random.Random(7)
layer = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
for _ in range(170):
    x = rnd.uniform(0.38 * W, W); y = rnd.uniform(-10, H + 10); s = rnd.uniform(7, 22)
    pts = [(x + s * rnd.uniform(.6, 1) * dx, y + s * rnd.uniform(.6, 1) * dy) for dx, dy in [(-1, -.6), (.2, -1), (1, -.3), (.8, .8), (-.4, 1), (-1, .3)]]
    ld.polygon(pts, fill=(rnd.randint(28, 48), rnd.randint(16, 26), rnd.randint(10, 16), 235))
    ld.line(pts[:3], fill=(150, 98, 60, 120), width=2)
for _ in range(900):  # crumbs
    x = rnd.uniform(0.3 * W, W); y = rnd.uniform(0, H); r = rnd.uniform(.8, 2.2)
    ld.ellipse([x - r, y - r, x + r, y + r], fill=(214, 168, 112, rnd.randint(40, 120)))
layer = layer.filter(ImageFilter.GaussianBlur(.6))
img = Image.alpha_composite(img.convert('RGBA'), layer).convert('RGB')
img.save(out + '/images/header.png', optimize=True)
rgb = lambda c: 'rgb(%d, %d, %d)' % c
m = {
  "manifest_version": 2, "name": "Chocolate Chunk", "version": "1.0.0",
  "description": "A warm dark theme: cocoa frame, cookie-dough tabs and a chocolate-chunk header.",
  "browser_specific_settings": {"gecko": {"id": "chocolate-chunk@nbkdevs", "strict_min_version": "109.0", "data_collection_permissions": {"required": ["none"]}}},
  "theme": {"images": {"theme_frame": "images/header.png"},
    "colors": {"frame": rgb((43, 29, 20)), "frame_inactive": rgb((52, 37, 27)), "tab_background_text": rgb((236, 214, 186)),
      "tab_text": rgb((43, 29, 20)), "tab_selected": rgb((233, 205, 164)), "tab_line": rgb((163, 48, 31)), "tab_loading": rgb((163, 48, 31)),
      "toolbar": rgb((233, 205, 164)), "toolbar_text": rgb((43, 29, 20)), "icons": rgb((74, 46, 28)), "bookmark_text": rgb((60, 38, 24)),
      "toolbar_field": rgb((250, 240, 225)), "toolbar_field_text": rgb((43, 29, 20)), "toolbar_field_border": rgb((190, 150, 105)),
      "toolbar_field_focus": rgb((255, 250, 242)), "toolbar_field_text_focus": rgb((43, 29, 20)), "toolbar_field_border_focus": rgb((163, 48, 31)),
      "popup": rgb((250, 240, 225)), "popup_text": rgb((43, 29, 20)), "ntp_background": rgb((43, 29, 20)), "ntp_text": rgb((236, 214, 186)),
      "sidebar": rgb((250, 240, 225)), "sidebar_text": rgb((43, 29, 20))}}}
json.dump(m, open(out + '/manifest.json', 'w'), indent=2)
os.makedirs(os.path.join(R, 'themes/release'), exist_ok=True)
z = os.path.join(R, 'themes/release/chocolate-chunk-firefox-1.0.0.zip')
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as f:
    f.write(out + '/manifest.json', 'manifest.json'); f.write(out + '/images/header.png', 'images/header.png')
# preview mock (toolbar strip) for the kit
pv = Image.new('RGB', (1280, 200), (233, 205, 164)); pv.paste(img.crop((W - 1280, 0, W, 120)), (0, 0))
pd = ImageDraw.Draw(pv); pd.rounded_rectangle([12, 82, 260, 120], 8, fill=(233, 205, 164)); pd.rounded_rectangle([180, 140, 1100, 180], 18, fill=(250, 240, 225), outline=(190, 150, 105))
pv.save(os.path.join(R, 'themes/release/chocolate-chunk-preview-1280x200.png'))
print('theme ok', z)

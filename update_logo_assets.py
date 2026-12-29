"""update_logo_assets.py - crop TEC hexagon icon, favicon, OG banner and wire into templates."""
from pathlib import Path
import re
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
IMG = ROOT / 'static' / 'img'
IMG.mkdir(parents=True, exist_ok=True)

print(f"Project root: {ROOT}\n")

# ── 1. Find source image ──
candidates = [
    IMG / 'tec-logo.jpg',
    IMG / 'tec-logo.png',
    IMG / 'tec-logo.png.jpeg',
    ROOT / 'tec-logo.jpg',
    ROOT / 'tec-logo.png',
    ROOT / 'tec-logo.png.jpeg',
]
src = next((p for p in candidates if p.exists()), None)
if not src:
    print("ERROR: Save the logo as static\\img\\tec-logo.jpg first.")
    sys.exit(0)

print(f"Source image: {src}")

im = Image.open(src)
if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
    bg = Image.new('RGB', im.size, (7, 13, 24))
    if im.mode != 'RGBA':
        im = im.convert('RGBA')
    bg.paste(im, mask=im.split()[-1])
    im = bg
else:
    im = im.convert('RGB')

w, h = im.size
print(f"Original size: {w}x{h}")

# ── 2. Full square 1024x1024 (GBP / About / fallback) ──
side = min(w, h)
left = (w - side) // 2
top = (h - side) // 2
full = im.crop((left, top, left + side, top + side)).resize((1024, 1024), Image.Resampling.LANCZOS)
full.save(IMG / 'tec-logo.jpg', 'JPEG', quality=92, optimize=True)
print("OK: wrote static/img/tec-logo.jpg (1024x1024)")

# ── 3. Cropped hexagon icon 256x256 (header/footer/admin) ──
side_i = int(min(w, h) * 0.60)
cx, cy = w // 2, int(h * 0.35)
l_i = max(0, cx - side_i // 2)
t_i = max(0, cy - side_i // 2)
r_i = min(w, l_i + side_i)
b_i = min(h, t_i + side_i)
icon = im.crop((l_i, t_i, r_i, b_i)).resize((256, 256), Image.Resampling.LANCZOS)
icon.save(IMG / 'tec-logo-icon.png', 'PNG', optimize=True)
print("OK: wrote static/img/tec-logo-icon.png (256x256 hexagon crop)")

# ── 4. Favicon png + ico ──
fav = icon.resize((64, 64), Image.Resampling.LANCZOS)
fav.save(IMG / 'favicon.png', 'PNG', optimize=True)
fav.save(IMG / 'favicon.ico', format='ICO', sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
print("OK: wrote static/img/favicon.png + favicon.ico")

# ── 5. OG image 1200x630 for link previews ──
og = Image.new('RGB', (1200, 630), (7, 13, 24))
logo_og = full.resize((420, 420), Image.Resampling.LANCZOS)
og.paste(logo_og, (80, 105))

def load_font(names, size):
    for name in names:
        p = Path(r'C:\Windows\Fonts') / name
        if p.exists():
            try:
                return ImageFont.truetype(str(p), size)
            except Exception:
                pass
    return ImageFont.load_default()

f_title = load_font(['segoeuib.ttf', 'arialbd.ttf'], 58)
f_sub = load_font(['segoeui.ttf', 'arial.ttf'], 28)
f_small = load_font(['segoeui.ttf', 'arial.ttf'], 24)

draw = ImageDraw.Draw(og)
draw.text((560, 190), "TechErrorClear", font=f_title, fill=(255, 255, 255))
draw.text((562, 270), "Project Center & Software Studio", font=f_sub, fill=(56, 189, 248))
draw.text((562, 320), "Mini Projects  -  Full Projects  -  Web Apps  -  Mobile Apps", font=f_small, fill=(148, 163, 184))
draw.text((562, 362), "Pondicherry  -  Villianur  -  Chennai", font=f_small, fill=(148, 163, 184))
draw.text((562, 418), "techerrorclear.com", font=f_small, fill=(125, 211, 252))
og.save(IMG / 'og-image.jpg', 'JPEG', quality=92, optimize=True)
print("OK: wrote static/img/og-image.jpg (1200x630)")

# ── 6. Update base.html ──
base_p = ROOT / 'templates' / 'business' / 'base.html'
base = base_p.read_text(encoding='utf-8')

# 6a. favicon links after </title>
base = re.sub(r'\s*<link rel="icon"[^>]*>', '', base)
fav_links = (
    '\n    <link rel="icon" type="image/png" href="{% static \'img/favicon.png\' %}">'
    '\n    <link rel="alternate icon" type="image/x-icon" href="{% static \'img/favicon.ico\' %}">'
)
if '{% static \'img/favicon.png\' %}' not in base:
    base = base.replace('</title>', '</title>' + fav_links, 1)
    print("OK: added favicon links to base.html")

# 6b. Replace brand if/else logo blocks with direct static icon
brand_img = '<img class="brand-logo-mark" src="{% static \'img/tec-logo-icon.png\' %}" alt="{{ profile.name }} logo">'
base_new = re.sub(
    r'\{%\s*if profile\.logo\s*%\}.*?\{%\s*else\s*%\}\s*<img[^>]*brand-logo-mark[^>]*>.*?\{%\s*endif\s*%\}',
    brand_img,
    base,
    flags=re.DOTALL
)
if base_new != base:
    base = base_new
    print("OK: replaced brand logo blocks with tec-logo-icon.png")
else:
    base = base.replace('src="{% static \'img/tec-logo.jpg\' %}"',
                        'src="{% static \'img/tec-logo-icon.png\' %}"')

# 6c. OG / Twitter image -> og-image.jpg
base = re.sub(
    r'(<meta property="og:image" content=")[^"]*(")',
    r'\1https://techerrorclear.com/static/img/og-image.jpg\2',
    base
)
base = re.sub(
    r'(<meta name="twitter:image" content=")[^"]*(")',
    r'\1https://techerrorclear.com/static/img/og-image.jpg\2',
    base
)
base = base.replace('img/logo.svg', 'img/tec-logo.jpg')
base_p.write_text(base, encoding='utf-8')
print("OK: updated OG/Twitter images in base.html")

# ── 7. Admin templates -> use icon + favicon ──
for ap in [ROOT / 'templates' / 'admin' / 'login.html',
           ROOT / 'templates' / 'admin' / 'base_site.html']:
    if ap.exists():
        t = ap.read_text(encoding='utf-8')
        t = t.replace('tec-logo.jpg', 'tec-logo-icon.png')
        t = t.replace('favicon.svg', 'favicon.png')
        ap.write_text(t, encoding='utf-8')
        print(f"OK: updated {ap.relative_to(ROOT)}")

# ── 8. Any remaining logo.svg refs in templates ──
for tp in (ROOT / 'templates').rglob('*.html'):
    t = tp.read_text(encoding='utf-8', errors='ignore')
    if 'img/logo.svg' in t:
        t = t.replace('img/logo.svg', 'img/tec-logo.jpg')
        tp.write_text(t, encoding='utf-8')
        print(f"OK: replaced logo.svg in {tp.relative_to(ROOT)}")

# ── 9. Verify ──
print("\n=== VERIFY ===")
for f in ['tec-logo.jpg', 'tec-logo-icon.png', 'favicon.png', 'favicon.ico', 'og-image.jpg']:
    p = IMG / f
    print(f"{f:20} exists={p.exists()}  size={p.stat().st_size if p.exists() else 0}")

b2 = base_p.read_text(encoding='utf-8')
print("base: tec-logo-icon refs  :", b2.count('tec-logo-icon.png'))
print("base: favicon.png refs    :", b2.count('favicon.png'))
print("base: favicon.ico refs    :", b2.count('favicon.ico'))
print("base: og-image refs       :", b2.count('og-image.jpg'))
print("base: old tec-logo.jpg    :", b2.count("img/tec-logo.jpg' %"))
print("\n=== DONE ===")
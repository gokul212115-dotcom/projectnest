from pathlib import Path
from PIL import Image

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
IMG = ROOT / 'static' / 'img'

# Create apple touch icon + manifest icons from favicon/icon
icon = Image.open(IMG / 'tec-logo-icon.png').convert('RGBA')
bg = Image.new('RGB', icon.size, (7, 13, 24))
bg.paste(icon, mask=icon.split()[-1])
base_icon = bg

base_icon.resize((180, 180), Image.Resampling.LANCZOS).save(IMG / 'apple-touch-icon.png')
base_icon.resize((192, 192), Image.Resampling.LANCZOS).save(IMG / 'icon-192.png')
base_icon.resize((512, 512), Image.Resampling.LANCZOS).save(IMG / 'icon-512.png')

manifest = '''{
  "name": "TechErrorClear",
  "short_name": "TEC",
  "description": "Project Center & Software Development Studio in Pondicherry",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#0a1322",
  "theme_color": "#38bdf8",
  "icons": [
    {"src": "/static/img/icon-192.png", "sizes": "192x192", "type": "image/png"},
    {"src": "/static/img/icon-512.png", "sizes": "512x512", "type": "image/png"}
  ]
}
'''
(ROOT / 'static' / 'site.webmanifest').write_text(manifest, encoding='utf-8')

# Add views for root favicon / apple-touch-icon / manifest
views_p = ROOT / 'business' / 'views.py'
v = views_p.read_text(encoding='utf-8')
if 'def favicon_ico' not in v:
    v += '''

from django.http import FileResponse
from django.conf import settings as dj_settings

def favicon_ico(request):
    path = dj_settings.BASE_DIR / 'static' / 'img' / 'favicon.ico'
    return FileResponse(open(path, 'rb'), content_type='image/x-icon')

def apple_touch_icon(request):
    path = dj_settings.BASE_DIR / 'static' / 'img' / 'apple-touch-icon.png'
    return FileResponse(open(path, 'rb'), content_type='image/png')

def webmanifest(request):
    path = dj_settings.BASE_DIR / 'static' / 'site.webmanifest'
    return FileResponse(open(path, 'rb'), content_type='application/manifest+json')
'''
    views_p.write_text(v, encoding='utf-8')

urls_p = ROOT / 'business' / 'urls.py'
u = urls_p.read_text(encoding='utf-8')
if "name='favicon_ico'" not in u:
    u = u.replace(
        "urlpatterns = [",
        "urlpatterns = [\n"
        "    path('favicon.ico', views.favicon_ico, name='favicon_ico'),\n"
        "    path('apple-touch-icon.png', views.apple_touch_icon, name='apple_touch_icon'),\n"
        "    path('site.webmanifest', views.webmanifest, name='webmanifest'),"
    )
    urls_p.write_text(u, encoding='utf-8')

# Add apple-touch-icon + manifest links in base.html
base_p = ROOT / 'templates' / 'business' / 'base.html'
b = base_p.read_text(encoding='utf-8')
if 'apple-touch-icon.png' not in b:
    b = b.replace('</title>', '</title>\n    <link rel="apple-touch-icon" href="/static/img/apple-touch-icon.png">\n    <link rel="manifest" href="/site.webmanifest">\n    <meta name="theme-color" content="#0a1322">', 1)
    base_p.write_text(b, encoding='utf-8')
print("OK: app icons + manifest + root routes created")
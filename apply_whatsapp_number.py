"""apply_whatsapp_number.py - point all wa.me links at 919342436256 (env-overridable)."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

WA_DEFAULT = '919342436256'

# ─────────────────────────────────────────────────────────────────────
# 1. settings.py — WHATSAPP_NUMBER (env var override on Render)
# ─────────────────────────────────────────────────────────────────────
settings_path = ROOT / 'config' / 'settings.py'
s = settings_path.read_text(encoding='utf-8')

if 'WHATSAPP_NUMBER' not in s:
    s = s.rstrip() + '''

# ── WhatsApp number for wa.me links (digits only, country code first, no +) ──
# Override on Render with env var WHATSAPP_NUMBER
WHATSAPP_NUMBER = os.environ.get('WHATSAPP_NUMBER', '919342436256')
'''
    settings_path.write_text(s, encoding='utf-8')
    print("OK: added WHATSAPP_NUMBER to config/settings.py")
else:
    print("OK: WHATSAPP_NUMBER already present in settings.py")

# ─────────────────────────────────────────────────────────────────────
# 2. context_processors.py — expose to all templates
# ─────────────────────────────────────────────────────────────────────
cp_path = ROOT / 'business' / 'context_processors.py'
cp = cp_path.read_text(encoding='utf-8')

if 'from django.conf import settings' not in cp:
    cp = cp.replace(
        'from .models import BusinessProfile',
        'from django.conf import settings\nfrom .models import BusinessProfile',
        1
    )

if 'WHATSAPP_NUMBER' not in cp:
    if "return {'profile': profile}" in cp:
        cp = cp.replace(
            "return {'profile': profile}",
            "return {\n        'profile': profile,\n        'WHATSAPP_NUMBER': getattr(settings, 'WHATSAPP_NUMBER', '919342436256'),\n    }",
            1
        )
        cp_path.write_text(cp, encoding='utf-8')
        print("OK: exposed WHATSAPP_NUMBER in business_profile context")
    else:
        print("! could not find business_profile return statement — patch manually")
else:
    print("OK: WHATSAPP_NUMBER already in context processor")

# ─────────────────────────────────────────────────────────────────────
# 3. base.html — wa-float button
# ─────────────────────────────────────────────────────────────────────
base_path = ROOT / 'templates' / 'business' / 'base.html'
base = base_path.read_text(encoding='utf-8')
base_changed = False

if "https://wa.me/{{ profile.phone_href|cut:'+' }}" in base:
    base = base.replace(
        "https://wa.me/{{ profile.phone_href|cut:'+' }}",
        "https://wa.me/{{ WHATSAPP_NUMBER }}"
    )
    base_changed = True
    print("OK: base.html wa-float -> WHATSAPP_NUMBER")

if 'wa-float' in base and '{% if profile.phone_href %}' in base:
    base = base.replace(
        '{% if profile.phone_href %}\n    <a class="wa-float"',
        '{% if WHATSAPP_NUMBER %}\n    <a class="wa-float"',
        1
    )
    base_changed = True
    print("OK: base.html wa-float condition -> WHATSAPP_NUMBER")

if base_changed:
    base_path.write_text(base, encoding='utf-8')
elif 'https://wa.me/{{ WHATSAPP_NUMBER }}' in base:
    print("OK: base.html already uses WHATSAPP_NUMBER")
else:
    print("! base.html: wa.me link not found — check manually")

# ─────────────────────────────────────────────────────────────────────
# 4. booking.html + contact.html — wa.me links + leftover ProjectNest text
# ─────────────────────────────────────────────────────────────────────
for name in ('booking.html', 'contact.html'):
    p = ROOT / 'templates' / 'business' / name
    if not p.exists():
        print(f"! {name} not found")
        continue
    t = p.read_text(encoding='utf-8')
    ch = False

    if "https://wa.me/{{ profile.phone_href|cut:'+' }}" in t:
        t = t.replace("https://wa.me/{{ profile.phone_href|cut:'+' }}",
                      "https://wa.me/{{ WHATSAPP_NUMBER }}")
        ch = True

    if 'https://wa.me/919500941339' in t:
        t = t.replace('https://wa.me/919500941339', 'https://wa.me/{{ WHATSAPP_NUMBER }}')
        ch = True

    if 'Hi%20ProjectNest' in t:
        t = t.replace('Hi%20ProjectNest', 'Hi%20TechErrorClear')
        ch = True

    if ch:
        p.write_text(t, encoding='utf-8')
        print(f"OK: {name} updated")
    else:
        print(f"OK: {name} unchanged")

# ─────────────────────────────────────────────────────────────────────
# 5. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
s2 = settings_path.read_text(encoding='utf-8')
print("settings: WHATSAPP_NUMBER    :", 'WHATSAPP_NUMBER' in s2)
cp2 = cp_path.read_text(encoding='utf-8')
print("context: WHATSAPP_NUMBER     :", 'WHATSAPP_NUMBER' in cp2)

for name in ('base.html', 'booking.html', 'contact.html'):
    p = ROOT / 'templates' / 'business' / name
    t = p.read_text(encoding='utf-8')
    print(f"{name:14} wa.me links   : {t.count('wa.me')}  | WHATSAPP_NUMBER={t.count('WHATSAPP_NUMBER')}  | 919500941339={t.count('919500941339')}")

print("\n=== DONE ===")
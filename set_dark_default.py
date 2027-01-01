"""set_dark_default.py - make Dark the default theme everywhere (reset old saved choices)."""
from pathlib import Path
import re
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

base_path = ROOT / 'templates' / 'business' / 'base.html'
base = base_path.read_text(encoding='utf-8')
changed = False

# ── 1. <html data-theme="tri"> -> dark ──
new_base, n = re.subn(r'<html\b[^>]*>', '<html lang="en" data-theme="dark">', base, count=1)
if n and new_base != base:
    base = new_base
    changed = True
    print("OK: <html data-theme> -> dark")

# ── 2. Anti-flash script: default tri -> dark + new storage key ──
# Old:
#   var t=localStorage.getItem('tec-theme')||'tri';
#   if(t!=='light'&&t!=='dark'&&t!=='tri')t='tri';
#   document.documentElement.setAttribute('data-theme',t);
#   catch -> 'tri'
old_anti_pat = re.compile(
    r"var t=localStorage\.getItem\('tec-theme'\)\|\|'tri';"
    r"if\(t!=='light'&&t!=='dark'&&t!=='tri'\)t='tri';"
    r"document\.documentElement\.setAttribute\('data-theme',t\);"
    r"\}\s*catch\(e\)\{document\.documentElement\.setAttribute\('data-theme','tri'\);\}"
)

new_anti = (
    "var t=localStorage.getItem('tec-theme')||'dark';"
    "if(t!=='light'&&t!=='dark'&&t!=='tri')t='dark';"
    "document.documentElement.setAttribute('data-theme',t);"
    "}catch(e){document.documentElement.setAttribute('data-theme','dark');}"
)
base, n = old_anti_pat.subn(new_anti, base, count=1)
if n:
    changed = True
    print("OK: anti-flash script default -> dark")
else:
    # More relaxed fallback: replace any 'tri' default in that script
    if "localStorage.getItem('tec-theme')||'tri'" in base:
        base = base.replace(
            "localStorage.getItem('tec-theme')||'tri'",
            "localStorage.getItem('tec-theme')||'dark'"
        )
        base = base.replace(
            "if(t!=='light'&&t!=='dark'&&t!=='tri')t='tri';",
            "if(t!=='light'&&t!=='dark'&&t!=='tri')t='dark';"
        )
        base = base.replace(
            "catch(e){document.documentElement.setAttribute('data-theme','tri');}",
            "catch(e){document.documentElement.setAttribute('data-theme','dark');}"
        )
        changed = True
        print("OK: anti-flash script patched with fallback replaces")
    else:
        print("! anti-flash script pattern not found — check manually")

# ── 3. Switcher JS: current() fallback tri -> dark ──
old = "return modes.indexOf(t) >= 0 ? t : 'tri';"
new = "return modes.indexOf(t) >= 0 ? t : 'dark';"
if old in base:
    base = base.replace(old, new)
    changed = True
    print("OK: current() fallback -> dark")

# ── 4. Switcher JS: apply() fallback tri -> dark ──
old = "if (modes.indexOf(mode) < 0) mode = 'tri';"
new = "if (modes.indexOf(mode) < 0) mode = 'dark';"
if old in base:
    base = base.replace(old, new)
    changed = True
    print("OK: apply() fallback -> dark")

# ── 5. Bump storage key so old 'tri' from localStorage is ignored ──
if "var KEY = 'tec-theme';" in base:
    base = base.replace("var KEY = 'tec-theme';", "var KEY = 'tec-theme-v2';")
    changed = True
    print("OK: storage key -> tec-theme-v2")

# Also bump the anti-flash reader to the new key
base = base.replace(
    "localStorage.getItem('tec-theme')",
    "localStorage.getItem('tec-theme-v2')"
)

# ── 6. tech-bg.js — default mode variable & fallback ──
js_path = ROOT / 'static' / 'js' / 'tech-bg.js'
js = js_path.read_text(encoding='utf-8')

if "var mode = 'tri';" in js:
    js = js.replace("var mode = 'tri';", "var mode = 'dark';", 1)
    print("OK: tech-bg.js default mode -> dark")

old = "var t = document.documentElement.getAttribute('data-theme') || 'tri';"
new = "var t = document.documentElement.getAttribute('data-theme') || 'dark';"
if old in js:
    js = js.replace(old, new, 1)
    print("OK: tech-bg.js updateMode fallback -> dark")

old = "mode = (t === 'light' || t === 'dark' || t === 'tri') ? t : 'tri';"
new = "mode = (t === 'light' || t === 'dark' || t === 'tri') ? t : 'dark';"
if old in js:
    js = js.replace(old, new, 1)
    print("OK: tech-bg.js mode check fallback -> dark")

js_path.write_text(js, encoding='utf-8')

if changed:
    base_path.write_text(base, encoding='utf-8')

# ── 7. Verify ──
print("\n=== VERIFY ===")
b = base_path.read_text(encoding='utf-8')
j = js_path.read_text(encoding='utf-8')

print("base: html data-theme=dark      :", '<html lang="en" data-theme="dark">' in b)
print("base: anti-flash ||'dark'       :", "||'dark'" in b)
print("base: current() fallback dark   :", "return modes.indexOf(t) >= 0 ? t : 'dark';" in b)
print("base: apply() fallback dark     :", "if (modes.indexOf(mode) < 0) mode = 'dark';" in b)
print("base: KEY -> tec-theme-v2       :", "var KEY = 'tec-theme-v2';" in b)
print("base: old 'tec-theme' key gone  :", "getItem('tec-theme')" not in b)
print("js:   default mode = dark       :", "var mode = 'dark';" in j)
print("js:   updateMode fallback dark  :", "|| 'dark'" in j)
print("\n=== DONE ===")
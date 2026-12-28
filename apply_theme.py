"""apply_theme.py - floating light / dark / auto theme switcher for the public site."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ─────────────────────────────────────────────────────────────────────
# 1. CSS — dark tokens (TEC navy/cyan), dark overrides, switcher styles
# ─────────────────────────────────────────────────────────────────────
CSS_BLOCK = r'''

/* ════════════════════════════════════════════════════════════════════
   Theme switcher — light (default) / dark (TEC navy + cyan) / auto
   <html data-theme="light|dark|auto"> is set by the inline script in
   base.html before first paint — no flash.
   ════════════════════════════════════════════════════════════════════ */

html[data-theme="dark"] {
    color-scheme: dark;

    --bg: #0a1322;
    --surface: #101c30;
    --ink: #e6f1ff;
    --ink-soft: #c3d2e5;
    --muted: #8fa3bd;
    --accent: #38bdf8;
    --accent-strong: #7dd3fc;
    --accent-soft: #12233a;
    --border: #1e2f48;
    --dark: #050a14;
    --dark-soft: #070e1a;
    --success: #34d399;
    --danger: #f87171;
    --warning: #fbbf24;

    & .btn-primary { background: var(--accent); color: #04121f; box-shadow: 0 6px 18px rgba(56, 189, 248, .32); }
    & .btn-primary:hover { background: var(--accent-strong); color: #04121f; }
    & .site-header { background: rgba(10, 19, 34, .88); }
    & .chip.is-active { background: var(--accent); border-color: var(--accent); color: #04121f; }
    & .card:hover { border-color: #2a4a6b; }
    & .panel--soft { border-color: #1e3a5c; }
    & .stars-base,
    & .rating-star { color: #2a3a50; }
    & .skip-link { background: var(--accent); color: #04121f; }
    & .step-number { color: #04121f; }
    & .field input:hover,
    & .field select:hover,
    & .field textarea:hover { border-color: #2a4a6b; }
    & .field input:focus,
    & .field select:focus,
    & .field textarea:focus { box-shadow: 0 0 0 3px rgba(56, 189, 248, .22); }
    & .nav-search input:focus,
    & .search-page-form input:focus { box-shadow: 0 0 0 3px rgba(56, 189, 248, .22); }
    & .nav-search input::placeholder,
    & .search-page-form input::placeholder,
    & .field input::placeholder,
    & .field textarea::placeholder { color: #6b7f99; }
    & .message-success { background: #0d2a1c; border-color: #1c4a33; }
    & .message-error { background: #2c1414; border-color: #5a2424; }
    & .message-warning { background: #2a2110; border-color: #5a4620; }
    & .message-info { background: #10243a; border-color: #1e3a5c; }
    & .form-errors { background: #2c1414; border-color: #5a2424; }
    & .hero .eyebrow { color: #7dd3fc; }
    & .theme-switcher button[aria-pressed="true"] { color: #04121f; }
}

@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] {
        color-scheme: dark;

        --bg: #0a1322;
        --surface: #101c30;
        --ink: #e6f1ff;
        --ink-soft: #c3d2e5;
        --muted: #8fa3bd;
        --accent: #38bdf8;
        --accent-strong: #7dd3fc;
        --accent-soft: #12233a;
        --border: #1e2f48;
        --dark: #050a14;
        --dark-soft: #070e1a;
        --success: #34d399;
        --danger: #f87171;
        --warning: #fbbf24;

        & .btn-primary { background: var(--accent); color: #04121f; box-shadow: 0 6px 18px rgba(56, 189, 248, .32); }
        & .btn-primary:hover { background: var(--accent-strong); color: #04121f; }
        & .site-header { background: rgba(10, 19, 34, .88); }
        & .chip.is-active { background: var(--accent); border-color: var(--accent); color: #04121f; }
        & .card:hover { border-color: #2a4a6b; }
        & .panel--soft { border-color: #1e3a5c; }
        & .stars-base,
        & .rating-star { color: #2a3a50; }
        & .skip-link { background: var(--accent); color: #04121f; }
        & .step-number { color: #04121f; }
        & .field input:hover,
        & .field select:hover,
        & .field textarea:hover { border-color: #2a4a6b; }
        & .field input:focus,
        & .field select:focus,
        & .field textarea:focus { box-shadow: 0 0 0 3px rgba(56, 189, 248, .22); }
        & .nav-search input:focus,
        & .search-page-form input:focus { box-shadow: 0 0 0 3px rgba(56, 189, 248, .22); }
        & .nav-search input::placeholder,
        & .search-page-form input::placeholder,
        & .field input::placeholder,
        & .field textarea::placeholder { color: #6b7f99; }
        & .message-success { background: #0d2a1c; border-color: #1c4a33; }
        & .message-error { background: #2c1414; border-color: #5a2424; }
        & .message-warning { background: #2a2110; border-color: #5a4620; }
        & .message-info { background: #10243a; border-color: #1e3a5c; }
        & .form-errors { background: #2c1414; border-color: #5a2424; }
        & .hero .eyebrow { color: #7dd3fc; }
        & .theme-switcher button[aria-pressed="true"] { color: #04121f; }
    }
}

/* Floating theme switcher */
.theme-switcher {
    position: fixed;
    right: 16px;
    bottom: 16px;
    z-index: 60;
    display: flex;
    gap: 4px;
    padding: 4px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 999px;
    box-shadow: 0 10px 28px rgba(0, 0, 0, .18);
}
.theme-switcher button {
    display: grid;
    place-items: center;
    width: 36px;
    height: 36px;
    padding: 0;
    border: 0;
    border-radius: 50%;
    background: transparent;
    color: var(--muted);
    cursor: pointer;
    transition: background-color .2s var(--ease), color .2s var(--ease);
}
.theme-switcher button:hover { color: var(--ink); background: var(--accent-soft); }
.theme-switcher button[aria-pressed="true"] { background: var(--accent); color: #fff; }
.theme-switcher button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.theme-switcher svg { width: 18px; height: 18px; display: block; }

@media (max-width: 480px) {
    .theme-switcher { right: 12px; bottom: 12px; }
    .theme-switcher button { width: 34px; height: 34px; }
}
@media print { .theme-switcher { display: none; } }
'''
css_path = ROOT / 'static' / 'css' / 'style.css'
css = css_path.read_text(encoding='utf-8')

if 'theme-switcher' not in css:
    css = css.rstrip() + CSS_BLOCK
    css_path.write_text(css, encoding='utf-8')
    print("OK: appended theme CSS to static/css/style.css")
else:
    print("OK: theme CSS already present")

# ─────────────────────────────────────────────────────────────────────
# 2. base.html — anti-flash script in head + switcher before </body>
# ─────────────────────────────────────────────────────────────────────
base_path = ROOT / 'templates' / 'business' / 'base.html'
base = base_path.read_text(encoding='utf-8')
changed = False

HEAD_SNIPPET = (
    '    <meta name="color-scheme" content="light dark">\n'
    "    <script>(function(){try{var t=localStorage.getItem('tec-theme')||'auto';"
    "if(t!=='light'&&t!=='dark'&&t!=='auto')t='auto';"
    "document.documentElement.setAttribute('data-theme',t);}"
    "catch(e){document.documentElement.setAttribute('data-theme','auto');}})();</script>\n"
)

if 'tec-theme' not in base:
    if '</head>' in base:
        base = base.replace('</head>', HEAD_SNIPPET + '</head>', 1)
        changed = True
        print("OK: inserted anti-flash script + color-scheme meta in head")
    else:
        print("! </head> not found - head snippet not inserted")
else:
    print("OK: anti-flash script already present")

BODY_SNIPPET = r'''    <div class="theme-switcher" role="group" aria-label="Theme">
        <button type="button" data-theme-set="light" aria-label="Light theme" title="Light">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>
        </button>
        <button type="button" data-theme-set="dark" aria-label="Dark theme" title="Dark">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        </button>
        <button type="button" data-theme-set="auto" aria-label="Auto theme (follow system)" title="Auto">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor" stroke="none"/></svg>
        </button>
    </div>
    <script>
    (function () {
      var root = document.documentElement;
      var KEY = 'tec-theme';
      var modes = ['light', 'dark', 'auto'];
      var btns = document.querySelectorAll('.theme-switcher [data-theme-set]');
      if (!btns.length) return;

      function current() {
        var t = root.getAttribute('data-theme');
        return modes.indexOf(t) >= 0 ? t : 'auto';
      }
      function paint(mode) {
        for (var i = 0; i < btns.length; i++) {
          var m = btns[i].getAttribute('data-theme-set');
          btns[i].setAttribute('aria-pressed', m === mode ? 'true' : 'false');
        }
      }
      function apply(mode) {
        if (modes.indexOf(mode) < 0) mode = 'auto';
        root.setAttribute('data-theme', mode);
        try { localStorage.setItem(KEY, mode); } catch (e) {}
        paint(mode);
      }

      paint(current());
      for (var i = 0; i < btns.length; i++) {
        btns[i].addEventListener('click', function () {
          apply(this.getAttribute('data-theme-set'));
        });
      }
    })();
    </script>
'''

if 'theme-switcher' not in base:
    if '</body>' in base:
        base = base.replace('</body>', BODY_SNIPPET + '</body>', 1)
        changed = True
        print("OK: inserted theme switcher + toggle JS before </body>")
    else:
        print("! </body> not found - switcher not inserted")
else:
    print("OK: theme switcher already present")

if changed:
    base_path.write_text(base, encoding='utf-8')

# ─────────────────────────────────────────────────────────────────────
# 3. Verify
# ─────────────────────────────────────────────────────────────────────
print("\n=== VERIFY ===")
css2 = css_path.read_text(encoding='utf-8')
base2 = base_path.read_text(encoding='utf-8')
print("css: dark token block        :", 'html[data-theme="dark"]' in css2)
print("css: auto dark media block   :", 'html[data-theme="auto"]' in css2)
print("css: switcher styles         :", '.theme-switcher' in css2)
print("css: dark accent cyan        :", '#38bdf8' in css2)
print("base: anti-flash script      :", 'tec-theme' in base2)
print("base: color-scheme meta      :", 'name="color-scheme"' in base2)
print("base: switcher html          :", 'class="theme-switcher"' in base2)
print("base: theme buttons (3)      :", base2.count('data-theme-set='))
print("base: toggle JS              :", 'function paint(mode)' in base2)
print("\n=== DONE ===")
"""apply_tech_ui.py - animated background + glass/neon UI overhaul."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(0)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. static/css/tech-ui.css
# ═══════════════════════════════════════════════════════════════════
TECH_CSS = r'''/* ════════════════════════════════════════════════════════════════════
   TechErrorClear — Tech UI v2
   Cool glass + neon palette, animated background, gradient accents.
   Loads after style.css — overrides tokens and layers new visuals.
   ════════════════════════════════════════════════════════════════════ */

/* ── 1. Tokens (light) ─────────────────────────────────────────── */
:root,
html[data-theme="light"] {
    --bg:            #eef4fb;
    --surface:       rgba(255, 255, 255, .62);
    --ink:           #0b1220;
    --ink-soft:      #334155;
    --muted:         #64748b;
    --accent:        #0ea5e9;
    --accent-strong: #0284c7;
    --accent-soft:   rgba(14, 165, 233, .12);
    --border:        rgba(15, 23, 42, .10);
    --dark:          #071225;
    --dark-soft:     #0a1730;
    --success:       #10b981;
    --danger:        #ef4444;
    --warning:       #f59e0b;
    --radius-sm:     10px;
    --radius:        16px;
    --radius-lg:     24px;
    --shadow-sm:     0 1px 2px rgba(11, 18, 32, .05), 0 4px 12px rgba(11, 18, 32, .06);
    --shadow:        0 8px 28px rgba(11, 18, 32, .10), 0 2px 6px rgba(11, 18, 32, .05);
    --shadow-lg:     0 24px 64px rgba(11, 18, 32, .16);
}

/* ── 2. Tokens (dark) ──────────────────────────────────────────── */
html[data-theme="dark"] {
    --bg:            #060c1a;
    --surface:       rgba(12, 24, 44, .60);
    --ink:           #e6f4ff;
    --ink-soft:      #b7cce4;
    --muted:         #7f96b3;
    --accent:        #38bdf8;
    --accent-strong: #7dd3fc;
    --accent-soft:   rgba(56, 189, 248, .14);
    --border:        rgba(56, 189, 248, .18);
    --dark:          #030814;
    --dark-soft:     #050b1a;
    --success:       #34d399;
    --danger:        #f87171;
    --warning:       #fbbf24;
    --shadow-sm:     0 1px 2px rgba(0, 0, 0, .40), 0 4px 12px rgba(0, 0, 0, .35);
    --shadow:        0 8px 28px rgba(0, 0, 0, .45), 0 2px 6px rgba(0, 0, 0, .35);
    --shadow-lg:     0 24px 64px rgba(0, 0, 0, .60);
}

@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] {
        --bg:            #060c1a;
        --surface:       rgba(12, 24, 44, .60);
        --ink:           #e6f4ff;
        --ink-soft:      #b7cce4;
        --muted:         #7f96b3;
        --accent:        #38bdf8;
        --accent-strong: #7dd3fc;
        --accent-soft:   rgba(56, 189, 248, .14);
        --border:        rgba(56, 189, 248, .18);
        --dark:          #030814;
        --dark-soft:     #050b1a;
        --success:       #34d399;
        --danger:        #f87171;
        --warning:       #fbbf24;
        --shadow-sm:     0 1px 2px rgba(0, 0, 0, .40), 0 4px 12px rgba(0, 0, 0, .35);
        --shadow:        0 8px 28px rgba(0, 0, 0, .45), 0 2px 6px rgba(0, 0, 0, .35);
        --shadow-lg:     0 24px 64px rgba(0, 0, 0, .60);
    }
}

/* ── 3. Base ───────────────────────────────────────────────────── */
body {
    background: var(--bg);
    overflow-x: hidden;
    transition: background-color .4s ease;
}
::selection { background: rgba(56, 189, 248, .35); color: var(--ink); }

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(100, 116, 139, .40); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: rgba(56, 189, 248, .55); }

/* ── 4. Animated background layer ──────────────────────────────── */
.tech-bg {
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
    pointer-events: none;
    background: var(--bg);
    transition: background-color .4s ease;
}

.tech-blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(90px);
    opacity: .55;
    will-change: transform;
    transition: opacity .6s ease;
}
html[data-theme="dark"] .tech-blob { opacity: .42; }
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .tech-blob { opacity: .42; }
}

.tech-blob--1 {
    width: 520px; height: 520px;
    top: -12%; left: -12%;
    background: radial-gradient(circle, rgba(56, 189, 248, .75), transparent 70%);
    animation: techBlob1 28s ease-in-out infinite alternate;
}
.tech-blob--2 {
    width: 640px; height: 640px;
    bottom: -18%; right: -18%;
    background: radial-gradient(circle, rgba(99, 102, 241, .65), transparent 70%);
    animation: techBlob2 34s ease-in-out infinite alternate;
}
.tech-blob--3 {
    width: 480px; height: 480px;
    top: 42%; left: 46%;
    background: radial-gradient(circle, rgba(20, 184, 166, .55), transparent 70%);
    animation: techBlob3 30s ease-in-out infinite alternate;
}

@keyframes techBlob1 {
    0%   { transform: translate(0, 0) scale(1); }
    100% { transform: translate(14%, 18%) scale(1.15); }
}
@keyframes techBlob2 {
    0%   { transform: translate(0, 0) scale(1.05); }
    100% { transform: translate(-16%, -12%) scale(1.20); }
}
@keyframes techBlob3 {
    0%   { transform: translate(0, 0) scale(0.95); }
    100% { transform: translate(-10%, 14%) scale(1.12); }
}

.tech-grid {
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(rgba(15, 23, 42, .06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(15, 23, 42, .06) 1px, transparent 1px);
    background-size: 60px 60px;
    -webkit-mask-image: radial-gradient(ellipse at 50% 30%, black 30%, transparent 80%);
    mask-image: radial-gradient(ellipse at 50% 30%, black 30%, transparent 80%);
}
html[data-theme="dark"] .tech-grid {
    background-image:
        linear-gradient(rgba(56, 189, 248, .08) 1px, transparent 1px),
        linear-gradient(90deg, rgba(56, 189, 248, .08) 1px, transparent 1px);
}
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .tech-grid {
        background-image:
            linear-gradient(rgba(56, 189, 248, .08) 1px, transparent 1px),
            linear-gradient(90deg, rgba(56, 189, 248, .08) 1px, transparent 1px);
    }
}

.tech-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
    opacity: .80;
}
html[data-theme="dark"] .tech-canvas { opacity: .60; }
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .tech-canvas { opacity: .60; }
}

@media (max-width: 720px) {
    .tech-blob { filter: blur(60px); }
    .tech-blob--3 { display: none; }
    .tech-canvas { opacity: .55; }
}

@media (prefers-reduced-motion: reduce) {
    .tech-blob { animation: none !important; }
    .tech-canvas { display: none; }
}

/* ── 5. Glass surfaces ─────────────────────────────────────────── */
.card,
.panel,
.form-card,
.estimate-card,
.faq-item,
.step,
.rating-summary {
    background: var(--surface);
    border: 1px solid var(--border);
    backdrop-filter: blur(14px) saturate(140%);
    -webkit-backdrop-filter: blur(14px) saturate(140%);
    box-shadow: var(--shadow-sm);
}

.card {
    transition: transform .35s var(--ease), box-shadow .35s var(--ease), border-color .35s var(--ease);
}
.card:hover {
    transform: translateY(-6px);
    border-color: var(--accent);
    box-shadow: var(--shadow), 0 0 26px rgba(56, 189, 248, .18);
}

.media-placeholder {
    background: linear-gradient(135deg, rgba(56, 189, 248, .20) 0%, rgba(99, 102, 241, .16) 55%, rgba(20, 184, 166, .20) 100%);
    color: var(--accent-strong);
}

/* ── 6. Buttons ────────────────────────────────────────────────── */
.btn-primary {
    background-image: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%);
    background-color: transparent;
    background-size: 170% 170%;
    background-position: 0% 0%;
    color: #fff;
    box-shadow: 0 4px 20px rgba(14, 165, 233, .40);
    transition: background-position .45s var(--ease), box-shadow .3s var(--ease), transform .15s var(--ease);
}
.btn-primary:hover {
    background-image: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%);
    background-color: transparent;
    background-size: 170% 170%;
    background-position: 100% 100%;
    box-shadow: 0 8px 30px rgba(14, 165, 233, .60);
    transform: translateY(-2px);
    color: #fff;
}

.btn-outline {
    background: var(--surface);
    backdrop-filter: blur(10px) saturate(140%);
    -webkit-backdrop-filter: blur(10px) saturate(140%);
    border-color: var(--border);
    color: var(--ink);
}
.btn-outline:hover {
    border-color: var(--accent);
    background: var(--accent-soft);
    color: var(--accent-strong);
    box-shadow: 0 0 20px rgba(56, 189, 248, .18);
}

.btn-ghost {
    background: rgba(255, 255, 255, .08);
    border-color: rgba(255, 255, 255, .35);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
}

/* ── 7. Header ─────────────────────────────────────────────────── */
.site-header {
    background: rgba(238, 244, 251, .72);
    backdrop-filter: blur(18px) saturate(160%);
    -webkit-backdrop-filter: blur(18px) saturate(160%);
    border-bottom: 1px solid var(--border);
}
.site-header.is-scrolled {
    background: rgba(238, 244, 251, .90);
    box-shadow: 0 4px 30px rgba(11, 18, 32, .10);
}
html[data-theme="dark"] .site-header { background: rgba(6, 12, 26, .72); }
html[data-theme="dark"] .site-header.is-scrolled {
    background: rgba(6, 12, 26, .90);
    box-shadow: 0 4px 30px rgba(0, 0, 0, .45);
}
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .site-header { background: rgba(6, 12, 26, .72); }
    html[data-theme="auto"] .site-header.is-scrolled {
        background: rgba(6, 12, 26, .90);
        box-shadow: 0 4px 30px rgba(0, 0, 0, .45);
    }
}

.nav-link:hover,
.nav-link.is-active { color: var(--accent-strong); }
.nav-link::after { background: var(--accent); }

.brand-logo-mark {
    border-radius: 10px;
    box-shadow: 0 0 0 1px rgba(56, 189, 248, .25), 0 4px 14px rgba(56, 189, 248, .30);
}

/* ── 8. Hero ───────────────────────────────────────────────────── */
.hero {
    background: var(--dark);
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 18% 30%, rgba(56, 189, 248, .38), transparent 50%),
        radial-gradient(circle at 82% 70%, rgba(99, 102, 241, .34), transparent 52%),
        radial-gradient(circle at 50% 110%, rgba(20, 184, 166, .28), transparent 60%);
    animation: heroGlow 14s ease-in-out infinite alternate;
    pointer-events: none;
}
@keyframes heroGlow {
    0%   { opacity: .75; transform: scale(1); }
    100% { opacity: 1;   transform: scale(1.10); }
}
.hero-inner { position: relative; z-index: 1; }

.hero-title { color: #ffffff; }
@supports ((-webkit-background-clip: text) or (background-clip: text)) {
    .hero-title {
        background-image: linear-gradient(120deg, #ffffff 0%, #a5e4ff 45%, #ffffff 70%);
        background-size: 220% 100%;
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
        color: transparent;
        animation: heroTitleShift 9s ease-in-out infinite alternate;
    }
    @keyframes heroTitleShift {
        0%   { background-position: 0% 50%; }
        100% { background-position: 100% 50%; }
    }
}

.hero .eyebrow {
    display: inline-block;
    padding: .32rem .9rem;
    border-radius: 999px;
    background: rgba(56, 189, 248, .16);
    border: 1px solid rgba(56, 189, 248, .35);
    color: #7dd3fc;
    font-size: .7rem;
    letter-spacing: .16em;
}

/* ── 9. Page headers & CTA band ────────────────────────────────── */
.page-header {
    background:
        radial-gradient(circle at 25% 20%, rgba(56, 189, 248, .18), transparent 55%),
        radial-gradient(circle at 80% 80%, rgba(99, 102, 241, .14), transparent 55%),
        var(--bg);
    border-bottom: 1px solid var(--border);
}

.cta-band {
    background: linear-gradient(135deg, #071225, #0a1730 50%, #071225);
    position: relative;
    overflow: hidden;
}
.cta-band::before {
    content: "";
    position: absolute;
    inset: 0;
    background: radial-gradient(circle at 30% 50%, rgba(56, 189, 248, .28), transparent 55%);
    animation: ctaPulse 6s ease-in-out infinite alternate;
    pointer-events: none;
}
@keyframes ctaPulse { 0% { opacity: .7; } 100% { opacity: 1; } }
.cta-band .cta-inner { position: relative; z-index: 1; }

/* ── 10. Section alt tint ──────────────────────────────────────── */
.section--alt { background: rgba(255, 255, 255, .28); }
html[data-theme="dark"] .section--alt { background: rgba(12, 24, 44, .35); }
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .section--alt { background: rgba(12, 24, 44, .35); }
}

/* ── 11. Chips, FAQ, steps, stars ──────────────────────────────── */
.chip {
    background: var(--surface);
    border-color: var(--border);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
}
.chip:hover { border-color: var(--accent); color: var(--accent-strong); }
.chip.is-active {
    background: linear-gradient(135deg, #0ea5e9, #2563eb);
    border-color: transparent;
    color: #fff;
    box-shadow: 0 4px 16px rgba(14, 165, 233, .35);
}

.faq-item summary::after { color: var(--accent); }

.step-number {
    background: linear-gradient(135deg, #0ea5e9, #2563eb);
    box-shadow: 0 4px 14px rgba(14, 165, 233, .40);
    color: #fff;
}

.stars-fill { color: #fbbf24; }
.stars-base { color: rgba(100, 116, 139, .30); }
.rating-star { color: rgba(100, 116, 139, .30); }

/* ── 12. Inputs ────────────────────────────────────────────────── */
.field input,
.field select,
.field textarea,
.nav-search input,
.search-page-form input {
    background: rgba(255, 255, 255, .55);
    border-color: var(--border);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
}
html[data-theme="dark"] .field input,
html[data-theme="dark"] .field select,
html[data-theme="dark"] .field textarea,
html[data-theme="dark"] .nav-search input,
html[data-theme="dark"] .search-page-form input {
    background: rgba(12, 24, 44, .55);
}
@media (prefers-color-scheme: dark) {
    html[data-theme="auto"] .field input,
    html[data-theme="auto"] .field select,
    html[data-theme="auto"] .field textarea,
    html[data-theme="auto"] .nav-search input,
    html[data-theme="auto"] .search-page-form input {
        background: rgba(12, 24, 44, .55);
    }
}
.field input:focus,
.field select:focus,
.field textarea:focus,
.nav-search input:focus,
.search-page-form input:focus {
    border-color: var(--accent);
    box-shadow: 0 0 0 3px rgba(14, 165, 233, .20), 0 0 18px rgba(14, 165, 233, .14);
    background: rgba(255, 255, 255, .80);
}

/* ── 13. Footer ────────────────────────────────────────────────── */
.site-footer {
    background: linear-gradient(180deg, #030814, #050b1a);
    border-top: 1px solid rgba(56, 189, 248, .14);
}

/* ── 14. Theme switcher + WhatsApp float glass ─────────────────── */
.theme-switcher {
    background: var(--surface);
    backdrop-filter: blur(16px) saturate(150%);
    -webkit-backdrop-filter: blur(16px) saturate(150%);
    border-color: var(--border);
    box-shadow: 0 10px 30px rgba(0, 0, 0, .22);
}
'''

# ═══════════════════════════════════════════════════════════════════
# 2. static/js/tech-bg.js
# ═══════════════════════════════════════════════════════════════════
TECH_JS = r'''(function () {
    'use strict';
    var canvas = document.querySelector('.tech-canvas');
    if (!canvas) return;
    var prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (prefersReduced) return;

    var ctx = canvas.getContext('2d');
    var w = 0, h = 0, dpr = 1;
    var particles = [];
    var running = true;
    var accent = [56, 189, 248];

    function updateAccent() {
        var theme = document.documentElement.getAttribute('data-theme');
        var dark;
        if (theme === 'dark') dark = true;
        else if (theme === 'light') dark = false;
        else dark = window.matchMedia('(prefers-color-scheme: dark)').matches;
        accent = dark ? [56, 189, 248] : [14, 165, 233];
    }

    function resize() {
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = canvas.clientWidth || window.innerWidth;
        h = canvas.clientHeight || window.innerHeight;
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        var target = w < 768 ? 14 : Math.min(42, Math.round((w * h) / 36000));
        while (particles.length < target) particles.push(spawn());
        particles.length = target;
    }

    function spawn() {
        return {
            x: Math.random() * w,
            y: Math.random() * h,
            vx: (Math.random() - 0.5) * 0.28,
            vy: (Math.random() - 0.5) * 0.28,
            r: 1.1 + Math.random() * 1.7,
            phase: Math.random() * Math.PI * 2
        };
    }

    function draw() {
        if (!running) return;
        ctx.clearRect(0, 0, w, h);
        var maxDist = w < 768 ? 110 : 140;
        var maxD2 = maxDist * maxDist;
        var i, j;

        for (i = 0; i < particles.length; i++) {
            var p = particles[i];
            p.x += p.vx; p.y += p.vy;
            if (p.x < -24) p.x = w + 24;
            else if (p.x > w + 24) p.x = -24;
            if (p.y < -24) p.y = h + 24;
            else if (p.y > h + 24) p.y = -24;
        }

        for (i = 0; i < particles.length; i++) {
            var a = particles[i];
            for (j = i + 1; j < particles.length; j++) {
                var b = particles[j];
                var dx = a.x - b.x, dy = a.y - b.y;
                var d2 = dx * dx + dy * dy;
                if (d2 < maxD2) {
                    var alpha = (1 - Math.sqrt(d2) / maxDist) * 0.35;
                    ctx.strokeStyle = 'rgba(' + accent[0] + ',' + accent[1] + ',' + accent[2] + ',' + alpha + ')';
                    ctx.lineWidth = 0.7;
                    ctx.beginPath();
                    ctx.moveTo(a.x, a.y);
                    ctx.lineTo(b.x, b.y);
                    ctx.stroke();
                }
            }
        }

        for (i = 0; i < particles.length; i++) {
            var pt = particles[i];
            pt.phase += 0.03;
            var pulse = (Math.sin(pt.phase) + 1) / 2;
            var glowR = pt.r * (5 + pulse * 2);
            var grd = ctx.createRadialGradient(pt.x, pt.y, 0, pt.x, pt.y, glowR);
            grd.addColorStop(0, 'rgba(' + accent[0] + ',' + accent[1] + ',' + accent[2] + ',.22)');
            grd.addColorStop(1, 'rgba(' + accent[0] + ',' + accent[1] + ',' + accent[2] + ',0)');
            ctx.fillStyle = grd;
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, glowR, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = 'rgba(' + accent[0] + ',' + accent[1] + ',' + accent[2] + ',' + (0.55 + pulse * 0.35) + ')';
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, pt.r, 0, Math.PI * 2);
            ctx.fill();
        }

        requestAnimationFrame(draw);
    }

    try {
        var obs = new MutationObserver(updateAccent);
        obs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
        if (window.matchMedia) {
            var mq = window.matchMedia('(prefers-color-scheme: dark)');
            if (mq.addEventListener) mq.addEventListener('change', updateAccent);
            else if (mq.addListener) mq.addListener(updateAccent);
        }
    } catch (e) {}

    document.addEventListener('visibilitychange', function () {
        running = !document.hidden;
        if (running) requestAnimationFrame(draw);
    });

    updateAccent();
    resize();
    window.addEventListener('resize', resize);
    requestAnimationFrame(draw);
})();
'''

(ROOT / 'static' / 'css' / 'tech-ui.css').write_text(TECH_CSS, encoding='utf-8')
print("OK: wrote static/css/tech-ui.css")

(ROOT / 'static' / 'js' / 'tech-bg.js').write_text(TECH_JS, encoding='utf-8')
print("OK: wrote static/js/tech-bg.js")

# ═══════════════════════════════════════════════════════════════════
# 3. Patch base.html
# ═══════════════════════════════════════════════════════════════════
base_p = ROOT / 'templates' / 'business' / 'base.html'
base = base_p.read_text(encoding='utf-8')
changed = False

if 'css/tech-ui.css' not in base:
    style_link = '<link rel="stylesheet" href="{% static \'css/style.css\' %}">'
    if style_link in base:
        base = base.replace(
            style_link,
            style_link + '\n    <link rel="stylesheet" href="{% static \'css/tech-ui.css\' %}">',
            1
        )
        changed = True
        print("OK: inserted tech-ui.css link after style.css")
    else:
        print("! style.css link not found — check base.html head")

if 'class="tech-bg"' not in base:
    body_open = '<body>'
    bg_dom = body_open + '''

    <div class="tech-bg" aria-hidden="true">
        <span class="tech-blob tech-blob--1"></span>
        <span class="tech-blob tech-blob--2"></span>
        <span class="tech-blob tech-blob--3"></span>
        <div class="tech-grid"></div>
        <canvas class="tech-canvas"></canvas>
    </div>'''
    if body_open in base:
        base = base.replace(body_open, bg_dom, 1)
        changed = True
        print("OK: inserted tech-bg DOM after <body>")
    else:
        print("! <body> tag not found")

if 'js/tech-bg.js' not in base:
    end_body = '</body>'
    if end_body in base:
        base = base.replace(
            end_body,
            '    <script src="{% static \'js/tech-bg.js\' %}" defer></script>\n' + end_body,
            1
        )
        changed = True
        print("OK: inserted tech-bg.js script before </body>")
    else:
        print("! </body> not found")

if changed:
    base_p.write_text(base, encoding='utf-8')

# ═══════════════════════════════════════════════════════════════════
# 4. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
css_p = ROOT / 'static' / 'css' / 'tech-ui.css'
js_p  = ROOT / 'static' / 'js' / 'tech-bg.js'
b2    = base_p.read_text(encoding='utf-8')

print("tech-ui.css exists    :", css_p.exists())
print("tech-bg.js exists     :", js_p.exists())
print("css: tech-blob keyframes:", 'techBlob1' in TECH_CSS)
print("css: glass card rules :", 'backdrop-filter' in TECH_CSS)
print("css: gradient buttons :", 'linear-gradient(135deg, #0ea5e9' in TECH_CSS)
print("base: tech-ui.css link:", 'css/tech-ui.css' in b2)
print("base: tech-bg DOM     :", 'class="tech-bg"' in b2)
print("base: tech-bg.js script:", 'js/tech-bg.js' in b2)
print("\n=== DONE ===")
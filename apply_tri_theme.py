"""apply_tri_theme.py - replace Auto with Tri-Color (Red + Yellow + Blue) theme + animated bg."""
from pathlib import Path
import re
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. Append Tri-Color theme CSS to static/css/tech-ui.css
# ═══════════════════════════════════════════════════════════════════
TRI_CSS = r'''

/* ════════════════════════════════════════════════════════════════════
   15. TRI-COLOR THEME — Red + Yellow + Blue combined
       Activated by html[data-theme="tri"]
       ════════════════════════════════════════════════════════════════════ */

html[data-theme="tri"] {
    color-scheme: dark;

    --bg:            #0a0614;
    --surface:       rgba(20, 12, 36, .62);
    --ink:           #fff8f0;
    --ink-soft:      #f2e6ff;
    --muted:         #c2b0e0;
    --accent:        #ff2e63;                 /* Red */
    --accent-strong: #ffd60a;                 /* Yellow */
    --accent-soft:   rgba(0, 132, 255, .20);  /* Blue */
    --border:        rgba(255, 255, 255, .16);
    --dark:          #05020c;
    --dark-soft:     #0b0518;
    --success:       #22c55e;
    --danger:        #ff2e63;
    --warning:       #ffd60a;
    --shadow-sm:     0 1px 2px rgba(0, 0, 0, .45), 0 4px 14px rgba(0, 0, 0, .35);
    --shadow:        0 10px 32px rgba(0, 0, 0, .55), 0 0 28px rgba(255, 46, 99, .12);
    --shadow-lg:     0 24px 68px rgba(0, 0, 0, .68);

    & body { background: var(--bg); color: var(--ink); }

    /* ── Animated Tri-Color Background ── */
    & .tech-bg {
        background: radial-gradient(circle at 50% 0%, #140a28 0%, #080412 60%, #04020a 100%);
    }
    & .tech-blob { opacity: .85; filter: blur(85px); }
    & .tech-blob--1 {
        background: radial-gradient(circle, rgba(255, 46, 99, .92) 0%, rgba(255, 46, 99, 0) 70%);
        animation: triBlob1 16s ease-in-out infinite alternate;
    }
    & .tech-blob--2 {
        background: radial-gradient(circle, rgba(0, 132, 255, .90) 0%, rgba(0, 132, 255, 0) 70%);
        animation: triBlob2 20s ease-in-out infinite alternate;
    }
    & .tech-blob--3 {
        background: radial-gradient(circle, rgba(255, 214, 10, .86) 0%, rgba(255, 214, 10, 0) 70%);
        animation: triBlob3 18s ease-in-out infinite alternate;
    }
    & .tech-grid {
        background-image:
            linear-gradient(rgba(255, 255, 255, .05) 1px, transparent 1px),
            linear-gradient(90deg, rgba(255, 255, 255, .05) 1px, transparent 1px);
    }
    & .tech-canvas { opacity: .88; }

    /* ── Header ── */
    & .site-header {
        background: rgba(10, 6, 20, .76);
        border-bottom: 1px solid rgba(255, 255, 255, .12);
        box-shadow: inset 0 -1px 0 rgba(255, 214, 10, .15);
    }
    & .site-header.is-scrolled {
        background: rgba(10, 6, 20, .92);
        box-shadow: 0 4px 30px rgba(0, 0, 0, .55), 0 1px 0 rgba(255, 46, 99, .45);
    }
    & .brand-logo-mark {
        box-shadow: 0 0 0 1.5px rgba(255, 214, 10, .55), 0 0 18px rgba(255, 46, 99, .45), 0 0 32px rgba(0, 132, 255, .35);
    }
    & .nav-link { color: var(--ink-soft); }
    & .nav-link:hover,
    & .nav-link.is-active { color: #ffd60a; }
    & .nav-link::after {
        background: linear-gradient(90deg, #ff2e63, #ffd60a, #0084ff);
    }
    & .nav-search input {
        background: rgba(20, 12, 36, .70);
        border-color: rgba(255, 255, 255, .18);
        color: var(--ink);
    }
    & .nav-search input:focus {
        border-color: #ffd60a;
        box-shadow: 0 0 0 3px rgba(255, 214, 10, .22), 0 0 20px rgba(0, 132, 255, .25);
    }
    & .nav-search button {
        background: rgba(20, 12, 36, .75);
        border-color: rgba(255, 255, 255, .20);
        color: #ffd60a;
    }
    & .nav-search button:hover { border-color: #ff2e63; color: #ff2e63; }

    /* ── Buttons ── */
    & .btn-primary {
        background-image: linear-gradient(135deg, #ff2e63 0%, #ffd60a 48%, #0084ff 100%);
        background-color: transparent;
        background-size: 200% 200%;
        background-position: 0% 50%;
        color: #ffffff;
        text-shadow: 0 1px 2px rgba(0, 0, 0, .40);
        box-shadow: 0 6px 26px rgba(255, 46, 99, .42), 0 0 20px rgba(0, 132, 255, .28);
        transition: background-position .5s var(--ease), box-shadow .3s var(--ease), transform .15s var(--ease);
    }
    & .btn-primary:hover {
        background-image: linear-gradient(135deg, #ff2e63 0%, #ffd60a 48%, #0084ff 100%);
        background-color: transparent;
        background-position: 100% 50%;
        box-shadow: 0 10px 34px rgba(255, 214, 10, .52), 0 0 26px rgba(0, 132, 255, .42);
        color: #ffffff;
        transform: translateY(-2px);
    }
    & .btn-outline {
        background: rgba(20, 12, 36, .65);
        border-color: rgba(255, 255, 255, .22);
        color: #ffd60a;
    }
    & .btn-outline:hover {
        border-color: #ff2e63;
        background: rgba(255, 46, 99, .16);
        color: #ffffff;
        box-shadow: 0 0 22px rgba(255, 46, 99, .35);
    }

    /* ── Hero ── */
    & .hero {
        background: #05020c;
    }
    & .hero::before {
        background:
            radial-gradient(circle at 18% 25%, rgba(255, 46, 99, .52), transparent 48%),
            radial-gradient(circle at 82% 30%, rgba(255, 214, 10, .44), transparent 48%),
            radial-gradient(circle at 50% 88%, rgba(0, 132, 255, .55), transparent 55%);
        animation: triHeroShift 10s ease-in-out infinite alternate;
    }
    & .hero .eyebrow {
        background: rgba(255, 214, 10, .16);
        border-color: rgba(255, 214, 10, .55);
        color: #ffd60a;
    }
    & .hero-title {
        background-image: linear-gradient(110deg, #ff2e63 0%, #ffd60a 35%, #38bdf8 68%, #ff2e63 100%);
        background-size: 240% 100%;
        -webkit-background-clip: text;
        background-clip: text;
        -webkit-text-fill-color: transparent;
        color: transparent;
        animation: triTitleShift 8s ease-in-out infinite alternate;
    }
    & .hero-text { color: #f0e4ff; }
    & .btn-ghost {
        background: rgba(255, 255, 255, .10);
        border-color: rgba(255, 214, 10, .55);
        color: #ffd60a;
    }
    & .btn-ghost:hover {
        background: rgba(255, 214, 10, .20);
        color: #ffffff;
    }

    /* ── Page headers & sections ── */
    & .page-header {
        background:
            radial-gradient(circle at 20% 25%, rgba(255, 46, 99, .26), transparent 52%),
            radial-gradient(circle at 80% 20%, rgba(255, 214, 10, .20), transparent 50%),
            radial-gradient(circle at 50% 95%, rgba(0, 132, 255, .28), transparent 55%),
            var(--bg);
        border-bottom-color: rgba(255, 255, 255, .12);
    }
    & .section--alt { background: rgba(255, 255, 255, .03); }
    & .eyebrow { color: #ffd60a; }
    & .section-title { color: var(--ink); }
    & .section-text { color: var(--muted); }
    & .prose, & .prose p { color: var(--ink-soft); }

    /* ── Glass Cards / Panels / Forms ── */
    & .card,
    & .panel,
    & .form-card,
    & .estimate-card,
    & .faq-item,
    & .step,
    & .rating-summary {
        background: rgba(18, 10, 34, .66);
        border-color: rgba(255, 255, 255, .16);
        backdrop-filter: blur(16px) saturate(150%);
        -webkit-backdrop-filter: blur(16px) saturate(150%);
    }
    & .card:hover {
        border-color: #ffd60a;
        box-shadow: 0 14px 40px rgba(0, 0, 0, .55), 0 0 28px rgba(255, 46, 99, .28), 0 0 44px rgba(0, 132, 255, .20);
    }
    & .panel--soft {
        background: rgba(0, 132, 255, .12);
        border-color: rgba(0, 132, 255, .38);
    }
    & .card-title { color: var(--ink); }
    & .card-text { color: var(--muted); }
    & .price { color: #ffd60a; }
    & .duration { color: #7dd3fc; }
    & .value-number { color: #ff2e63; }
    & .media-placeholder {
        background: linear-gradient(135deg, rgba(255, 46, 99, .28), rgba(255, 214, 10, .24), rgba(0, 132, 255, .28));
        color: #fff8f0;
    }

    /* ── Chips / filters / steps / FAQ ── */
    & .chip {
        background: rgba(20, 12, 36, .65);
        border-color: rgba(255, 255, 255, .20);
        color: var(--ink-soft);
    }
    & .chip:hover { border-color: #ffd60a; color: #ffd60a; }
    & .chip.is-active {
        background: linear-gradient(135deg, #ff2e63, #ffd60a 50%, #0084ff);
        border-color: transparent;
        color: #08040f;
        font-weight: 700;
        box-shadow: 0 4px 20px rgba(255, 46, 99, .45);
    }
    & .step-number {
        background: linear-gradient(135deg, #ff2e63, #ffd60a 50%, #0084ff);
        color: #08040f;
        font-weight: 800;
        box-shadow: 0 4px 18px rgba(0, 132, 255, .45);
    }
    & .faq-item summary { color: var(--ink); }
    & .faq-item summary::after { color: #ffd60a; }
    & .faq-item p { color: var(--ink-soft); }

    /* ── Info lists, checklists, steps text ── */
    & .info-label { color: #ffd60a; }
    & .info-value { color: var(--ink); }
    & .info-value a { color: #7dd3fc; }
    & .check-list li { color: var(--ink-soft); }
    & .check-list li::before {
        background: linear-gradient(135deg, #ff2e63, #ffd60a);
    }
    & .step-title { color: var(--ink); }
    & .step-text { color: var(--muted); }

    /* ── Inputs & Forms ── */
    & .field label,
    & .field legend { color: var(--ink-soft); }
    & .field input,
    & .field select,
    & .field textarea,
    & .search-page-form input {
        background: rgba(14, 8, 28, .75);
        border-color: rgba(255, 255, 255, .18);
        color: var(--ink);
    }
    & .field input:focus,
    & .field select:focus,
    & .field textarea:focus,
    & .search-page-form input:focus {
        border-color: #ffd60a;
        box-shadow: 0 0 0 3px rgba(255, 214, 10, .22), 0 0 20px rgba(0, 132, 255, .25);
        background: rgba(20, 12, 40, .90);
    }
    & .field input::placeholder,
    & .field textarea::placeholder { color: #8b7aa8; }
    & .rating-option {
        background: rgba(20, 12, 36, .65);
        border-color: rgba(255, 255, 255, .18);
        color: var(--muted);
    }
    & .rating-option:has(input:checked) {
        background: linear-gradient(135deg, rgba(255, 46, 99, .28), rgba(255, 214, 10, .28));
        border-color: #ffd60a;
        color: #fff;
    }
    & .rating-option:has(input:checked) .rating-star { color: #ffd60a; }
    & .stars-fill { color: #ffd60a; }
    & .stars-base { color: rgba(255, 255, 255, .18); }
    & .review-name { color: var(--ink); }
    & .review-date { color: var(--muted); }
    & .review-text { color: var(--ink-soft); }
    & .review-reply {
        background: rgba(0, 132, 255, .14);
        border-left-color: #0084ff;
    }
    & .review-reply-label { color: #7dd3fc; }
    & .review-reply-text { color: var(--ink-soft); }

    /* ── Messages ── */
    & .message-success { background: rgba(34, 197, 94, .16); border-color: rgba(34, 197, 94, .45); color: #86efac; }
    & .message-error { background: rgba(255, 46, 99, .18); border-color: rgba(255, 46, 99, .50); color: #fda4af; }
    & .message-warning { background: rgba(255, 214, 10, .16); border-color: rgba(255, 214, 10, .45); color: #fde047; }
    & .message-info { background: rgba(0, 132, 255, .16); border-color: rgba(0, 132, 255, .45); color: #7dd3fc; }

    /* ── CTA band ── */
    & .cta-band {
        background: linear-gradient(135deg, #05020c 0%, #120626 45%, #05020c 100%);
        border-top: 1px solid rgba(255, 255, 255, .10);
        border-bottom: 1px solid rgba(255, 255, 255, .10);
    }
    & .cta-band::before {
        background:
            radial-gradient(circle at 25% 50%, rgba(255, 46, 99, .42), transparent 50%),
            radial-gradient(circle at 75% 50%, rgba(0, 132, 255, .42), transparent 50%),
            radial-gradient(circle at 50% 95%, rgba(255, 214, 10, .35), transparent 50%);
    }
    & .cta-title { color: #ffffff; }
    & .cta-text { color: #e9d8ff; }

    /* ── Footer ── */
    & .site-footer {
        background: linear-gradient(180deg, #04020a, #0a0518);
        border-top: 1px solid rgba(255, 255, 255, .12);
        color: #cbbbe6;
    }
    & .footer-text { color: #b7a6d4; }
    & .footer-heading { color: #ffd60a; }
    & .footer-links a,
    & .footer-contact a,
    & .social-list a { color: #d8c8f0; }
    & .footer-links a:hover,
    & .footer-contact a:hover,
    & .social-list a:hover { color: #ffffff; }
    & .footer-bottom { color: #9b8bb8; border-top-color: rgba(255, 255, 255, .08); }

    /* ── Theme switcher active tri button ── */
    & .theme-switcher {
        background: rgba(18, 10, 34, .82);
        border-color: rgba(255, 255, 255, .22);
        box-shadow: 0 10px 30px rgba(0, 0, 0, .50), 0 0 20px rgba(255, 46, 99, .20);
    }
    & .theme-switcher button {
        color: var(--muted);
    }
    & .theme-switcher button:hover {
        background: rgba(255, 255, 255, .08);
        color: #ffd60a;
    }
    & .theme-switcher button[data-theme-set="tri"][aria-pressed="true"] {
        background: linear-gradient(135deg, #ff2e63 0%, #ffd60a 50%, #0084ff 100%);
        color: #08040f;
        box-shadow: 0 0 18px rgba(255, 46, 99, .55), 0 0 26px rgba(0, 132, 255, .45);
    }
    & .theme-switcher button[data-theme-set="light"][aria-pressed="true"],
    & .theme-switcher button[data-theme-set="dark"][aria-pressed="true"] {
        background: var(--accent);
        color: #08040f;
    }
}

@keyframes triBlob1 {
    0%   { transform: translate(-8%, -6%) scale(1.0); }
    50%  { transform: translate(22%, 18%) scale(1.22); }
    100% { transform: translate(-10%, 24%) scale(1.08); }
}
@keyframes triBlob2 {
    0%   { transform: translate(6%, 10%) scale(1.05); }
    50%  { transform: translate(-22%, -14%) scale(1.25); }
    100% { transform: translate(12%, -22%) scale(1.12); }
}
@keyframes triBlob3 {
    0%   { transform: translate(0%, 0%) scale(0.95); }
    50%  { transform: translate(-16%, 22%) scale(1.24); }
    100% { transform: translate(20%, -10%) scale(1.10); }
}
@keyframes triHeroShift {
    0%   { opacity: .82; transform: scale(1); }
    100% { opacity: 1;   transform: scale(1.12); }
}
@keyframes triTitleShift {
    0%   { background-position: 0% 50%; }
    100% { background-position: 100% 50%; }
}

/* ── Dedicated tri-color button styling (visible in all themes) ── */
.theme-switcher button[data-theme-set="tri"] svg circle {
    transition: transform .2s ease;
}
.theme-switcher button[data-theme-set="tri"] {
    background: rgba(255, 46, 99, .10);
}
.theme-switcher button[data-theme-set="tri"]:hover {
    background: rgba(255, 214, 10, .18);
}
'''

css_p = ROOT / 'static' / 'css' / 'tech-ui.css'
if not css_p.exists():
    css_p.write_text('', encoding='utf-8')
css = css_p.read_text(encoding='utf-8')

# Remove old tri section if re-running
if '15. TRI-COLOR THEME' in css:
    css = css.split('/* ════════════════════════════════════════════════════════════════════\n   15. TRI-COLOR THEME')[0].rstrip()

css = css.rstrip() + TRI_CSS
css_p.write_text(css, encoding='utf-8')
print("OK: updated static/css/tech-ui.css with Tri-Color theme")

# ═══════════════════════════════════════════════════════════════════
# 2. Rewrite static/js/tech-bg.js to support light / dark / tri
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
    var isTri = false;
    var accent = [56, 189, 248];
    var TRI_COLORS = [
        [255, 46, 99],   /* Red */
        [255, 214, 10],  /* Yellow */
        [0, 132, 255]    /* Blue */
    ];

    function updateMode() {
        var theme = document.documentElement.getAttribute('data-theme');
        var dark;
        if (theme === 'tri') {
            isTri = true;
            return;
        }
        isTri = false;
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
        var target = w < 768 ? 16 : Math.min(46, Math.round((w * h) / 32000));
        while (particles.length < target) particles.push(spawn(particles.length));
        particles.length = target;
    }

    function spawn(idx) {
        return {
            x: Math.random() * w,
            y: Math.random() * h,
            vx: (Math.random() - 0.5) * 0.34,
            vy: (Math.random() - 0.5) * 0.34,
            r: 1.4 + Math.random() * 2.0,
            phase: Math.random() * Math.PI * 2,
            triIdx: idx % 3
        };
    }

    function colorFor(p) {
        return isTri ? TRI_COLORS[p.triIdx % 3] : accent;
    }

    function draw() {
        if (!running) return;
        ctx.clearRect(0, 0, w, h);
        var maxDist = w < 768 ? 110 : 145;
        var maxD2 = maxDist * maxDist;
        var i, j;

        for (i = 0; i < particles.length; i++) {
            var p = particles[i];
            p.x += p.vx; p.y += p.vy;
            if (p.x < -28) p.x = w + 28;
            else if (p.x > w + 28) p.x = -28;
            if (p.y < -28) p.y = h + 28;
            else if (p.y > h + 28) p.y = -28;
        }

        for (i = 0; i < particles.length; i++) {
            var a = particles[i];
            var ca = colorFor(a);
            for (j = i + 1; j < particles.length; j++) {
                var b = particles[j];
                var dx = a.x - b.x, dy = a.y - b.y;
                var d2 = dx * dx + dy * dy;
                if (d2 < maxD2) {
                    var cb = colorFor(b);
                    var alpha = (1 - Math.sqrt(d2) / maxDist) * (isTri ? 0.48 : 0.35);
                    var r = Math.round((ca[0] + cb[0]) / 2);
                    var g = Math.round((ca[1] + cb[1]) / 2);
                    var bl = Math.round((ca[2] + cb[2]) / 2);
                    ctx.strokeStyle = 'rgba(' + r + ',' + g + ',' + bl + ',' + alpha + ')';
                    ctx.lineWidth = isTri ? 0.95 : 0.7;
                    ctx.beginPath();
                    ctx.moveTo(a.x, a.y);
                    ctx.lineTo(b.x, b.y);
                    ctx.stroke();
                }
            }
        }

        for (i = 0; i < particles.length; i++) {
            var pt = particles[i];
            var c = colorFor(pt);
            pt.phase += 0.035;
            var pulse = (Math.sin(pt.phase) + 1) / 2;
            var glowR = pt.r * (5.5 + pulse * 2.4);
            var grd = ctx.createRadialGradient(pt.x, pt.y, 0, pt.x, pt.y, glowR);
            grd.addColorStop(0, 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (isTri ? .34 : .22) + ')');
            grd.addColorStop(1, 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',0)');
            ctx.fillStyle = grd;
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, glowR, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (0.62 + pulse * 0.38) + ')';
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, pt.r, 0, Math.PI * 2);
            ctx.fill();
        }

        requestAnimationFrame(draw);
    }

    try {
        var obs = new MutationObserver(updateMode);
        obs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
        if (window.matchMedia) {
            var mq = window.matchMedia('(prefers-color-scheme: dark)');
            if (mq.addEventListener) mq.addEventListener('change', updateMode);
            else if (mq.addListener) mq.addListener(updateMode);
        }
    } catch (e) {}

    document.addEventListener('visibilitychange', function () {
        running = !document.hidden;
        if (running) requestAnimationFrame(draw);
    });

    updateMode();
    resize();
    window.addEventListener('resize', resize);
    requestAnimationFrame(draw);
})();
'''
js_p = ROOT / 'static' / 'js' / 'tech-bg.js'
js_p.write_text(TECH_JS, encoding='utf-8')
print("OK: rewrote static/js/tech-bg.js (supports tri-color particles)")

# ═══════════════════════════════════════════════════════════════════
# 3. Patch base.html — remove Auto button, add Tri button, update JS
# ═══════════════════════════════════════════════════════════════════
base_p = ROOT / 'templates' / 'business' / 'base.html'
base = base_p.read_text(encoding='utf-8')
changed = False

# 3a. Anti-flash script: auto -> tri / light fallback
old_anti = "var t=localStorage.getItem('tec-theme')||'auto';if(t!=='light'&&t!=='dark'&&t!=='auto')t='auto';"
new_anti = "var t=localStorage.getItem('tec-theme')||'light';if(t!=='light'&&t!=='dark'&&t!=='tri')t='light';"
if old_anti in base:
    base = base.replace(old_anti, new_anti, 1)
    changed = True
    print("OK: updated anti-flash script (auto -> tri)")
elif new_anti in base:
    print("OK: anti-flash script already updated")
else:
    # fallback regex for any 'auto' fallback
    base = re.sub(
        r"var t=localStorage\.getItem\('tec-theme'\)\|\|'auto';[^<]*",
        new_anti,
        base,
        count=1
    )
    changed = True
    print("OK: updated anti-flash script via regex")

# 3b. Replace Auto button with Tri-Color button
tri_button = '''        <button type="button" data-theme-set="tri" aria-label="Tri-color theme (red, yellow, blue)" title="Tri-Color">
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <circle cx="8" cy="9" r="4.5" fill="#ff2e63"/>
                <circle cx="16" cy="9" r="4.5" fill="#ffd60a" fill-opacity="0.92"/>
                <circle cx="12" cy="16" r="4.5" fill="#0084ff" fill-opacity="0.92"/>
            </svg>
        </button>'''

# match existing auto button block
auto_pat = re.compile(
    r'<button\s+type="button"\s+data-theme-set="auto".*?</button>',
    re.DOTALL
)
if auto_pat.search(base):
    base = auto_pat.sub(tri_button, base, count=1)
    changed = True
    print("OK: replaced Auto button with Tri-Color button")
elif 'data-theme-set="tri"' in base:
    print("OK: Tri-Color button already present")
else:
    # fallback: replace the last button in .theme-switcher
    print("! Auto button not found — check .theme-switcher in base.html manually")

# 3c. Update modes array & fallback in inline switcher JS
if "var modes = ['light', 'dark', 'auto'];" in base:
    base = base.replace(
        "var modes = ['light', 'dark', 'auto'];",
        "var modes = ['light', 'dark', 'tri'];"
    )
    changed = True
    print("OK: updated modes array -> light, dark, tri")

if "return modes.indexOf(t) >= 0 ? t : 'auto';" in base:
    base = base.replace(
        "return modes.indexOf(t) >= 0 ? t : 'auto';",
        "return modes.indexOf(t) >= 0 ? t : 'light';"
    )
    changed = True
    print("OK: updated current() fallback -> light")

if "if (modes.indexOf(mode) < 0) mode = 'auto';" in base:
    base = base.replace(
        "if (modes.indexOf(mode) < 0) mode = 'auto';",
        "if (modes.indexOf(mode) < 0) mode = 'light';"
    )
    changed = True
    print("OK: updated apply() fallback -> light")

if changed:
    base_p.write_text(base, encoding='utf-8')

# ═══════════════════════════════════════════════════════════════════
# 4. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
css2 = css_p.read_text(encoding='utf-8')
base2 = base_p.read_text(encoding='utf-8')
js2 = js_p.read_text(encoding='utf-8')

print("css: tri theme block       :", 'html[data-theme="tri"]' in css2)
print("css: tri red/yellow/blue   :", '#ff2e63' in css2 and '#ffd60a' in css2 and '#0084ff' in css2)
print("css: tri animations        :", 'triBlob1' in css2 and 'triHeroShift' in css2)
print("js:  tri colors array      :", 'TRI_COLORS' in js2)
print("js:  tri mode check        :", "theme === 'tri'" in js2)
print("base: tri button present   :", 'data-theme-set="tri"' in base2)
print("base: auto button removed  :", 'data-theme-set="auto"' not in base2)
print("base: modes array tri      :", "['light', 'dark', 'tri']" in base2)
print("base: anti-flash tri       :", "t!=='tri'" in base2)
print("\n=== DONE ===")
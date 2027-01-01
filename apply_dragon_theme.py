"""apply_dragon_theme.py - lock site to Tri-Color (Red/Yellow/Blue) + 3 flying dragons background."""
from pathlib import Path
import re
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. static/css/tech-ui.css — complete Tri-Color-only theme
# ═══════════════════════════════════════════════════════════════════
TECH_CSS = r'''/* ════════════════════════════════════════════════════════════════════
   TechErrorClear — Tri-Color Dragon Theme (Red + Yellow + Blue ONLY)
   Loaded after style.css — overrides all old light/dark styles.
   ════════════════════════════════════════════════════════════════════ */

:root,
html,
html[data-theme],
html[data-theme="light"],
html[data-theme="dark"],
html[data-theme="tri"] {
    color-scheme: dark;

    --bg:            #0a0614;
    --surface:       rgba(20, 12, 36, .64);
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

    --radius-sm:     10px;
    --radius:        16px;
    --radius-lg:     24px;

    --shadow-sm:     0 1px 2px rgba(0, 0, 0, .45), 0 4px 14px rgba(0, 0, 0, .35);
    --shadow:        0 10px 32px rgba(0, 0, 0, .55), 0 0 28px rgba(255, 46, 99, .12);
    --shadow-lg:     0 24px 68px rgba(0, 0, 0, .68);
}

/* ── Base ── */
*, *::before, *::after { box-sizing: border-box; }

body {
    margin: 0;
    background: var(--bg) !important;
    color: var(--ink) !important;
    font-family: var(--font-sans);
    overflow-x: hidden;
    transition: none;
}
::selection { background: rgba(255, 214, 10, .35); color: #08040f; }

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: #05020c; }
::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #ff2e63, #ffd60a, #0084ff);
    border-radius: 10px;
}

h1, h2, h3, h4, .brand-name, .section-title, .card-title, .page-title { color: var(--ink) !important; }
p, .section-text, .card-text, .prose, .prose p, .step-text { color: var(--ink-soft) !important; }
a { color: #7dd3fc; }
a:hover { color: #ffd60a; }

.eyebrow { color: #ffd60a !important; }

/* ── Animated Tri-Color Background ── */
.tech-bg {
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
    pointer-events: none;
    background:
        radial-gradient(circle at 15% 20%, rgba(255, 46, 99, .22), transparent 45%),
        radial-gradient(circle at 85% 25%, rgba(255, 214, 10, .18), transparent 45%),
        radial-gradient(circle at 50% 90%, rgba(0, 132, 255, .25), transparent 55%),
        #06030f;
}

.tech-blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(90px);
    opacity: .72;
    will-change: transform;
}
.tech-blob--1 {
    width: 520px; height: 520px;
    top: -12%; left: -12%;
    background: radial-gradient(circle, rgba(255, 46, 99, .90), transparent 70%);
    animation: triBlob1 16s ease-in-out infinite alternate;
}
.tech-blob--2 {
    width: 640px; height: 640px;
    bottom: -18%; right: -18%;
    background: radial-gradient(circle, rgba(0, 132, 255, .88), transparent 70%);
    animation: triBlob2 20s ease-in-out infinite alternate;
}
.tech-blob--3 {
    width: 480px; height: 480px;
    top: 42%; left: 46%;
    background: radial-gradient(circle, rgba(255, 214, 10, .82), transparent 70%);
    animation: triBlob3 18s ease-in-out infinite alternate;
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

.tech-grid {
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(rgba(255, 255, 255, .045) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, .045) 1px, transparent 1px);
    background-size: 64px 64px;
    -webkit-mask-image: radial-gradient(ellipse at 50% 30%, black 25%, transparent 80%);
    mask-image: radial-gradient(ellipse at 50% 30%, black 25%, transparent 80%);
}

.tech-canvas {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    display: block;
}

@media (max-width: 720px) {
    .tech-blob { filter: blur(60px); }
    .tech-blob--3 { display: none; }
}
@media (prefers-reduced-motion: reduce) {
    .tech-blob { animation: none !important; }
}

/* ── Header ── */
.site-header {
    background: rgba(10, 6, 20, .78) !important;
    backdrop-filter: blur(18px) saturate(160%) !important;
    -webkit-backdrop-filter: blur(18px) saturate(160%) !important;
    border-bottom: 1px solid rgba(255, 255, 255, .12) !important;
    box-shadow: inset 0 -1px 0 rgba(255, 214, 10, .15) !important;
}
.site-header.is-scrolled {
    background: rgba(10, 6, 20, .93) !important;
    box-shadow: 0 4px 30px rgba(0, 0, 0, .55), 0 1px 0 rgba(255, 46, 99, .45) !important;
}
.brand { color: #fff !important; }
.brand-name { color: #fff !important; }
.brand-tagline { color: #d8c8f0 !important; }
.brand-logo-mark {
    border-radius: 10px;
    box-shadow: 0 0 0 1.5px rgba(255, 214, 10, .55), 0 0 18px rgba(255, 46, 99, .45), 0 0 32px rgba(0, 132, 255, .35) !important;
}
.nav-link { color: #e9dcff !important; }
.nav-link:hover,
.nav-link.is-active { color: #ffd60a !important; }
.nav-link::after { background: linear-gradient(90deg, #ff2e63, #ffd60a, #0084ff) !important; }
.nav-toggle {
    background: rgba(20, 12, 36, .75) !important;
    border-color: rgba(255, 255, 255, .22) !important;
}
.nav-toggle-bar { background: #ffd60a !important; }
.nav-toggle::after { color: #ffd60a !important; }

.nav-search input {
    background: rgba(20, 12, 36, .72) !important;
    border-color: rgba(255, 255, 255, .20) !important;
    color: #fff8f0 !important;
}
.nav-search input::placeholder { color: #9b8bb8 !important; }
.nav-search input:focus {
    border-color: #ffd60a !important;
    box-shadow: 0 0 0 3px rgba(255, 214, 10, .22), 0 0 20px rgba(0, 132, 255, .25) !important;
}
.nav-search button {
    background: rgba(20, 12, 36, .78) !important;
    border-color: rgba(255, 255, 255, .22) !important;
    color: #ffd60a !important;
}
.nav-search button:hover { border-color: #ff2e63 !important; color: #ff2e63 !important; }

/* ── Buttons (Red -> Yellow -> Blue gradient) ── */
.btn-primary {
    background-color: transparent !important;
    background-image: linear-gradient(135deg, #ff2e63 0%, #ffd60a 48%, #0084ff 100%) !important;
    background-size: 200% 200% !important;
    background-position: 0% 50% !important;
    color: #ffffff !important;
    text-shadow: 0 1px 2px rgba(0, 0, 0, .45);
    box-shadow: 0 6px 26px rgba(255, 46, 99, .45), 0 0 22px rgba(0, 132, 255, .30) !important;
    transition: background-position .5s var(--ease), box-shadow .3s var(--ease), transform .15s var(--ease) !important;
}
.btn-primary:hover {
    background-color: transparent !important;
    background-image: linear-gradient(135deg, #ff2e63 0%, #ffd60a 48%, #0084ff 100%) !important;
    background-position: 100% 50% !important;
    color: #ffffff !important;
    box-shadow: 0 10px 34px rgba(255, 214, 10, .55), 0 0 28px rgba(0, 132, 255, .45) !important;
    transform: translateY(-2px);
}

.btn-outline {
    background: rgba(20, 12, 36, .68) !important;
    border-color: rgba(255, 255, 255, .24) !important;
    color: #ffd60a !important;
    backdrop-filter: blur(10px) saturate(140%);
    -webkit-backdrop-filter: blur(10px) saturate(140%);
}
.btn-outline:hover {
    border-color: #ff2e63 !important;
    background: rgba(255, 46, 99, .18) !important;
    color: #ffffff !important;
    box-shadow: 0 0 22px rgba(255, 46, 99, .40) !important;
}

.btn-ghost {
    background: rgba(255, 255, 255, .10) !important;
    border-color: rgba(255, 214, 10, .60) !important;
    color: #ffd60a !important;
    backdrop-filter: blur(8px);
}
.btn-ghost:hover {
    background: rgba(255, 214, 10, .22) !important;
    color: #ffffff !important;
}

/* ── Hero ── */
.hero {
    background: #05020c !important;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 18% 25%, rgba(255, 46, 99, .52), transparent 48%),
        radial-gradient(circle at 82% 30%, rgba(255, 214, 10, .44), transparent 48%),
        radial-gradient(circle at 50% 88%, rgba(0, 132, 255, .55), transparent 55%);
    animation: triHeroShift 10s ease-in-out infinite alternate;
    pointer-events: none;
}
@keyframes triHeroShift {
    0%   { opacity: .82; transform: scale(1); }
    100% { opacity: 1;   transform: scale(1.12); }
}
.hero-inner { position: relative; z-index: 1; }
.hero .eyebrow {
    display: inline-block;
    padding: .32rem .9rem;
    border-radius: 999px;
    background: rgba(255, 214, 10, .16) !important;
    border: 1px solid rgba(255, 214, 10, .55) !important;
    color: #ffd60a !important;
    font-size: .7rem;
    letter-spacing: .16em;
}
.hero-title {
    color: #ffffff;
    background-image: linear-gradient(110deg, #ff2e63 0%, #ffd60a 35%, #38bdf8 68%, #ff2e63 100%) !important;
    background-size: 240% 100% !important;
    -webkit-background-clip: text !important;
    background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    animation: triTitleShift 8s ease-in-out infinite alternate;
}
@supports not ((-webkit-background-clip: text) or (background-clip: text)) {
    .hero-title { -webkit-text-fill-color: #fff !important; color: #fff !important; }
}
@keyframes triTitleShift {
    0%   { background-position: 0% 50%; }
    100% { background-position: 100% 50%; }
}
.hero-text { color: #f0e4ff !important; }

/* ── Page headers & sections ── */
.page-header {
    background:
        radial-gradient(circle at 20% 25%, rgba(255, 46, 99, .28), transparent 52%),
        radial-gradient(circle at 80% 20%, rgba(255, 214, 10, .22), transparent 50%),
        radial-gradient(circle at 50% 95%, rgba(0, 132, 255, .30), transparent 55%),
        var(--bg) !important;
    border-bottom: 1px solid rgba(255, 255, 255, .12) !important;
}
.section { background: transparent; }
.section--alt { background: rgba(255, 255, 255, .025) !important; }

/* ── Glass Cards / Panels / Forms ── */
.card,
.panel,
.form-card,
.estimate-card,
.faq-item,
.step,
.rating-summary {
    background: rgba(18, 10, 34, .66) !important;
    border: 1px solid rgba(255, 255, 255, .16) !important;
    backdrop-filter: blur(16px) saturate(150%) !important;
    -webkit-backdrop-filter: blur(16px) saturate(150%) !important;
    box-shadow: 0 8px 28px rgba(0, 0, 0, .45) !important;
    color: var(--ink) !important;
}
.card { transition: transform .35s var(--ease), box-shadow .35s var(--ease), border-color .35s var(--ease); }
.card:hover {
    transform: translateY(-6px);
    border-color: #ffd60a !important;
    box-shadow: 0 14px 40px rgba(0, 0, 0, .55), 0 0 28px rgba(255, 46, 99, .30), 0 0 44px rgba(0, 132, 255, .22) !important;
}
.panel--soft {
    background: rgba(0, 132, 255, .14) !important;
    border-color: rgba(0, 132, 255, .42) !important;
}
.price { color: #ffd60a !important; }
.duration { color: #7dd3fc !important; }
.value-number { color: #ff2e63 !important; }
.media-placeholder {
    background: linear-gradient(135deg, rgba(255, 46, 99, .30), rgba(255, 214, 10, .26), rgba(0, 132, 255, .30)) !important;
    color: #fff8f0 !important;
}

/* ── Chips / Steps / FAQ ── */
.chip {
    background: rgba(20, 12, 36, .68) !important;
    border: 1px solid rgba(255, 255, 255, .22) !important;
    color: #e9dcff !important;
}
.chip:hover { border-color: #ffd60a !important; color: #ffd60a !important; }
.chip.is-active {
    background: linear-gradient(135deg, #ff2e63, #ffd60a 50%, #0084ff) !important;
    border-color: transparent !important;
    color: #08040f !important;
    font-weight: 700;
    box-shadow: 0 4px 20px rgba(255, 46, 99, .45) !important;
}
.step-number {
    background: linear-gradient(135deg, #ff2e63, #ffd60a 50%, #0084ff) !important;
    color: #08040f !important;
    font-weight: 800;
    box-shadow: 0 4px 18px rgba(0, 132, 255, .45) !important;
}
.faq-item summary { color: var(--ink) !important; }
.faq-item summary::after { color: #ffd60a !important; }
.faq-item p { color: var(--ink-soft) !important; }

/* ── Lists / checklists ── */
.info-label { color: #ffd60a !important; }
.info-value { color: var(--ink) !important; }
.info-value a { color: #7dd3fc !important; }
.check-list li { color: var(--ink-soft) !important; }
.check-list li::before { background: linear-gradient(135deg, #ff2e63, #ffd60a) !important; }

/* ── Inputs & Forms ── */
.field label,
.field legend { color: #f2e6ff !important; }
.field input,
.field select,
.field textarea,
.search-page-form input {
    background: rgba(14, 8, 28, .78) !important;
    border: 1px solid rgba(255, 255, 255, .20) !important;
    color: var(--ink) !important;
}
.field input:focus,
.field select:focus,
.field textarea:focus,
.search-page-form input:focus {
    border-color: #ffd60a !important;
    box-shadow: 0 0 0 3px rgba(255, 214, 10, .24), 0 0 22px rgba(0, 132, 255, .28) !important;
    background: rgba(20, 12, 40, .94) !important;
    outline: none;
}
.field input::placeholder,
.field textarea::placeholder,
.search-page-form input::placeholder { color: #8b7aa8 !important; }

.rating-option {
    background: rgba(20, 12, 36, .68) !important;
    border-color: rgba(255, 255, 255, .20) !important;
    color: var(--muted) !important;
}
.rating-option:has(input:checked) {
    background: linear-gradient(135deg, rgba(255, 46, 99, .28), rgba(255, 214, 10, .28)) !important;
    border-color: #ffd60a !important;
    color: #fff !important;
}
.rating-option:has(input:checked) .rating-star { color: #ffd60a !important; }
.stars-fill { color: #ffd60a !important; }
.stars-base,
.rating-star { color: rgba(255, 255, 255, .20) !important; }

.review-name { color: var(--ink) !important; }
.review-date { color: var(--muted) !important; }
.review-text { color: var(--ink-soft) !important; }
.review-reply {
    background: rgba(0, 132, 255, .16) !important;
    border-left: 3px solid #0084ff !important;
}
.review-reply-label { color: #7dd3fc !important; }
.review-reply-text { color: var(--ink-soft) !important; }

/* ── Messages ── */
.message { border-radius: 10px; }
.message-success { background: rgba(34, 197, 94, .18) !important; border-color: rgba(34, 197, 94, .48) !important; color: #86efac !important; }
.message-error   { background: rgba(255, 46, 99, .20) !important; border-color: rgba(255, 46, 99, .52) !important; color: #fda4af !important; }
.message-warning { background: rgba(255, 214, 10, .18) !important; border-color: rgba(255, 214, 10, .48) !important; color: #fde047 !important; }
.message-info    { background: rgba(0, 132, 255, .18) !important; border-color: rgba(0, 132, 255, .48) !important; color: #7dd3fc !important; }

/* ── CTA band ── */
.cta-band {
    background: linear-gradient(135deg, #05020c 0%, #120626 45%, #05020c 100%) !important;
    position: relative;
    overflow: hidden;
    border-top: 1px solid rgba(255, 255, 255, .10);
    border-bottom: 1px solid rgba(255, 255, 255, .10);
}
.cta-band::before {
    content: "";
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 25% 50%, rgba(255, 46, 99, .42), transparent 50%),
        radial-gradient(circle at 75% 50%, rgba(0, 132, 255, .42), transparent 50%),
        radial-gradient(circle at 50% 95%, rgba(255, 214, 10, .35), transparent 50%);
    animation: ctaPulse 6s ease-in-out infinite alternate;
    pointer-events: none;
}
@keyframes ctaPulse { 0% { opacity: .72; } 100% { opacity: 1; } }
.cta-band .cta-inner { position: relative; z-index: 1; }
.cta-title { color: #ffffff !important; }
.cta-text { color: #e9d8ff !important; }

/* ── Footer ── */
.site-footer {
    background: linear-gradient(180deg, #04020a, #0a0518) !important;
    border-top: 1px solid rgba(255, 255, 255, .12) !important;
    color: #cbbbe6 !important;
}
.footer-text { color: #b7a6d4 !important; }
.footer-heading { color: #ffd60a !important; }
.footer-links a,
.footer-contact a,
.social-list a { color: #d8c8f0 !important; }
.footer-links a:hover,
.footer-contact a:hover,
.social-list a:hover { color: #ffffff !important; }
.footer-bottom {
    color: #9b8bb8 !important;
    border-top: 1px solid rgba(255, 255, 255, .08) !important;
}

/* ── WhatsApp float + hide old theme switcher ── */
.wa-float {
    box-shadow: 0 8px 22px rgba(37, 211, 102, .45), 0 0 18px rgba(255, 214, 10, .25) !important;
}
.theme-switcher { display: none !important; }

@media print {
    .tech-bg, .wa-float { display: none !important; }
}
'''
css_p = ROOT / 'static' / 'css' / 'tech-ui.css'
css_p.write_text(TECH_CSS, encoding='utf-8')
print("OK: rewrote static/css/tech-ui.css (Tri-Color only, no light/dark)")

# ═══════════════════════════════════════════════════════════════════
# 2. static/js/tech-bg.js — 3 flying dragons (Red, Yellow, Blue)
# ═══════════════════════════════════════════════════════════════════
TECH_JS = r'''(function () {
    'use strict';
    var canvas = document.querySelector('.tech-canvas');
    if (!canvas) return;

    var ctx = canvas.getContext('2d');
    var w = 0, h = 0, dpr = 1;
    var running = true;
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    var COLORS = [
        { name: 'red',    main: '#ff2e63', rgb: [255, 46, 99],  wing: 'rgba(255, 46, 99, 0.26)' },
        { name: 'yellow', main: '#ffd60a', rgb: [255, 214, 10], wing: 'rgba(255, 214, 10, 0.24)' },
        { name: 'blue',   main: '#0084ff', rgb: [0, 132, 255],  wing: 'rgba(0, 132, 255, 0.28)' }
    ];

    // 3 dragons on graceful Lissajous flight paths
    var dragons = [
        { color: COLORS[0], t: 0.4, speed: 0.011, ax: 0.36, ay: 0.27, cx: 0.50, cy: 0.44, phase: 0.0, x: 0, y: 0, px: 0, py: 0, angle: 0, scale: 1.0, emberAcc: 0 },
        { color: COLORS[1], t: 2.6, speed: 0.0095, ax: 0.34, ay: 0.24, cx: 0.52, cy: 0.50, phase: 1.8, x: 0, y: 0, px: 0, py: 0, angle: 0, scale: 0.92, emberAcc: 0 },
        { color: COLORS[2], t: 4.7, speed: 0.0105, ax: 0.39, ay: 0.29, cx: 0.48, cy: 0.47, phase: 3.6, x: 0, y: 0, px: 0, py: 0, angle: 0, scale: 0.96, emberAcc: 0 }
    ];

    var embers = [];

    function resize() {
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = canvas.clientWidth || window.innerWidth;
        h = canvas.clientHeight || window.innerHeight;
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        var mobile = w < 768;
        dragons.forEach(function (d) {
            d.scaleBase = (mobile ? 0.52 : 0.86) * d.scale;
            var nx = w * d.cx + Math.cos(d.t) * w * d.ax;
            var ny = h * d.cy + Math.sin(d.t * 2) * h * d.ay;
            if (!d.px) { d.x = nx; d.y = ny; }
        });
    }

    function spawnEmber(x, y, rgb, vx, vy, size) {
        embers.push({
            x: x, y: y,
            vx: vx + (Math.random() - 0.5) * 0.5,
            vy: vy + (Math.random() - 0.5) * 0.5,
            life: 1,
            decay: 0.012 + Math.random() * 0.014,
            size: size * (0.6 + Math.random() * 0.9),
            rgb: rgb
        });
        if (embers.length > 420) embers.splice(0, embers.length - 420);
    }

    // Draw a stylized dragon in local coords (facing +X)
    function drawDragon(d, time) {
        var c = d.color;
        var rgb = c.rgb;
        var wFlap = Math.sin(time * 5.2 + d.phase);
        var tailWave = Math.sin(time * 2.4 + d.phase);
        var s = d.scaleBase;

        ctx.save();
        ctx.translate(d.x, d.y);
        ctx.rotate(d.angle);
        if (Math.cos(d.angle) < 0) ctx.scale(1, -1);
        ctx.scale(s, s);

        // Aura behind dragon
        var aura = ctx.createRadialGradient(0, -10, 5, 0, -10, 120);
        aura.addColorStop(0, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.26)');
        aura.addColorStop(1, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0)');
        ctx.fillStyle = aura;
        ctx.beginPath();
        ctx.arc(0, -10, 120, 0, Math.PI * 2);
        ctx.fill();

        ctx.globalCompositeOperation = 'lighter';
        ctx.shadowColor = c.main;
        ctx.shadowBlur = 26;
        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';

        // ── Far wing (darker, behind body) ──
        var fTipY = -105 - wFlap * 44;
        var fMidY = -62 - wFlap * 24;
        ctx.beginPath();
        ctx.moveTo(6, -10);
        ctx.quadraticCurveTo(-48, fMidY, 6, fTipY);
        ctx.quadraticCurveTo(56, fMidY, 38, -8);
        ctx.quadraticCurveTo(20, -22, 6, -10);
        ctx.closePath();
        ctx.fillStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.13)';
        ctx.fill();
        ctx.strokeStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.55)';
        ctx.lineWidth = 1.8;
        ctx.stroke();

        // ── Tail (serpentine tapering) ──
        var tailPoints = [
            [-32, 4],
            [-78, 16 + tailWave * 14],
            [-128, 30 - tailWave * 20],
            [-176, 42 + tailWave * 16],
            [-224, 50 - tailWave * 14]
        ];
        ctx.beginPath();
        ctx.moveTo(tailPoints[0][0], tailPoints[0][1]);
        for (var i = 1; i < tailPoints.length - 1; i++) {
            var xc = (tailPoints[i][0] + tailPoints[i + 1][0]) / 2;
            var yc = (tailPoints[i][1] + tailPoints[i + 1][1]) / 2;
            ctx.quadraticCurveTo(tailPoints[i][0], tailPoints[i][1], xc, yc);
        }
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 9;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.28)';
        ctx.lineWidth = 2.2;
        ctx.stroke();

        // Tail fin
        var tf = tailPoints[tailPoints.length - 1];
        ctx.beginPath();
        ctx.moveTo(tf[0] + 8, tf[1] - 2);
        ctx.lineTo(tf[0] - 26, tf[1] - 16);
        ctx.lineTo(tf[0] - 14, tf[1] + 4);
        ctx.lineTo(tf[0] - 30, tf[1] + 18);
        ctx.closePath();
        ctx.fillStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.72)';
        ctx.fill();
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 1.2;
        ctx.stroke();

        // ── Body ──
        ctx.beginPath();
        ctx.moveTo(58, -12);
        ctx.bezierCurveTo(34, -2, 6, -2, -34, 5);
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 22;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.30)';
        ctx.lineWidth = 5;
        ctx.stroke();

        // Dorsal spines along back
        for (var j = 0; j < 7; j++) {
            var bx = 44 - j * 12;
            var by = -12 - Math.sin(j * 0.7) * 2;
            ctx.beginPath();
            ctx.moveTo(bx, by);
            ctx.lineTo(bx - 5, by - 14 - (j % 2) * 4);
            ctx.lineTo(bx + 6, by - 1);
            ctx.closePath();
            ctx.fillStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.85)';
            ctx.fill();
        }

        // ── Neck & Head ──
        ctx.beginPath();
        ctx.moveTo(46, -12);
        ctx.quadraticCurveTo(72, -26, 96, -24);
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 15;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.28)';
        ctx.lineWidth = 3.5;
        ctx.stroke();

        // Head shape
        ctx.beginPath();
        ctx.moveTo(88, -33);
        ctx.quadraticCurveTo(112, -36, 128, -25);
        ctx.lineTo(120, -16);
        ctx.quadraticCurveTo(104, -14, 90, -17);
        ctx.closePath();
        ctx.fillStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.92)';
        ctx.fill();
        ctx.strokeStyle = '#ffffff';
        ctx.lineWidth = 1.6;
        ctx.stroke();

        // Horns
        ctx.beginPath();
        ctx.moveTo(90, -33);
        ctx.quadraticCurveTo(74, -54, 60, -52);
        ctx.moveTo(96, -34);
        ctx.quadraticCurveTo(84, -52, 72, -54);
        ctx.strokeStyle = '#ffd60a';
        ctx.lineWidth = 3;
        ctx.stroke();

        // Eye
        ctx.beginPath();
        ctx.arc(106, -26, 2.6, 0, Math.PI * 2);
        ctx.fillStyle = '#ffffff';
        ctx.fill();

        // Open jaw hint
        ctx.beginPath();
        ctx.moveTo(118, -19);
        ctx.lineTo(130, -14);
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 2.4;
        ctx.stroke();

        // ── Near wing (bright, flapping) ──
        var nTipY = -118 - wFlap * 52;
        var nMidY = -68 - wFlap * 28;
        ctx.beginPath();
        ctx.moveTo(8, -6);
        ctx.quadraticCurveTo(-40, nMidY, 30, nTipY);
        ctx.quadraticCurveTo(82, nMidY, 52, -4);
        ctx.quadraticCurveTo(30, -18, 8, -6);
        ctx.closePath();
        ctx.fillStyle = c.wing;
        ctx.fill();
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 2.6;
        ctx.stroke();

        // Wing ribs
        ctx.beginPath();
        ctx.moveTo(8, -6); ctx.lineTo(10, nMidY * 0.95);
        ctx.moveTo(8, -6); ctx.lineTo(32, nTipY * 0.86);
        ctx.moveTo(8, -6); ctx.lineTo(58, nMidY * 0.82);
        ctx.strokeStyle = 'rgba(255,255,255,0.34)';
        ctx.lineWidth = 1.3;
        ctx.stroke();

        // Wing tip claw
        ctx.beginPath();
        ctx.arc(30, nTipY, 4.2, 0, Math.PI * 2);
        ctx.fillStyle = '#ffd60a';
        ctx.fill();

        ctx.restore();
    }

    function updateDragons(dt) {
        var mobile = w < 768;
        dragons.forEach(function (d) {
            d.px = d.x;
            d.py = d.y;
            d.t += d.speed * (dt / 16.67);
            d.x = w * d.cx + Math.cos(d.t) * w * d.ax;
            d.y = h * d.cy + Math.sin(d.t * 2) * h * d.ay;
            var dx = d.x - d.px;
            var dy = d.y - d.py;
            if (Math.abs(dx) + Math.abs(dy) > 0.01) {
                var target = Math.atan2(dy, dx);
                // Smooth angle interpolation
                var diff = target - d.angle;
                while (diff > Math.PI) diff -= Math.PI * 2;
                while (diff < -Math.PI) diff += Math.PI * 2;
                d.angle += diff * 0.12;
            }
            d.scaleBase = (mobile ? 0.50 : 0.86) * d.scale;

            // Spawn embers from tail & mouth
            d.emberAcc += dt / 16.67;
            if (d.emberAcc > (mobile ? 3.2 : 2.0)) {
                d.emberAcc = 0;
                var cosA = Math.cos(d.angle), sinA = Math.sin(d.angle);
                var dir = Math.cos(d.angle) < 0 ? -1 : 1;
                // Tail ember
                var tx = -170 * d.scaleBase * cosA;
                var ty = -170 * d.scaleBase * sinA + (40 * d.scaleBase * dir);
                spawnEmber(d.x + tx * 0.45, d.y + ty * 0.45, d.color.rgb, -cosA * 0.5, -sinA * 0.5, 2.4);
                // Mouth ember
                var mx = 122 * d.scaleBase * cosA;
                var my = 122 * d.scaleBase * sinA - 22 * d.scaleBase * dir;
                spawnEmber(d.x + mx, d.y + my, d.color.rgb, cosA * 1.1, sinA * 1.1, 2.0);
            }
        });
    }

    var last = performance.now();
    function frame(now) {
        if (!running) return;
        var dt = Math.min(now - last, 50);
        last = now;
        var time = now / 1000;

        ctx.clearRect(0, 0, w, h);

        // Ambient tri-color glow pulses in canvas background
        var glowR = Math.max(w, h) * 0.6;
        var g1 = ctx.createRadialGradient(w * 0.18, h * 0.22, 10, w * 0.18, h * 0.22, glowR);
        g1.addColorStop(0, 'rgba(255, 46, 99, 0.10)');
        g1.addColorStop(1, 'rgba(255, 46, 99, 0)');
        ctx.fillStyle = g1;
        ctx.fillRect(0, 0, w, h);

        var g2 = ctx.createRadialGradient(w * 0.82, h * 0.78, 10, w * 0.82, h * 0.78, glowR);
        g2.addColorStop(0, 'rgba(0, 132, 255, 0.11)');
        g2.addColorStop(1, 'rgba(0, 132, 255, 0)');
        ctx.fillStyle = g2;
        ctx.fillRect(0, 0, w, h);

        // Draw embers (behind dragons)
        ctx.globalCompositeOperation = 'lighter';
        for (var i = embers.length - 1; i >= 0; i--) {
            var e = embers[i];
            e.x += e.vx;
            e.y += e.vy;
            e.life -= e.decay;
            if (e.life <= 0) {
                embers.splice(i, 1);
                continue;
            }
            var rgb = e.rgb;
            var er = e.size * (0.6 + e.life * 1.4);
            var eg = ctx.createRadialGradient(e.x, e.y, 0, e.x, e.y, er * 4);
            eg.addColorStop(0, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',' + (0.7 * e.life) + ')');
            eg.addColorStop(1, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0)');
            ctx.fillStyle = eg;
            ctx.beginPath();
            ctx.arc(e.x, e.y, er * 4, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = 'rgba(255,255,255,' + (0.5 * e.life) + ')';
            ctx.beginPath();
            ctx.arc(e.x, e.y, Math.max(0.8, er * 0.55), 0, Math.PI * 2);
            ctx.fill();
        }

        // Update & draw 3 dragons
        updateDragons(dt);
        for (var d = 0; d < dragons.length; d++) {
            drawDragon(dragons[d], time);
        }

        ctx.globalCompositeOperation = 'source-over';
        requestAnimationFrame(frame);
    }

    resize();
    window.addEventListener('resize', resize);
    document.addEventListener('visibilitychange', function () {
        running = !document.hidden;
        if (running) {
            last = performance.now();
            requestAnimationFrame(frame);
        }
    });

    if (reduced) {
        // Draw once without animation
        ctx.clearRect(0, 0, w, h);
        dragons.forEach(function (d) { d.scaleBase = (w < 768 ? 0.50 : 0.86) * d.scale; });
        dragons.forEach(function (d) { drawDragon(d, 1.2); });
    } else {
        requestAnimationFrame(frame);
    }
})();
'''
js_p = ROOT / 'static' / 'js' / 'tech-bg.js'
js_p.write_text(TECH_JS, encoding='utf-8')
print("OK: rewrote static/js/tech-bg.js (3 flying dragons: red, yellow, blue)")

# ═══════════════════════════════════════════════════════════════════
# 3. base.html — lock data-theme="tri", remove switcher & old scripts
# ═══════════════════════════════════════════════════════════════════
base_p = ROOT / 'templates' / 'business' / 'base.html'
base = base_p.read_text(encoding='utf-8')

# 3a. Force <html lang="en" data-theme="tri">
base = re.sub(r'<html\b[^>]*>', '<html lang="en" data-theme="tri">', base, count=1)

# 3b. Replace color-scheme meta
base = re.sub(
    r'<meta\s+name="color-scheme"\s+content="[^"]*"\s*/?>',
    '<meta name="color-scheme" content="dark">',
    base
)

# 3c. Remove anti-flash theme script
base = re.sub(
    r'\s*<script>\(function\(\)\{try\{var t=localStorage\.getItem\(\'tec-theme\'\).*?</script>',
    '',
    base,
    count=1,
    flags=re.DOTALL
)
if "localStorage.getItem('tec-theme')" in base:
    # fallback if formatting differs
    base = re.sub(
        r'\s*<script>[^<]*tec-theme[^<]*</script>',
        '',
        base,
        count=1,
        flags=re.DOTALL
    )

# 3d. Remove theme-switcher DOM + its inline script
base = re.sub(
    r'\s*<div class="theme-switcher".*?</div>\s*<script>\s*\(function \(\) \{\s*var root = document\.documentElement;.*?</script>',
    '',
    base,
    count=1,
    flags=re.DOTALL
)
if 'class="theme-switcher"' in base:
    base = re.sub(r'\s*<div class="theme-switcher".*?</div>', '', base, count=1, flags=re.DOTALL)
if 'function paint(mode)' in base:
    base = re.sub(r'<script>\s*\(function \(\) \{.*?function paint\(mode\).*?</script>', '', base, count=1, flags=re.DOTALL)

# 3e. Ensure tech-bg has blobs + grid + canvas (clean)
bg_new = '''    <div class="tech-bg" aria-hidden="true">
        <span class="tech-blob tech-blob--1"></span>
        <span class="tech-blob tech-blob--2"></span>
        <span class="tech-blob tech-blob--3"></span>
        <div class="tech-grid"></div>
        <canvas class="tech-canvas"></canvas>
    </div>'''
base = re.sub(
    r'<div class="tech-bg"[^>]*>.*?</div>',
    bg_new,
    base,
    count=1,
    flags=re.DOTALL
)

# 3f. Ensure tech-ui.css + tech-bg.js are present
if 'css/tech-ui.css' not in base:
    base = base.replace(
        '<link rel="stylesheet" href="{% static \'css/style.css\' %}">',
        '<link rel="stylesheet" href="{% static \'css/style.css\' %}">\n'
        '    <link rel="stylesheet" href="{% static \'css/tech-ui.css\' %}">',
        1
    )
if 'js/tech-bg.js' not in base:
    base = base.replace(
        '</body>',
        '    <script src="{% static \'js/tech-bg.js\' %}" defer></script>\n</body>',
        1
    )

base_p.write_text(base, encoding='utf-8')
print("OK: updated base.html (tri locked, switcher removed)")

# ═══════════════════════════════════════════════════════════════════
# 4. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
css2 = css_p.read_text(encoding='utf-8')
js2 = js_p.read_text(encoding='utf-8')
base2 = base_p.read_text(encoding='utf-8')

print("css: tri colors red/yellow/blue :", '#ff2e63' in css2 and '#ffd60a' in css2 and '#0084ff' in css2)
print("css: old theme switcher hidden  :", '.theme-switcher { display: none !important; }' in css2)
print("js:  3 dragons defined          :", 'var dragons = [' in js2 and js2.count("color: COLORS[") == 3)
print("js:  drawDragon function        :", 'function drawDragon(' in js2)
print("js:  wing flap + tail wave      :", 'wFlap' in js2 and 'tailWave' in js2)
print("base: html data-theme=tri       :", '<html lang="en" data-theme="tri">' in base2)
print("base: switcher removed          :", 'class="theme-switcher"' not in base2)
print("base: anti-flash script removed :", 'tec-theme' not in base2)
print("base: tech-ui.css linked        :", 'css/tech-ui.css' in base2)
print("base: tech-bg.js linked         :", 'js/tech-bg.js' in base2)
print("base: canvas in tech-bg         :", 'class="tech-canvas"' in base2)
print("\n=== DONE ===")
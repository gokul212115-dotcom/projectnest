"""apply_theme_switcher.py - restore 3-mode theme switcher (Light / Dark / Tri-Color Dragon)."""
from pathlib import Path
import re
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. static/css/tech-ui.css — Light, Dark, Tri-Color (default) + switcher UI
# ═══════════════════════════════════════════════════════════════════
TECH_CSS = r'''/* ════════════════════════════════════════════════════════════════════
   TechErrorClear — Theme UI v3
   Modes: tri (default - Red/Yellow/Blue + 3 dragons), dark (navy/cyan), light (cool blue/white)
   Switcher: bottom-right pill — ☀ Light | ☾ Dark | 🎨 Tri-Color
   ════════════════════════════════════════════════════════════════════ */

/* ── 1. LIGHT THEME (cool glass) ───────────────────────────────── */
:root,
html[data-theme="light"] {
    color-scheme: light;

    --bg:            #eef4fb;
    --surface:       rgba(255, 255, 255, .68);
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

/* ── 2. DARK THEME (navy + cyan) ───────────────────────────────── */
html[data-theme="dark"] {
    color-scheme: dark;

    --bg:            #060c1a;
    --surface:       rgba(12, 24, 44, .62);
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

/* ── 3. TRI-COLOR DRAGON THEME (default: Red + Yellow + Blue) ──── */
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

    --shadow-sm:     0 1px 2px rgba(0, 0, 0, .45), 0 4px 14px rgba(0, 0, 0, .35);
    --shadow:        0 10px 32px rgba(0, 0, 0, .55), 0 0 28px rgba(255, 46, 99, .12);
    --shadow-lg:     0 24px 68px rgba(0, 0, 0, .68);
}

/* ── 4. Base styles ────────────────────────────────────────────── */
body {
    margin: 0;
    background: var(--bg) !important;
    color: var(--ink) !important;
    font-family: var(--font-sans);
    overflow-x: hidden;
    transition: background-color .35s ease, color .35s ease;
}
::selection { background: rgba(56, 189, 248, .35); color: var(--ink); }
html[data-theme="tri"] ::selection { background: rgba(255, 214, 10, .35); color: #08040f; }

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(100, 116, 139, .40); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: rgba(56, 189, 248, .55); }
html[data-theme="tri"] ::-webkit-scrollbar-track { background: #05020c; }
html[data-theme="tri"] ::-webkit-scrollbar-thumb {
    background: linear-gradient(180deg, #ff2e63, #ffd60a, #0084ff);
}

h1, h2, h3, h4, .brand-name, .section-title, .card-title, .page-title { color: var(--ink) !important; }
p, .section-text, .card-text, .prose, .prose p, .step-text { color: var(--ink-soft) !important; }
a { color: var(--accent-strong); }
a:hover { color: var(--accent); }
.eyebrow { color: var(--accent-strong) !important; }

/* ── 5. Animated background ────────────────────────────────────── */
.tech-bg {
    position: fixed;
    inset: 0;
    z-index: -1;
    overflow: hidden;
    pointer-events: none;
    background: var(--bg);
    transition: background-color .35s ease;
}

.tech-blob {
    position: absolute;
    border-radius: 50%;
    filter: blur(90px);
    opacity: .52;
    will-change: transform;
}
.tech-blob--1 {
    width: 520px; height: 520px;
    top: -12%; left: -12%;
    background: radial-gradient(circle, rgba(56, 189, 248, .75), transparent 70%);
    animation: triBlob1 22s ease-in-out infinite alternate;
}
.tech-blob--2 {
    width: 640px; height: 640px;
    bottom: -18%; right: -18%;
    background: radial-gradient(circle, rgba(99, 102, 241, .65), transparent 70%);
    animation: triBlob2 26s ease-in-out infinite alternate;
}
.tech-blob--3 {
    width: 480px; height: 480px;
    top: 42%; left: 46%;
    background: radial-gradient(circle, rgba(20, 184, 166, .55), transparent 70%);
    animation: triBlob3 24s ease-in-out infinite alternate;
}

/* Tri-color blobs */
html[data-theme="tri"] .tech-bg {
    background:
        radial-gradient(circle at 15% 20%, rgba(255, 46, 99, .22), transparent 45%),
        radial-gradient(circle at 85% 25%, rgba(255, 214, 10, .18), transparent 45%),
        radial-gradient(circle at 50% 90%, rgba(0, 132, 255, .25), transparent 55%),
        #06030f;
}
html[data-theme="tri"] .tech-blob { opacity: .78; filter: blur(85px); }
html[data-theme="tri"] .tech-blob--1 {
    background: radial-gradient(circle, rgba(255, 46, 99, .92), transparent 70%);
}
html[data-theme="tri"] .tech-blob--2 {
    background: radial-gradient(circle, rgba(0, 132, 255, .90), transparent 70%);
}
html[data-theme="tri"] .tech-blob--3 {
    background: radial-gradient(circle, rgba(255, 214, 10, .86), transparent 70%);
}

@keyframes triBlob1 {
    0%   { transform: translate(-6%, -5%) scale(1.0); }
    100% { transform: translate(16%, 18%) scale(1.18); }
}
@keyframes triBlob2 {
    0%   { transform: translate(5%, 8%) scale(1.05); }
    100% { transform: translate(-16%, -12%) scale(1.22); }
}
@keyframes triBlob3 {
    0%   { transform: translate(0%, 0%) scale(0.95); }
    100% { transform: translate(-10%, 14%) scale(1.14); }
}

.tech-grid {
    position: absolute;
    inset: 0;
    background-image:
        linear-gradient(rgba(15, 23, 42, .06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(15, 23, 42, .06) 1px, transparent 1px);
    background-size: 60px 60px;
    -webkit-mask-image: radial-gradient(ellipse at 50% 30%, black 25%, transparent 80%);
    mask-image: radial-gradient(ellipse at 50% 30%, black 25%, transparent 80%);
}
html[data-theme="dark"] .tech-grid {
    background-image:
        linear-gradient(rgba(56, 189, 248, .07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(56, 189, 248, .07) 1px, transparent 1px);
}
html[data-theme="tri"] .tech-grid {
    background-image:
        linear-gradient(rgba(255, 255, 255, .045) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, .045) 1px, transparent 1px);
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

/* ── 6. Header ─────────────────────────────────────────────────── */
.site-header {
    background: rgba(238, 244, 251, .78) !important;
    backdrop-filter: blur(18px) saturate(160%) !important;
    -webkit-backdrop-filter: blur(18px) saturate(160%) !important;
    border-bottom: 1px solid var(--border) !important;
    box-shadow: inset 0 -1px 0 rgba(14, 165, 233, .12) !important;
}
.site-header.is-scrolled {
    background: rgba(238, 244, 251, .94) !important;
    box-shadow: 0 4px 30px rgba(11, 18, 32, .12) !important;
}
html[data-theme="dark"] .site-header {
    background: rgba(6, 12, 26, .78) !important;
    border-bottom-color: rgba(56, 189, 248, .18) !important;
    box-shadow: inset 0 -1px 0 rgba(56, 189, 248, .18) !important;
}
html[data-theme="dark"] .site-header.is-scrolled {
    background: rgba(6, 12, 26, .94) !important;
    box-shadow: 0 4px 30px rgba(0, 0, 0, .50) !important;
}
html[data-theme="tri"] .site-header {
    background: rgba(10, 6, 20, .80) !important;
    border-bottom-color: rgba(255, 255, 255, .12) !important;
    box-shadow: inset 0 -1px 0 rgba(255, 214, 10, .18) !important;
}
html[data-theme="tri"] .site-header.is-scrolled {
    background: rgba(10, 6, 20, .95) !important;
    box-shadow: 0 4px 30px rgba(0, 0, 0, .60), 0 1px 0 rgba(255, 46, 99, .50) !important;
}

.brand { color: var(--ink) !important; }
.brand-name { color: var(--ink) !important; }
.brand-tagline { color: var(--muted) !important; }
html[data-theme="dark"] .brand-name,
html[data-theme="tri"] .brand-name { color: #ffffff !important; }

.brand-logo-mark {
    border-radius: 10px;
    box-shadow: 0 0 0 1.5px rgba(56, 189, 248, .35), 0 4px 14px rgba(56, 189, 248, .30) !important;
}
html[data-theme="tri"] .brand-logo-mark {
    box-shadow: 0 0 0 1.5px rgba(255, 214, 10, .55), 0 0 18px rgba(255, 46, 99, .45), 0 0 32px rgba(0, 132, 255, .35) !important;
}

.nav-link { color: var(--ink-soft) !important; }
.nav-link:hover,
.nav-link.is-active { color: var(--accent-strong) !important; }
.nav-link::after { background: var(--accent) !important; }
html[data-theme="tri"] .nav-link { color: #e9dcff !important; }
html[data-theme="tri"] .nav-link:hover,
html[data-theme="tri"] .nav-link.is-active { color: #ffd60a !important; }
html[data-theme="tri"] .nav-link::after {
    background: linear-gradient(90deg, #ff2e63, #ffd60a, #0084ff) !important;
}

.nav-toggle { background: var(--surface) !important; border-color: var(--border) !important; }
.nav-toggle-bar { background: var(--ink) !important; }
.nav-toggle::after { color: var(--ink) !important; }
html[data-theme="tri"] .nav-toggle {
    background: rgba(20, 12, 36, .78) !important;
    border-color: rgba(255, 255, 255, .22) !important;
}
html[data-theme="tri"] .nav-toggle-bar { background: #ffd60a !important; }
html[data-theme="tri"] .nav-toggle::after { color: #ffd60a !important; }

.nav-search input {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--ink) !important;
}
.nav-search input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(14, 165, 233, .20) !important;
}
html[data-theme="tri"] .nav-search input {
    background: rgba(20, 12, 36, .75) !important;
    border-color: rgba(255, 255, 255, .20) !important;
    color: #fff8f0 !important;
}
html[data-theme="tri"] .nav-search input:focus {
    border-color: #ffd60a !important;
    box-shadow: 0 0 0 3px rgba(255, 214, 10, .22), 0 0 20px rgba(0, 132, 255, .25) !important;
}
html[data-theme="tri"] .nav-search input::placeholder { color: #9b8bb8 !important; }
.nav-search button {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--ink-soft) !important;
}
html[data-theme="tri"] .nav-search button {
    background: rgba(20, 12, 36, .80) !important;
    border-color: rgba(255, 255, 255, .22) !important;
    color: #ffd60a !important;
}

/* ── 7. Buttons ────────────────────────────────────────────────── */
.btn-primary {
    background-image: linear-gradient(135deg, #0ea5e9 0%, #2563eb 100%) !important;
    background-color: transparent !important;
    background-size: 180% 180% !important;
    background-position: 0% 50% !important;
    color: #ffffff !important;
    box-shadow: 0 4px 20px rgba(14, 165, 233, .40) !important;
    transition: background-position .45s var(--ease), box-shadow .3s var(--ease), transform .15s var(--ease) !important;
}
.btn-primary:hover {
    background-position: 100% 50% !important;
    box-shadow: 0 8px 30px rgba(14, 165, 233, .60) !important;
    transform: translateY(-2px);
    color: #ffffff !important;
}
html[data-theme="tri"] .btn-primary {
    background-image: linear-gradient(135deg, #ff2e63 0%, #ffd60a 48%, #0084ff 100%) !important;
    background-size: 200% 200% !important;
    text-shadow: 0 1px 2px rgba(0, 0, 0, .45);
    box-shadow: 0 6px 26px rgba(255, 46, 99, .45), 0 0 22px rgba(0, 132, 255, .30) !important;
}
html[data-theme="tri"] .btn-primary:hover {
    box-shadow: 0 10px 34px rgba(255, 214, 10, .55), 0 0 28px rgba(0, 132, 255, .45) !important;
}

.btn-outline {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--ink) !important;
    backdrop-filter: blur(10px) saturate(140%);
    -webkit-backdrop-filter: blur(10px) saturate(140%);
}
.btn-outline:hover {
    border-color: var(--accent) !important;
    background: var(--accent-soft) !important;
    color: var(--accent-strong) !important;
}
html[data-theme="tri"] .btn-outline {
    background: rgba(20, 12, 36, .70) !important;
    border-color: rgba(255, 255, 255, .24) !important;
    color: #ffd60a !important;
}
html[data-theme="tri"] .btn-outline:hover {
    border-color: #ff2e63 !important;
    background: rgba(255, 46, 99, .18) !important;
    color: #ffffff !important;
    box-shadow: 0 0 22px rgba(255, 46, 99, .40) !important;
}

.btn-ghost {
    background: rgba(255, 255, 255, .10) !important;
    border-color: rgba(255, 255, 255, .45) !important;
    color: #ffffff !important;
    backdrop-filter: blur(8px);
}
html[data-theme="tri"] .btn-ghost {
    border-color: rgba(255, 214, 10, .60) !important;
    color: #ffd60a !important;
}
html[data-theme="tri"] .btn-ghost:hover {
    background: rgba(255, 214, 10, .22) !important;
    color: #ffffff !important;
}

/* ── 8. Hero ───────────────────────────────────────────────────── */
.hero { background: var(--dark) !important; position: relative; overflow: hidden; }
.hero::before {
    content: "";
    position: absolute;
    inset: 0;
    background:
        radial-gradient(circle at 18% 30%, rgba(56, 189, 248, .38), transparent 50%),
        radial-gradient(circle at 82% 70%, rgba(99, 102, 241, .34), transparent 52%),
        radial-gradient(circle at 50% 110%, rgba(20, 184, 166, .28), transparent 60%);
    animation: triHeroShift 10s ease-in-out infinite alternate;
    pointer-events: none;
}
html[data-theme="tri"] .hero { background: #05020c !important; }
html[data-theme="tri"] .hero::before {
    background:
        radial-gradient(circle at 18% 25%, rgba(255, 46, 99, .52), transparent 48%),
        radial-gradient(circle at 82% 30%, rgba(255, 214, 10, .44), transparent 48%),
        radial-gradient(circle at 50% 88%, rgba(0, 132, 255, .55), transparent 55%);
}
@keyframes triHeroShift {
    0%   { opacity: .82; transform: scale(1); }
    100% { opacity: 1;   transform: scale(1.10); }
}
.hero-inner { position: relative; z-index: 1; }
.hero .eyebrow {
    display: inline-block;
    padding: .32rem .9rem;
    border-radius: 999px;
    background: rgba(56, 189, 248, .16) !important;
    border: 1px solid rgba(56, 189, 248, .40) !important;
    color: #7dd3fc !important;
    font-size: .7rem;
    letter-spacing: .16em;
}
html[data-theme="tri"] .hero .eyebrow {
    background: rgba(255, 214, 10, .16) !important;
    border-color: rgba(255, 214, 10, .55) !important;
    color: #ffd60a !important;
}

.hero-title {
    color: #ffffff;
    background-image: linear-gradient(120deg, #ffffff 0%, #a5e4ff 45%, #ffffff 70%) !important;
    background-size: 220% 100% !important;
    -webkit-background-clip: text !important;
    background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    animation: triTitleShift 9s ease-in-out infinite alternate;
}
html[data-theme="tri"] .hero-title {
    background-image: linear-gradient(110deg, #ff2e63 0%, #ffd60a 35%, #38bdf8 68%, #ff2e63 100%) !important;
    background-size: 240% 100% !important;
}
@supports not ((-webkit-background-clip: text) or (background-clip: text)) {
    .hero-title { -webkit-text-fill-color: #fff !important; color: #fff !important; }
}
@keyframes triTitleShift {
    0%   { background-position: 0% 50%; }
    100% { background-position: 100% 50%; }
}
.hero-text { color: rgba(255, 255, 255, .88) !important; }
html[data-theme="tri"] .hero-text { color: #f0e4ff !important; }

/* ── 9. Page header / sections / CTA ───────────────────────────── */
.page-header {
    background:
        radial-gradient(circle at 25% 20%, rgba(56, 189, 248, .18), transparent 55%),
        radial-gradient(circle at 80% 80%, rgba(99, 102, 241, .14), transparent 55%),
        var(--bg) !important;
    border-bottom: 1px solid var(--border) !important;
}
html[data-theme="tri"] .page-header {
    background:
        radial-gradient(circle at 20% 25%, rgba(255, 46, 99, .28), transparent 52%),
        radial-gradient(circle at 80% 20%, rgba(255, 214, 10, .22), transparent 50%),
        radial-gradient(circle at 50% 95%, rgba(0, 132, 255, .30), transparent 55%),
        var(--bg) !important;
}
.section { background: transparent; }
.section--alt { background: rgba(255, 255, 255, .28) !important; }
html[data-theme="dark"] .section--alt { background: rgba(12, 24, 44, .35) !important; }
html[data-theme="tri"] .section--alt { background: rgba(255, 255, 255, .025) !important; }

/* ── 10. Glass cards / panels / forms ──────────────────────────── */
.card,
.panel,
.form-card,
.estimate-card,
.faq-item,
.step,
.rating-summary {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    backdrop-filter: blur(14px) saturate(140%) !important;
    -webkit-backdrop-filter: blur(14px) saturate(140%) !important;
    box-shadow: var(--shadow-sm) !important;
    color: var(--ink) !important;
}
.card { transition: transform .35s var(--ease), box-shadow .35s var(--ease), border-color .35s var(--ease); }
.card:hover {
    transform: translateY(-6px);
    border-color: var(--accent) !important;
    box-shadow: var(--shadow), 0 0 26px rgba(56, 189, 248, .18) !important;
}
html[data-theme="tri"] .card,
html[data-theme="tri"] .panel,
html[data-theme="tri"] .form-card,
html[data-theme="tri"] .estimate-card,
html[data-theme="tri"] .faq-item,
html[data-theme="tri"] .step,
html[data-theme="tri"] .rating-summary {
    background: rgba(18, 10, 34, .68) !important;
    border-color: rgba(255, 255, 255, .16) !important;
}
html[data-theme="tri"] .card:hover {
    border-color: #ffd60a !important;
    box-shadow: 0 14px 40px rgba(0, 0, 0, .55), 0 0 28px rgba(255, 46, 99, .30), 0 0 44px rgba(0, 132, 255, .22) !important;
}

.panel--soft { background: var(--accent-soft) !important; }
html[data-theme="tri"] .panel--soft {
    background: rgba(0, 132, 255, .14) !important;
    border-color: rgba(0, 132, 255, .42) !important;
}
.price { color: var(--ink) !important; }
html[data-theme="tri"] .price { color: #ffd60a !important; }
.duration { color: var(--muted) !important; }
html[data-theme="tri"] .duration { color: #7dd3fc !important; }
.value-number { color: var(--accent) !important; }
html[data-theme="tri"] .value-number { color: #ff2e63 !important; }
.media-placeholder {
    background: linear-gradient(135deg, rgba(56, 189, 248, .20) 0%, rgba(99, 102, 241, .16) 55%, rgba(20, 184, 166, .20) 100%) !important;
    color: var(--accent-strong) !important;
}
html[data-theme="tri"] .media-placeholder {
    background: linear-gradient(135deg, rgba(255, 46, 99, .30), rgba(255, 214, 10, .26), rgba(0, 132, 255, .30)) !important;
    color: #fff8f0 !important;
}

/* ── 11. Chips / steps / FAQ / lists ───────────────────────────── */
.chip {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--ink-soft) !important;
    backdrop-filter: blur(8px);
}
.chip.is-active {
    background: linear-gradient(135deg, #0ea5e9, #2563eb) !important;
    border-color: transparent !important;
    color: #fff !important;
    box-shadow: 0 4px 16px rgba(14, 165, 233, .35) !important;
}
html[data-theme="tri"] .chip {
    background: rgba(20, 12, 36, .68) !important;
    border-color: rgba(255, 255, 255, .22) !important;
    color: #e9dcff !important;
}
html[data-theme="tri"] .chip.is-active {
    background: linear-gradient(135deg, #ff2e63, #ffd60a 50%, #0084ff) !important;
    color: #08040f !important;
    font-weight: 700;
    box-shadow: 0 4px 20px rgba(255, 46, 99, .45) !important;
}

.step-number {
    background: linear-gradient(135deg, #0ea5e9, #2563eb) !important;
    color: #fff !important;
    box-shadow: 0 4px 14px rgba(14, 165, 233, .40) !important;
}
html[data-theme="tri"] .step-number {
    background: linear-gradient(135deg, #ff2e63, #ffd60a 50%, #0084ff) !important;
    color: #08040f !important;
    font-weight: 800;
    box-shadow: 0 4px 18px rgba(0, 132, 255, .45) !important;
}

.faq-item summary { color: var(--ink) !important; }
.faq-item summary::after { color: var(--accent) !important; }
html[data-theme="tri"] .faq-item summary::after { color: #ffd60a !important; }

.info-label { color: var(--muted) !important; }
html[data-theme="tri"] .info-label { color: #ffd60a !important; }
.info-value a { color: var(--accent-strong) !important; }
.check-list li::before { background: var(--accent) !important; }
html[data-theme="tri"] .check-list li::before {
    background: linear-gradient(135deg, #ff2e63, #ffd60a) !important;
}

/* ── 12. Inputs ────────────────────────────────────────────────── */
.field input,
.field select,
.field textarea,
.search-page-form input {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    color: var(--ink) !important;
}
.field input:focus,
.field select:focus,
.field textarea:focus,
.search-page-form input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(14, 165, 233, .20), 0 0 18px rgba(14, 165, 233, .14) !important;
}
html[data-theme="tri"] .field input,
html[data-theme="tri"] .field select,
html[data-theme="tri"] .field textarea,
html[data-theme="tri"] .search-page-form input {
    background: rgba(14, 8, 28, .78) !important;
    border-color: rgba(255, 255, 255, .20) !important;
    color: #fff8f0 !important;
}
html[data-theme="tri"] .field input:focus,
html[data-theme="tri"] .field select:focus,
html[data-theme="tri"] .field textarea:focus,
html[data-theme="tri"] .search-page-form input:focus {
    border-color: #ffd60a !important;
    box-shadow: 0 0 0 3px rgba(255, 214, 10, .24), 0 0 22px rgba(0, 132, 255, .28) !important;
}

.rating-option { background: var(--surface) !important; border-color: var(--border) !important; }
.rating-option:has(input:checked) {
    background: var(--accent-soft) !important;
    border-color: var(--accent) !important;
}
html[data-theme="tri"] .rating-option {
    background: rgba(20, 12, 36, .68) !important;
    border-color: rgba(255, 255, 255, .20) !important;
}
html[data-theme="tri"] .rating-option:has(input:checked) {
    background: linear-gradient(135deg, rgba(255, 46, 99, .28), rgba(255, 214, 10, .28)) !important;
    border-color: #ffd60a !important;
}
.rating-option:has(input:checked) .rating-star { color: var(--accent) !important; }
html[data-theme="tri"] .rating-option:has(input:checked) .rating-star { color: #ffd60a !important; }
.stars-fill { color: #fbbf24 !important; }
.stars-base, .rating-star { color: rgba(100, 116, 139, .30) !important; }
html[data-theme="dark"] .stars-base, html[data-theme="dark"] .rating-star { color: rgba(255, 255, 255, .18) !important; }
html[data-theme="tri"] .stars-base, html[data-theme="tri"] .rating-star { color: rgba(255, 255, 255, .20) !important; }

.review-reply {
    background: var(--accent-soft) !important;
    border-left: 3px solid var(--accent) !important;
}
html[data-theme="tri"] .review-reply {
    background: rgba(0, 132, 255, .16) !important;
    border-left-color: #0084ff !important;
}
.review-reply-label { color: var(--accent-strong) !important; }
html[data-theme="tri"] .review-reply-label { color: #7dd3fc !important; }

/* ── 13. Messages ──────────────────────────────────────────────── */
.message-success { background: #eef7f1 !important; border-color: #c3e3cf !important; color: #2f7d52 !important; }
.message-error   { background: #fdf0ef !important; border-color: #f0c9c5 !important; color: #b3392f !important; }
.message-warning { background: #fdf6e6 !important; border-color: #f0dfb4 !important; color: #a97518 !important; }
.message-info    { background: #eef4fb !important; border-color: #c8dcf2 !important; color: #2a5b96 !important; }
html[data-theme="dark"] .message-success { background: rgba(34, 197, 94, .15) !important; border-color: rgba(34, 197, 94, .40) !important; color: #86efac !important; }
html[data-theme="dark"] .message-error   { background: rgba(255, 46, 99, .18) !important; border-color: rgba(255, 46, 99, .48) !important; color: #fda4af !important; }
html[data-theme="dark"] .message-warning { background: rgba(255, 214, 10, .16) !important; border-color: rgba(255, 214, 10, .44) !important; color: #fde047 !important; }
html[data-theme="dark"] .message-info    { background: rgba(0, 132, 255, .16) !important; border-color: rgba(0, 132, 255, .44) !important; color: #7dd3fc !important; }
html[data-theme="tri"] .message-success { background: rgba(34, 197, 94, .18) !important; border-color: rgba(34, 197, 94, .48) !important; color: #86efac !important; }
html[data-theme="tri"] .message-error   { background: rgba(255, 46, 99, .20) !important; border-color: rgba(255, 46, 99, .52) !important; color: #fda4af !important; }
html[data-theme="tri"] .message-warning { background: rgba(255, 214, 10, .18) !important; border-color: rgba(255, 214, 10, .48) !important; color: #fde047 !important; }
html[data-theme="tri"] .message-info    { background: rgba(0, 132, 255, .18) !important; border-color: rgba(0, 132, 255, .48) !important; color: #7dd3fc !important; }

/* ── 14. CTA band & footer ─────────────────────────────────────── */
.cta-band {
    background: linear-gradient(135deg, #071225, #0a1730 50%, #071225) !important;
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
html[data-theme="tri"] .cta-band {
    background: linear-gradient(135deg, #05020c 0%, #120626 45%, #05020c 100%) !important;
    border-top: 1px solid rgba(255, 255, 255, .10);
    border-bottom: 1px solid rgba(255, 255, 255, .10);
}
html[data-theme="tri"] .cta-band::before {
    background:
        radial-gradient(circle at 25% 50%, rgba(255, 46, 99, .42), transparent 50%),
        radial-gradient(circle at 75% 50%, rgba(0, 132, 255, .42), transparent 50%),
        radial-gradient(circle at 50% 95%, rgba(255, 214, 10, .35), transparent 50%);
}
@keyframes ctaPulse { 0% { opacity: .72; } 100% { opacity: 1; } }
.cta-title { color: #ffffff !important; }
.cta-text { color: rgba(255, 255, 255, .82) !important; }
html[data-theme="tri"] .cta-text { color: #e9d8ff !important; }

.site-footer {
    background: linear-gradient(180deg, #030814, #050b1a) !important;
    border-top: 1px solid rgba(56, 189, 248, .14) !important;
    color: rgba(255, 255, 255, .74) !important;
}
html[data-theme="tri"] .site-footer {
    background: linear-gradient(180deg, #04020a, #0a0518) !important;
    border-top-color: rgba(255, 255, 255, .12) !important;
    color: #cbbbe6 !important;
}
html[data-theme="tri"] .footer-heading { color: #ffd60a !important; }
html[data-theme="tri"] .footer-text { color: #b7a6d4 !important; }
html[data-theme="tri"] .footer-links a,
html[data-theme="tri"] .footer-contact a,
html[data-theme="tri"] .social-list a { color: #d8c8f0 !important; }
html[data-theme="tri"] .footer-bottom { color: #9b8bb8 !important; }

/* ── 15. Theme switcher pill ───────────────────────────────────── */
.theme-switcher {
    position: fixed;
    right: 16px;
    bottom: 16px;
    z-index: 60;
    display: flex !important;
    gap: 4px;
    padding: 4px;
    background: rgba(255, 255, 255, .75) !important;
    border: 1px solid rgba(15, 23, 42, .12) !important;
    border-radius: 999px;
    backdrop-filter: blur(16px) saturate(160%) !important;
    -webkit-backdrop-filter: blur(16px) saturate(160%) !important;
    box-shadow: 0 10px 30px rgba(11, 18, 32, .16) !important;
}
html[data-theme="dark"] .theme-switcher {
    background: rgba(12, 24, 44, .78) !important;
    border-color: rgba(56, 189, 248, .25) !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, .45) !important;
}
html[data-theme="tri"] .theme-switcher {
    background: rgba(18, 10, 34, .84) !important;
    border-color: rgba(255, 255, 255, .22) !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, .55), 0 0 20px rgba(255, 46, 99, .22) !important;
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
    transition: background-color .2s var(--ease), color .2s var(--ease), transform .15s var(--ease);
}
.theme-switcher button:hover { color: var(--ink); background: var(--accent-soft); }
.theme-switcher button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.theme-switcher svg { width: 18px; height: 18px; display: block; }

/* Active states per theme */
.theme-switcher button[data-theme-set="light"][aria-pressed="true"] {
    background: linear-gradient(135deg, #0ea5e9, #2563eb);
    color: #fff;
}
.theme-switcher button[data-theme-set="dark"][aria-pressed="true"] {
    background: #38bdf8;
    color: #04121f;
}
.theme-switcher button[data-theme-set="tri"][aria-pressed="true"] {
    background: linear-gradient(135deg, #ff2e63 0%, #ffd60a 50%, #0084ff 100%);
    color: #08040f;
    box-shadow: 0 0 18px rgba(255, 46, 99, .55), 0 0 26px rgba(0, 132, 255, .45);
}

@media (max-width: 480px) {
    .theme-switcher { right: 12px; bottom: 12px; }
    .theme-switcher button { width: 34px; height: 34px; }
}
@media print { .theme-switcher, .tech-bg, .wa-float { display: none !important; } }
'''
css_p = ROOT / 'static' / 'css' / 'tech-ui.css'
css_p.write_text(TECH_CSS, encoding='utf-8')
print("OK: rewrote static/css/tech-ui.css (Light + Dark + Tri-Color + Switcher UI)")

# ═══════════════════════════════════════════════════════════════════
# 2. static/js/tech-bg.js — 3 dragons in 'tri', particles in 'light'/'dark'
# ═══════════════════════════════════════════════════════════════════
TECH_JS = r'''(function () {
    'use strict';
    var canvas = document.querySelector('.tech-canvas');
    if (!canvas) return;

    var ctx = canvas.getContext('2d');
    var w = 0, h = 0, dpr = 1;
    var running = true;
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var mode = 'tri'; // 'tri' | 'dark' | 'light'

    var TRI_COLORS = [
        { main: '#ff2e63', rgb: [255, 46, 99],  wing: 'rgba(255, 46, 99, 0.26)' },
        { main: '#ffd60a', rgb: [255, 214, 10], wing: 'rgba(255, 214, 10, 0.24)' },
        { main: '#0084ff', rgb: [0, 132, 255],  wing: 'rgba(0, 132, 255, 0.28)' }
    ];
    var ACCENT = { rgb: [56, 189, 248] };

    var dragons = [
        { color: TRI_COLORS[0], t: 0.4,  speed: 0.011,  ax: 0.36, ay: 0.27, cx: 0.50, cy: 0.44, phase: 0.0, x: 0, y: 0, px: 0, py: 0, angle: 0, scale: 1.0,  emberAcc: 0 },
        { color: TRI_COLORS[1], t: 2.6,  speed: 0.0095, ax: 0.34, ay: 0.24, cx: 0.52, cy: 0.50, phase: 1.8, x: 0, y: 0, px: 0, py: 0, angle: 0, scale: 0.92, emberAcc: 0 },
        { color: TRI_COLORS[2], t: 4.7,  speed: 0.0105, ax: 0.39, ay: 0.29, cx: 0.48, cy: 0.47, phase: 3.6, x: 0, y: 0, px: 0, py: 0, angle: 0, scale: 0.96, emberAcc: 0 }
    ];

    var embers = [];
    var particles = [];

    function updateMode() {
        var t = document.documentElement.getAttribute('data-theme') || 'tri';
        mode = (t === 'light' || t === 'dark' || t === 'tri') ? t : 'tri';
        ACCENT.rgb = (mode === 'dark') ? [56, 189, 248] : [14, 165, 233];
    }

    function resize() {
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        w = canvas.clientWidth || window.innerWidth;
        h = canvas.clientHeight || window.innerHeight;
        canvas.width = Math.floor(w * dpr);
        canvas.height = Math.floor(h * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        var mobile = w < 768;
        dragons.forEach(function (d) {
            d.scaleBase = (mobile ? 0.50 : 0.86) * d.scale;
            if (!d.px) {
                d.x = w * d.cx + Math.cos(d.t) * w * d.ax;
                d.y = h * d.cy + Math.sin(d.t * 2) * h * d.ay;
                d.px = d.x; d.py = d.y;
            }
        });

        var target = mobile ? 16 : Math.min(46, Math.round((w * h) / 32000));
        while (particles.length < target) particles.push(spawnParticle());
        particles.length = target;
    }

    function spawnParticle() {
        return {
            x: Math.random() * w,
            y: Math.random() * h,
            vx: (Math.random() - 0.5) * 0.30,
            vy: (Math.random() - 0.5) * 0.30,
            r: 1.3 + Math.random() * 1.8,
            phase: Math.random() * Math.PI * 2
        };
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

        // Far wing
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

        // Tail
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

        // Body
        ctx.beginPath();
        ctx.moveTo(58, -12);
        ctx.bezierCurveTo(34, -2, 6, -2, -34, 5);
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 22;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.30)';
        ctx.lineWidth = 5;
        ctx.stroke();

        // Dorsal spines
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

        // Neck & Head
        ctx.beginPath();
        ctx.moveTo(46, -12);
        ctx.quadraticCurveTo(72, -26, 96, -24);
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 15;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.28)';
        ctx.lineWidth = 3.5;
        ctx.stroke();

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

        // Jaw
        ctx.beginPath();
        ctx.moveTo(118, -19);
        ctx.lineTo(130, -14);
        ctx.strokeStyle = c.main;
        ctx.lineWidth = 2.4;
        ctx.stroke();

        // Near wing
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
                var diff = target - d.angle;
                while (diff > Math.PI) diff -= Math.PI * 2;
                while (diff < -Math.PI) diff += Math.PI * 2;
                d.angle += diff * 0.12;
            }
            d.scaleBase = (mobile ? 0.50 : 0.86) * d.scale;

            d.emberAcc += dt / 16.67;
            if (d.emberAcc > (mobile ? 3.4 : 2.1)) {
                d.emberAcc = 0;
                var cosA = Math.cos(d.angle), sinA = Math.sin(d.angle);
                var dir = Math.cos(d.angle) < 0 ? -1 : 1;
                var tx = -170 * d.scaleBase * cosA;
                var ty = -170 * d.scaleBase * sinA + (40 * d.scaleBase * dir);
                spawnEmber(d.x + tx * 0.45, d.y + ty * 0.45, d.color.rgb, -cosA * 0.5, -sinA * 0.5, 2.4);
                var mx = 122 * d.scaleBase * cosA;
                var my = 122 * d.scaleBase * sinA - 22 * d.scaleBase * dir;
                spawnEmber(d.x + mx, d.y + my, d.color.rgb, cosA * 1.1, sinA * 1.1, 2.0);
            }
        });
    }

    function drawParticles() {
        var maxDist = w < 768 ? 110 : 140;
        var maxD2 = maxDist * maxDist;
        var c = ACCENT.rgb;
        var i, j;

        for (i = 0; i < particles.length; i++) {
            var p = particles[i];
            p.x += p.vx; p.y += p.vy;
            if (p.x < -24) p.x = w + 24;
            else if (p.x > w + 24) p.x = -24;
            if (p.y < -24) p.y = h + 24;
            else if (p.y > h + 24) p.y = -24;
        }

        ctx.globalCompositeOperation = 'lighter';

        for (i = 0; i < particles.length; i++) {
            var a = particles[i];
            for (j = i + 1; j < particles.length; j++) {
                var b = particles[j];
                var dx = a.x - b.x, dy = a.y - b.y;
                var d2 = dx * dx + dy * dy;
                if (d2 < maxD2) {
                    var alpha = (1 - Math.sqrt(d2) / maxDist) * 0.34;
                    ctx.strokeStyle = 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + alpha + ')';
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
            grd.addColorStop(0, 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',.22)');
            grd.addColorStop(1, 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',0)');
            ctx.fillStyle = grd;
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, glowR, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (0.55 + pulse * 0.35) + ')';
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, pt.r, 0, Math.PI * 2);
            ctx.fill();
        }
    }

    var last = performance.now();
    function frame(now) {
        if (!running) return;
        var dt = Math.min(now - last, 50);
        last = now;
        var time = now / 1000;

        ctx.clearRect(0, 0, w, h);

        if (mode === 'tri') {
            // Ambient tri-color glows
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

            ctx.globalCompositeOperation = 'lighter';
            // Embers
            for (var i = embers.length - 1; i >= 0; i--) {
                var e = embers[i];
                e.x += e.vx; e.y += e.vy; e.life -= e.decay;
                if (e.life <= 0) { embers.splice(i, 1); continue; }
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

            updateDragons(dt);
            for (var d = 0; d < dragons.length; d++) drawDragon(dragons[d], time);
        } else {
            drawParticles();
        }

        ctx.globalCompositeOperation = 'source-over';
        requestAnimationFrame(frame);
    }

    try {
        updateMode();
        var obs = new MutationObserver(function () {
            updateMode();
            if (reduced) { ctx.clearRect(0, 0, w, h); if (mode === 'tri') dragons.forEach(function (d) { drawDragon(d, 1.2); }); }
        });
        obs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    } catch (e) {}

    resize();
    window.addEventListener('resize', resize);
    document.addEventListener('visibilitychange', function () {
        running = !document.hidden;
        if (running) { last = performance.now(); requestAnimationFrame(frame); }
    });

    if (reduced) {
        ctx.clearRect(0, 0, w, h);
        if (mode === 'tri') dragons.forEach(function (d) { drawDragon(d, 1.2); });
        else drawParticles();
    } else {
        requestAnimationFrame(frame);
    }
})();
'''
js_p = ROOT / 'static' / 'js' / 'tech-bg.js'
js_p.write_text(TECH_JS, encoding='utf-8')
print("OK: rewrote static/js/tech-bg.js (dragons in tri, particles in light/dark)")

# ═══════════════════════════════════════════════════════════════════
# 3. templates/business/base.html — restore anti-flash + switcher DOM/JS
# ═══════════════════════════════════════════════════════════════════
base_p = ROOT / 'templates' / 'business' / 'base.html'
base = base_p.read_text(encoding='utf-8')

# Ensure html data-theme="tri"
base = re.sub(r'<html\b[^>]*>', '<html lang="en" data-theme="tri">', base, count=1)

# Remove any existing theme-switcher DOM/scripts to avoid duplication
base = re.sub(
    r'\s*<div class="theme-switcher".*?</div>\s*<script>\s*\(function \(\) \{.*?theme-switcher.*?</script>',
    '',
    base,
    count=1,
    flags=re.DOTALL
)
base = re.sub(r'\s*<div class="theme-switcher"[^>]*>.*?</div>', '', base, count=1, flags=re.DOTALL)
# Remove leftover switcher inline script if it didn't match the combined regex
if 'function paint(mode)' in base:
    base = re.sub(r'<script>\s*\(function \(\) \{\s*var root = document\.documentElement;.*?function paint\(mode\).*?</script>', '', base, count=1, flags=re.DOTALL)

# Remove old anti-flash script if present
base = re.sub(r'\s*<script>\(function\(\)\{try\{var t=localStorage\.getItem\(\'tec-theme\'\).*?</script>', '', base, count=1, flags=re.DOTALL)

# Add anti-flash script before </head>
anti_flash = (
    "    <script>(function(){try{var t=localStorage.getItem('tec-theme')||'tri';"
    "if(t!=='light'&&t!=='dark'&&t!=='tri')t='tri';"
    "document.documentElement.setAttribute('data-theme',t);}"
    "catch(e){document.documentElement.setAttribute('data-theme','tri');}})();</script>\n"
)
if "localStorage.getItem('tec-theme')" not in base:
    base = base.replace('</head>', anti_flash + '</head>', 1)
    print("OK: inserted anti-flash script (default tri)")

# Add switcher DOM + JS before </body>
switcher = r'''    <div class="theme-switcher" role="group" aria-label="Theme">
        <button type="button" data-theme-set="light" aria-label="Light theme" title="Light">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"/></svg>
        </button>
        <button type="button" data-theme-set="dark" aria-label="Dark theme" title="Dark">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg>
        </button>
        <button type="button" data-theme-set="tri" aria-label="Tri-Color Dragon theme" title="Tri-Color (Red / Yellow / Blue)">
            <svg viewBox="0 0 24 24" aria-hidden="true">
                <circle cx="8" cy="9" r="4.5" fill="#ff2e63"/>
                <circle cx="16" cy="9" r="4.5" fill="#ffd60a" fill-opacity="0.92"/>
                <circle cx="12" cy="16" r="4.5" fill="#0084ff" fill-opacity="0.92"/>
            </svg>
        </button>
    </div>
    <script>
    (function () {
      var root = document.documentElement;
      var KEY = 'tec-theme';
      var modes = ['light', 'dark', 'tri'];
      var btns = document.querySelectorAll('.theme-switcher [data-theme-set]');
      if (!btns.length) return;

      function current() {
        var t = root.getAttribute('data-theme');
        return modes.indexOf(t) >= 0 ? t : 'tri';
      }
      function paint(mode) {
        for (var i = 0; i < btns.length; i++) {
          var m = btns[i].getAttribute('data-theme-set');
          btns[i].setAttribute('aria-pressed', m === mode ? 'true' : 'false');
        }
      }
      function apply(mode) {
        if (modes.indexOf(mode) < 0) mode = 'tri';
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

if 'class="theme-switcher"' not in base:
    base = base.replace('</body>', switcher + '</body>', 1)
    print("OK: inserted theme-switcher DOM + JS before </body>")

# Ensure tech-bg canvas/blobs DOM exists
if 'class="tech-bg"' not in base:
    bg_dom = '''    <div class="tech-bg" aria-hidden="true">
        <span class="tech-blob tech-blob--1"></span>
        <span class="tech-blob tech-blob--2"></span>
        <span class="tech-blob tech-blob--3"></span>
        <div class="tech-grid"></div>
        <canvas class="tech-canvas"></canvas>
    </div>
'''
    base = base.replace('<body>', '<body>\n' + bg_dom, 1)
    print("OK: inserted tech-bg DOM")

# Ensure CSS & JS links exist
if 'css/tech-ui.css' not in base:
    base = base.replace(
        '<link rel="stylesheet" href="{% static \'css/style.css\' %}">',
        '<link rel="stylesheet" href="{% static \'css/style.css\' %}">\n    <link rel="stylesheet" href="{% static \'css/tech-ui.css\' %}">',
        1
    )
if 'js/tech-bg.js' not in base:
    base = base.replace(
        '</body>',
        '    <script src="{% static \'js/tech-bg.js\' %}" defer></script>\n</body>',
        1
    )

base_p.write_text(base, encoding='utf-8')
print("OK: updated templates/business/base.html")

# ═══════════════════════════════════════════════════════════════════
# 4. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
css2 = css_p.read_text(encoding='utf-8')
js2 = js_p.read_text(encoding='utf-8')
base2 = base_p.read_text(encoding='utf-8')

print("css: light/dark/tri tokens     :", 'html[data-theme="light"]' in css2 and 'html[data-theme="dark"]' in css2 and 'html[data-theme="tri"]' in css2)
print("css: switcher visible          :", '.theme-switcher {' in css2 and 'display: flex !important;' in css2)
print("css: tri button active gradient:", 'data-theme-set="tri"][aria-pressed="true"]' in css2)
print("js:  mode variable             :", "var mode = 'tri';" in js2)
print("js:  3 dragons                 :", 'var dragons = [' in js2 and js2.count('color: TRI_COLORS[') == 3)
print("js:  particles for light/dark  :", 'function drawParticles()' in js2)
print("base: html data-theme=tri      :", '<html lang="en" data-theme="tri">' in base2)
print("base: anti-flash default tri   :", "||'tri'" in base2)
print("base: switcher DOM present     :", 'class="theme-switcher"' in base2)
print("base: 3 theme buttons          :", base2.count('data-theme-set='))
print("base: tech-bg DOM              :", 'class="tech-canvas"' in base2)
print("base: tech-ui.css linked       :", 'css/tech-ui.css' in base2)
print("base: tech-bg.js linked        :", 'js/tech-bg.js' in base2)
print("\n=== DONE ===")
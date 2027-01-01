"""fix_dragon_perf.py - optimise Tri-Color dragon canvas + remove heavy backdrop filters."""
from pathlib import Path
import sys

ROOT = Path(r'C:\Users\kulas\OneDrive\Desktop\my_professional_site')
if not ROOT.exists():
    print(f"ERROR: {ROOT} not found")
    sys.exit(1)

print(f"Project root: {ROOT}\n")

# ═══════════════════════════════════════════════════════════════════
# 1. Optimised static/js/tech-bg.js
# ═══════════════════════════════════════════════════════════════════
TECH_JS = r'''(function () {
    'use strict';
    var canvas = document.querySelector('.tech-canvas');
    if (!canvas) return;
    var ctx = canvas.getContext('2d');
    if (!ctx) return;

    var w = 0, h = 0, dpr = 1;
    var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var mode = 'tri';

    var TRI = [
        { main: '#ff2e63', rgb: [255, 46, 99],  wing: 'rgba(255,46,99,0.22)' },
        { main: '#ffd60a', rgb: [255, 214, 10], wing: 'rgba(255,214,10,0.20)' },
        { main: '#0084ff', rgb: [0, 132, 255],  wing: 'rgba(0,132,255,0.24)' }
    ];
    var ACCENT = { rgb: [56, 189, 248] };

    // Pre-rendered soft aura sprite per dragon (drawn once, blitted per frame)
    function makeAura(rgb) {
        var s = 160;
        var c = document.createElement('canvas');
        c.width = s; c.height = s;
        var g = c.getContext('2d');
        var grd = g.createRadialGradient(s / 2, s / 2, 0, s / 2, s / 2, s / 2);
        grd.addColorStop(0, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.30)');
        grd.addColorStop(0.55, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.10)');
        grd.addColorStop(1, 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0)');
        g.fillStyle = grd;
        g.fillRect(0, 0, s, s);
        return c;
    }

    var dragons = [
        { ci: 0, t: 0.4, speed: 0.011,  ax: 0.36, ay: 0.27, cx: 0.50, cy: 0.44, phase: 0.0, scale: 1.0 },
        { ci: 1, t: 2.6, speed: 0.0095, ax: 0.34, ay: 0.24, cx: 0.52, cy: 0.50, phase: 1.8, scale: 0.92 },
        { ci: 2, t: 4.7, speed: 0.0105, ax: 0.39, ay: 0.29, cx: 0.48, cy: 0.47, phase: 3.6, scale: 0.96 }
    ].map(function (d) {
        var col = TRI[d.ci];
        return {
            col: col, aura: makeAura(col.rgb),
            t: d.t, speed: d.speed, ax: d.ax, ay: d.ay, cx: d.cx, cy: d.cy,
            phase: d.phase, scale: d.scale,
            x: 0, y: 0, px: 0, py: 0, angle: 0, scaleBase: 0.86, emberAcc: 0
        };
    });

    var embers = [];
    var MAX_EMBERS = 70;
    var particles = [];

    function updateMode() {
        var t = document.documentElement.getAttribute('data-theme') || 'tri';
        mode = (t === 'light' || t === 'dark' || t === 'tri') ? t : 'tri';
        ACCENT.rgb = (mode === 'dark') ? [56, 189, 248] : [14, 165, 233];
        if (mode !== 'tri') embers.length = 0;
    }

    function calcDpr() {
        var raw = Math.min(window.devicePixelRatio || 1, 2);
        var cw = canvas.clientWidth || window.innerWidth;
        var ch = canvas.clientHeight || window.innerHeight;
        var maxPixels = 2400000;
        if (cw * ch > 0) {
            var maxDpr = Math.sqrt(maxPixels / (cw * ch));
            if (raw > maxDpr) raw = Math.max(1, maxDpr);
        }
        return raw;
    }

    function resize() {
        w = canvas.clientWidth || window.innerWidth;
        h = canvas.clientHeight || window.innerHeight;
        dpr = calcDpr();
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

        var target = mobile ? 10 : Math.min(28, Math.round((w * h) / 48000));
        while (particles.length < target) particles.push(spawnParticle());
        particles.length = target;
    }

    function spawnParticle() {
        return {
            x: Math.random() * w, y: Math.random() * h,
            vx: (Math.random() - 0.5) * 0.30,
            vy: (Math.random() - 0.5) * 0.30,
            r: 1.3 + Math.random() * 1.8,
            phase: Math.random() * Math.PI * 2
        };
    }

    function spawnEmber(x, y, rgb, vx, vy, size) {
        if (embers.length >= MAX_EMBERS) embers.shift();
        embers.push({
            x: x, y: y,
            vx: vx + (Math.random() - 0.5) * 0.5,
            vy: vy + (Math.random() - 0.5) * 0.5,
            life: 1,
            decay: 0.018 + Math.random() * 0.016,
            size: size * (0.6 + Math.random() * 0.9),
            rgb: rgb
        });
    }

    function drawDragon(d, time) {
        var col = d.col;
        var rgb = col.rgb;
        var wFlap = Math.sin(time * 5.2 + d.phase);
        var tailWave = Math.sin(time * 2.4 + d.phase);
        var s = d.scaleBase;

        ctx.save();
        ctx.translate(d.x, d.y);
        ctx.rotate(d.angle);
        if (Math.cos(d.angle) < 0) ctx.scale(1, -1);
        ctx.scale(s, s);

        // Aura — pre-rendered sprite, one blit
        ctx.drawImage(d.aura, -130, -140, 260, 260);

        ctx.lineCap = 'round';
        ctx.lineJoin = 'round';

        // Far wing
        var fTipY = -100 - wFlap * 40;
        var fMidY = -58 - wFlap * 22;
        ctx.beginPath();
        ctx.moveTo(6, -10);
        ctx.quadraticCurveTo(-44, fMidY, 6, fTipY);
        ctx.quadraticCurveTo(52, fMidY, 36, -8);
        ctx.closePath();
        ctx.fillStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.14)';
        ctx.fill();
        ctx.strokeStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',0.55)';
        ctx.lineWidth = 2;
        ctx.stroke();

        // Tail
        var ty1 = 16 + tailWave * 12;
        var ty2 = 30 - tailWave * 18;
        var ty3 = 42 + tailWave * 14;
        var ty4 = 50 - tailWave * 12;
        ctx.beginPath();
        ctx.moveTo(-32, 4);
        ctx.quadraticCurveTo(-80, ty1, -128, ty2);
        ctx.quadraticCurveTo(-176, ty3, -220, ty4);
        ctx.strokeStyle = col.main;
        ctx.lineWidth = 9;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.22)';
        ctx.lineWidth = 2;
        ctx.stroke();

        // Tail fin
        ctx.beginPath();
        ctx.moveTo(-212, ty4 - 2);
        ctx.lineTo(-244, ty4 - 15);
        ctx.lineTo(-232, ty4 + 4);
        ctx.lineTo(-246, ty4 + 17);
        ctx.closePath();
        ctx.fillStyle = col.main;
        ctx.fill();

        // Body
        ctx.beginPath();
        ctx.moveTo(58, -12);
        ctx.bezierCurveTo(34, -2, 6, -2, -34, 5);
        ctx.strokeStyle = col.main;
        ctx.lineWidth = 22;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.24)';
        ctx.lineWidth = 4;
        ctx.stroke();

        // Dorsal spines
        ctx.fillStyle = col.main;
        for (var j = 0; j < 6; j++) {
            var bx = 42 - j * 13;
            ctx.beginPath();
            ctx.moveTo(bx, -12);
            ctx.lineTo(bx - 5, -25 - (j % 2) * 4);
            ctx.lineTo(bx + 6, -13);
            ctx.closePath();
            ctx.fill();
        }

        // Neck
        ctx.beginPath();
        ctx.moveTo(46, -12);
        ctx.quadraticCurveTo(72, -26, 96, -24);
        ctx.strokeStyle = col.main;
        ctx.lineWidth = 15;
        ctx.stroke();
        ctx.strokeStyle = 'rgba(255,255,255,0.22)';
        ctx.lineWidth = 3;
        ctx.stroke();

        // Head
        ctx.beginPath();
        ctx.moveTo(88, -33);
        ctx.quadraticCurveTo(112, -36, 128, -25);
        ctx.lineTo(120, -16);
        ctx.quadraticCurveTo(104, -14, 90, -17);
        ctx.closePath();
        ctx.fillStyle = col.main;
        ctx.fill();

        // Horns
        ctx.beginPath();
        ctx.moveTo(90, -33);
        ctx.quadraticCurveTo(74, -52, 60, -50);
        ctx.moveTo(96, -34);
        ctx.quadraticCurveTo(84, -50, 72, -52);
        ctx.strokeStyle = '#ffd60a';
        ctx.lineWidth = 3;
        ctx.stroke();

        // Eye
        ctx.beginPath();
        ctx.arc(106, -26, 2.4, 0, Math.PI * 2);
        ctx.fillStyle = '#ffffff';
        ctx.fill();

        // Jaw
        ctx.beginPath();
        ctx.moveTo(118, -19);
        ctx.lineTo(130, -14);
        ctx.strokeStyle = col.main;
        ctx.lineWidth = 2.4;
        ctx.stroke();

        // Near wing
        var nTipY = -112 - wFlap * 46;
        var nMidY = -64 - wFlap * 26;
        ctx.beginPath();
        ctx.moveTo(8, -6);
        ctx.quadraticCurveTo(-36, nMidY, 30, nTipY);
        ctx.quadraticCurveTo(78, nMidY, 50, -4);
        ctx.quadraticCurveTo(30, -18, 8, -6);
        ctx.closePath();
        ctx.fillStyle = col.wing;
        ctx.fill();
        ctx.strokeStyle = col.main;
        ctx.lineWidth = 2.4;
        ctx.stroke();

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
            if (d.emberAcc > (mobile ? 4.5 : 2.6)) {
                d.emberAcc = 0;
                var cosA = Math.cos(d.angle);
                var sinA = Math.sin(d.angle);
                var dir = cosA < 0 ? -1 : 1;
                var tx = -170 * d.scaleBase * cosA;
                var ty = -170 * d.scaleBase * sinA + (40 * d.scaleBase * dir);
                spawnEmber(d.x + tx * 0.45, d.y + ty * 0.45, d.col.rgb, -cosA * 0.5, -sinA * 0.5, 2.4);
                var mx = 122 * d.scaleBase * cosA;
                var my = 122 * d.scaleBase * sinA - 22 * d.scaleBase * dir;
                spawnEmber(d.x + mx, d.y + my, d.col.rgb, cosA * 1.1, sinA * 1.1, 2.0);
            }
        });
    }

    function drawEmbers() {
        if (!embers.length) return;
        ctx.globalCompositeOperation = 'lighter';
        for (var i = embers.length - 1; i >= 0; i--) {
            var e = embers[i];
            e.x += e.vx;
            e.y += e.vy;
            e.life -= e.decay;
            if (e.life <= 0) { embers.splice(i, 1); continue; }
            var rgb = e.rgb;
            var r = Math.max(0.8, e.size * (0.5 + e.life * 0.9));
            ctx.fillStyle = 'rgba(' + rgb[0] + ',' + rgb[1] + ',' + rgb[2] + ',' + (0.45 * e.life) + ')';
            ctx.beginPath();
            ctx.arc(e.x, e.y, r * 2.4, 0, Math.PI * 2);
            ctx.fill();
            ctx.fillStyle = 'rgba(255,255,255,' + (0.55 * e.life) + ')';
            ctx.beginPath();
            ctx.arc(e.x, e.y, r * 0.6, 0, Math.PI * 2);
            ctx.fill();
        }
        ctx.globalCompositeOperation = 'source-over';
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
            ctx.fillStyle = 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + (0.45 + pulse * 0.4) + ')';
            ctx.beginPath();
            ctx.arc(pt.x, pt.y, pt.r, 0, Math.PI * 2);
            ctx.fill();
        }

        ctx.globalCompositeOperation = 'source-over';
    }

    var lastDraw = 0;
    var FRAME_MS = 33; // ~30 fps — smooth glide, half the CPU cost

    function frame(now) {
        requestAnimationFrame(frame);
        if (document.hidden) return;
        if (now - lastDraw < FRAME_MS) return;
        var dt = Math.min(now - lastDraw, 60);
        lastDraw = now;
        var time = now / 1000;

        ctx.clearRect(0, 0, w, h);

        if (mode === 'tri') {
            updateDragons(dt);
            drawEmbers();
            for (var d = 0; d < dragons.length; d++) drawDragon(dragons[d], time);
        } else {
            drawParticles();
        }
    }

    try {
        updateMode();
        var obs = new MutationObserver(function () {
            updateMode();
            if (reduced) {
                ctx.clearRect(0, 0, w, h);
                if (mode === 'tri') dragons.forEach(function (d) { drawDragon(d, 1.2); });
                else drawParticles();
            }
        });
        obs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] });
    } catch (e) {}

    resize();
    window.addEventListener('resize', resize);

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
print("OK: rewrote static/js/tech-bg.js (optimised - 30fps, no shadowBlur, capped DPR, sprite aura)")

# ═══════════════════════════════════════════════════════════════════
# 2. Append performance CSS to static/css/tech-ui.css
# ═══════════════════════════════════════════════════════════════════
PERF_CSS = r'''

/* ════════════════════════════════════════════════════════════════════
   16. PERFORMANCE — dragon canvas lag fix
       • backdrop-filter removed from cards/panels (it re-blurs every frame
         over the animating canvas — main cause of lag)
       • lighter blobs in tri theme
       • canvas isolated on its own GPU layer
       ════════════════════════════════════════════════════════════════════ */

.card, .panel, .form-card, .estimate-card, .faq-item, .step, .rating-summary {
    backdrop-filter: none !important;
    -webkit-backdrop-filter: none !important;
}
html[data-theme="light"] .card,
html[data-theme="light"] .panel,
html[data-theme="light"] .form-card,
html[data-theme="light"] .estimate-card,
html[data-theme="light"] .faq-item,
html[data-theme="light"] .step,
html[data-theme="light"] .rating-summary { background: rgba(255, 255, 255, .90) !important; }

html[data-theme="dark"] .card,
html[data-theme="dark"] .panel,
html[data-theme="dark"] .form-card,
html[data-theme="dark"] .estimate-card,
html[data-theme="dark"] .faq-item,
html[data-theme="dark"] .step,
html[data-theme="dark"] .rating-summary { background: rgba(12, 24, 44, .88) !important; }

html[data-theme="tri"] .card,
html[data-theme="tri"] .panel,
html[data-theme="tri"] .form-card,
html[data-theme="tri"] .estimate-card,
html[data-theme="tri"] .faq-item,
html[data-theme="tri"] .step,
html[data-theme="tri"] .rating-summary { background: rgba(18, 10, 34, .90) !important; }

/* Keep the blur only where it matters */
.site-header {
    backdrop-filter: blur(10px) saturate(140%) !important;
    -webkit-backdrop-filter: blur(10px) saturate(140%) !important;
}
.theme-switcher {
    backdrop-filter: blur(10px) saturate(140%) !important;
    -webkit-backdrop-filter: blur(10px) saturate(140%) !important;
}

/* Lighter blobs in tri theme — less GPU blur cost */
html[data-theme="tri"] .tech-blob { filter: blur(55px); opacity: .68; }
html[data-theme="tri"] .tech-blob--1 { width: 420px; height: 420px; }
html[data-theme="tri"] .tech-blob--2 { width: 520px; height: 520px; }
html[data-theme="tri"] .tech-blob--3 { width: 380px; height: 380px; }

/* Isolate the canvas on its own layer */
.tech-canvas {
    will-change: transform;
    transform: translateZ(0);
}

@media (max-width: 720px) {
    html[data-theme="tri"] .tech-blob { filter: blur(45px); }
    html[data-theme="tri"] .tech-blob--3 { display: none; }
}
'''
css_p = ROOT / 'static' / 'css' / 'tech-ui.css'
css = css_p.read_text(encoding='utf-8')

if '16. PERFORMANCE' not in css:
    css = css.rstrip() + PERF_CSS
    css_p.write_text(css, encoding='utf-8')
    print("OK: appended performance CSS to tech-ui.css")
else:
    print("OK: performance CSS already present")

# ═══════════════════════════════════════════════════════════════════
# 3. Verify
# ═══════════════════════════════════════════════════════════════════
print("\n=== VERIFY ===")
js2 = js_p.read_text(encoding='utf-8')
css2 = css_p.read_text(encoding='utf-8')

print("js:  no shadowBlur             :", 'shadowBlur' not in js2)
print("js:  pre-rendered aura sprite  :", 'function makeAura(' in js2)
print("js:  30 fps throttle           :", 'FRAME_MS = 33' in js2)
print("js:  capped DPR                :", 'maxPixels = 2400000' in js2)
print("js:  limited embers            :", 'MAX_EMBERS = 70' in js2)
print("js:  3 dragons still defined   :", 'var dragons = [' in js2)
print("js:  particles for light/dark  :", 'function drawParticles()' in js2)
print("js:  no per-frame gradient     :", 'createRadialGradient' not in js2.replace('g.createRadialGradient', ''))
print("css: backdrop-filter removed   :", 'backdrop-filter: none !important' in css2)
print("css: solid card backgrounds    :", 'rgba(18, 10, 34, .90)' in css2)
print("css: lighter tri blobs         :", 'filter: blur(55px)' in css2)
print("css: canvas GPU layer          :", 'will-change: transform' in css2)
print("\n=== DONE ===")
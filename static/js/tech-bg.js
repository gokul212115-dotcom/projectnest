(function () {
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

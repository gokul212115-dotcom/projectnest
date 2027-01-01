(function () {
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

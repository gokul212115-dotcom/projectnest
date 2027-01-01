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

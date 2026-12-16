/* frontend/js/script.js
   1. Mobile nav toggle
   2. Header elevation on scroll
   3. Gallery category filter
   4. Reveal on scroll
   5. Render company info, stats, services, booking notes from js/config.js
*/
(function () {
    'use strict';

    /* ── 5. Render from window.BUSINESS ────────────────────────── */
    function applyBusinessConfig() {
        var B = window.BUSINESS;
        if (!B) return;

        function esc(s) {
            return String(s == null ? '' : s)
                .replace(/&/g, '&amp;').replace(/</g, '&lt;')
                .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
        }
        function br(s) { return esc(s).replace(/\n/g, '<br>'); }

        /* <title> — swap old brand placeholder for the new name */
        if (B.name) {
            document.title = document.title.replace(/Lumen Studio/g, B.name);
        }

        /* <meta data-business="…" content="…"> */
        document.querySelectorAll('meta[data-business]').forEach(function (el) {
            var key = el.getAttribute('data-business');
            if (key in B && B[key] != null && B[key] !== '') {
                el.setAttribute('content', B[key]);
            }
        });

        /* Text / HTML slots: [data-business="key"] */
        document.querySelectorAll('[data-business]').forEach(function (el) {
            if (el.tagName === 'META') return;
            var key = el.getAttribute('data-business');
            if (!(key in B) || B[key] == null || B[key] === '') return;
            el.innerHTML = (key === 'address' || key === 'hours')
                ? br(B[key])
                : esc(B[key]);
        });

        /* Link targets: [data-business-href="phone|email"] */
        document.querySelectorAll('[data-business-href]').forEach(function (el) {
            var key = el.getAttribute('data-business-href');
            if (key === 'phone' && B.phoneHref) el.href = 'tel:' + B.phoneHref;
            else if (key === 'email' && B.email) el.href = 'mailto:' + B.email;
        });

        /* Hide empty contact rows so blank email/phone don't show fallback text */
        ['email', 'phone'].forEach(function (key) {
            if (B[key]) return;
            document.querySelectorAll(
                '[data-business="' + key + '"], [data-business-href="' + key + '"]'
            ).forEach(function (el) {
                var li = el.closest('li');
                (li || el).style.display = 'none';
            });
        });

        /* Brand-mark letter from name (header + footer) */
        if (B.name) {
            var letter = B.name.trim().charAt(0).toUpperCase();
            document.querySelectorAll('.brand-mark').forEach(function (el) {
                el.textContent = letter;
            });
        }

        /* Socials: set href or hide the <li> */
        document.querySelectorAll('[data-social]').forEach(function (el) {
            var key = el.getAttribute('data-social');
            var url = B.socials && B.socials[key];
            if (url) {
                el.href = url;
                el.target = '_blank';
                el.rel = 'noopener';
            } else {
                var li = el.closest('li');
                (li || el).style.display = 'none';
            }
        });

        /* Stats strip */
        document.querySelectorAll('[data-stats]').forEach(function (host) {
            if (!Array.isArray(B.stats) || !B.stats.length) return;
            host.innerHTML = B.stats.map(function (s) {
                return '<div class="strip-item">' +
                         '<p class="strip-value">' + esc(s.value) + '</p>' +
                         '<p class="strip-label">' + esc(s.label) + '</p>' +
                       '</div>';
            }).join('');
        });

        /* Service cards */
        document.querySelectorAll('[data-services]').forEach(function (host) {
            var mode = host.getAttribute('data-services');
            var list = (B.services || []).filter(function (s) {
                return mode === 'all' ? true : s.featured;
            });
            if (!list.length) return;
            host.innerHTML = list.map(function (s) {
                return '<article class="card service-card" data-reveal>' +
                         '<div class="card-media">' +
                           '<div class="media-placeholder">' + esc(s.title) + '</div>' +
                         '</div>' +
                         '<div class="card-body">' +
                           '<h3 class="card-title">' + esc(s.title) + '</h3>' +
                           '<p class="card-text">' + esc(s.description) + '</p>' +
                           '<div class="card-meta">' +
                             '<span class="price">' + esc(s.price || 'On request') + '</span>' +
                             (s.duration
                               ? '<span class="duration">' + esc(s.duration) + '</span>'
                               : '') +
                           '</div>' +
                           '<a class="btn btn-outline btn-sm btn-block" ' +
                              'href="booking.html?service=' + encodeURIComponent(s.slug) + '">' +
                              (mode === 'all' ? 'Book this package' : 'Learn more &rarr;') +
                           '</a>' +
                         '</div>' +
                       '</article>';
            }).join('');
        });

        /* Booking "Good to know" list */
        document.querySelectorAll('[data-booking-notes]').forEach(function (ul) {
            if (!Array.isArray(B.bookingNotes) || !B.bookingNotes.length) return;
            ul.innerHTML = B.bookingNotes.map(function (n) {
                return '<li>' + esc(n) + '</li>';
            }).join('');
        });

        /* Copyright year */
        document.querySelectorAll('[data-business-year]').forEach(function (el) {
            el.textContent = new Date().getFullYear();
        });
    }

    applyBusinessConfig();

    /* ── 1. Mobile navigation ─────────────────────────────────── */
    var body = document.body;
    var toggle = document.querySelector('.nav-toggle');
    var nav = document.getElementById('primary-nav');

    if (toggle && nav) {
        var setNav = function (open) {
            body.classList.toggle('nav-open', open);
            toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        };
        toggle.addEventListener('click', function () {
            setNav(!body.classList.contains('nav-open'));
        });
        nav.addEventListener('click', function (e) {
            if (e.target.closest('a') && window.matchMedia('(max-width: 900px)').matches) {
                setNav(false);
            }
        });
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && body.classList.contains('nav-open')) {
                setNav(false); toggle.focus();
            }
        });
        document.addEventListener('click', function (e) {
            if (!body.classList.contains('nav-open')) return;
            if (nav.contains(e.target) || toggle.contains(e.target)) return;
            setNav(false);
        });
        window.addEventListener('resize', function () {
            if (window.innerWidth > 900 && body.classList.contains('nav-open')) setNav(false);
        });
    }

    /* ── 2. Header elevation on scroll ────────────────────────── */
    var header = document.querySelector('.site-header');
    if (header) {
        var onScroll = function () {
            header.classList.toggle('is-scrolled', window.scrollY > 8);
        };
        onScroll();
        window.addEventListener('scroll', onScroll, { passive: true });
    }

    /* ── 3. Gallery filtering ─────────────────────────────────── */
    var filters = document.querySelectorAll('[data-filter]');
    var items   = document.querySelectorAll('.gallery-item[data-category]');
    if (filters.length && items.length) {
        filters.forEach(function (button) {
            button.addEventListener('click', function () {
                var value = button.getAttribute('data-filter');
                filters.forEach(function (other) {
                    var active = other === button;
                    other.classList.toggle('is-active', active);
                    other.setAttribute('aria-pressed', active ? 'true' : 'false');
                });
                items.forEach(function (item) {
                    var match = value === 'all' ||
                                item.getAttribute('data-category') === value;
                    item.classList.toggle('is-hidden', !match);
                });
            });
        });
    }

    /* ── 4. Reveal on scroll ──────────────────────────────────── */
    var revealables = document.querySelectorAll('[data-reveal]');
    var prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (revealables.length && 'IntersectionObserver' in window && !prefersReduced) {
        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (entry.isIntersecting) {
                    entry.target.classList.add('is-visible');
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

        revealables.forEach(function (el) {
            el.classList.add('reveal');
            observer.observe(el);
        });
    }
})();
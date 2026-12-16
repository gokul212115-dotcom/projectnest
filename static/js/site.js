/* static/site.js
   Small, dependency-free enhancements:
   1. Mobile navigation toggle
   2. Header elevation on scroll
   3. Gallery category filtering
   4. Reveal-on-scroll animation
*/
(function () {
    'use strict';

    /* 1. Mobile navigation ------------------------------------------- */
    var body = document.body;
    var toggle = document.querySelector('.nav-toggle');
    var nav = document.getElementById('primary-nav');

    if (toggle && nav) {
        var setNavState = function (open) {
            body.classList.toggle('nav-open', open);
            toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
        };

        toggle.addEventListener('click', function () {
            setNavState(!body.classList.contains('nav-open'));
        });

        // Close after choosing a link on small screens
        nav.addEventListener('click', function (event) {
            if (event.target.closest('a') && window.matchMedia('(max-width: 900px)').matches) {
                setNavState(false);
            }
        });

        // Escape closes the menu
        document.addEventListener('keydown', function (event) {
            if (event.key === 'Escape' && body.classList.contains('nav-open')) {
                setNavState(false);
                toggle.focus();
            }
        });

        // Clicking outside closes the menu
        document.addEventListener('click', function (event) {
            if (!body.classList.contains('nav-open')) return;
            if (nav.contains(event.target) || toggle.contains(event.target)) return;
            setNavState(false);
        });

        // Reset when resizing back to desktop
        window.addEventListener('resize', function () {
            if (window.innerWidth > 900 && body.classList.contains('nav-open')) {
                setNavState(false);
            }
        });
    }

    /* 2. Header elevation on scroll ---------------------------------- */
    var header = document.querySelector('.site-header');
    if (header) {
        var onScroll = function () {
            header.classList.toggle('is-scrolled', window.scrollY > 8);
        };
        onScroll();
        window.addEventListener('scroll', onScroll, { passive: true });
    }

    /* 3. Gallery filtering ------------------------------------------- */
    var filters = document.querySelectorAll('[data-filter]');
    var items = document.querySelectorAll('.gallery-item[data-category]');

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

    /* 4. Reveal on scroll -------------------------------------------- */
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

        revealables.forEach(function (element) {
            element.classList.add('reveal');
            observer.observe(element);
        });
    }
})();
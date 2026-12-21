/* REWind Counseling. Vanilla, no dependencies.
   Every effect degrades to a plain visible page with no JS
   and is skipped entirely under prefers-reduced-motion. */
(function () {
  'use strict';

  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- mobile nav ---- */
  var toggle = document.querySelector('.nav-toggle');
  var mobile = document.querySelector('.mobile-nav');
  if (toggle && mobile) {
    var isOpen = function () { return toggle.getAttribute('aria-expanded') === 'true'; };
    var setOpen = function (open) {
      toggle.setAttribute('aria-expanded', String(open));
      mobile.classList.toggle('open', open);
      document.body.classList.toggle('nav-open', open);
    };

    toggle.addEventListener('click', function (e) {
      e.stopPropagation();
      setOpen(!isOpen());
    });

    /* choosing a destination closes the panel */
    mobile.addEventListener('click', function (e) {
      if (e.target.closest('a')) setOpen(false);
    });

    /* escape closes it and hands focus back to the button */
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && isOpen()) { setOpen(false); toggle.focus(); }
    });

    /* a tap anywhere outside the header closes it */
    document.addEventListener('click', function (e) {
      if (isOpen() && !e.target.closest('.site-header')) setOpen(false);
    });

    /* rotating or resizing into the desktop layout resets the state */
    var wide = window.matchMedia('(min-width: 901px)');
    var onWide = function (e) { if (e.matches) setOpen(false); };
    if (wide.addEventListener) wide.addEventListener('change', onWide);
    else if (wide.addListener) wide.addListener(onWide);
  }

  /* ---- header hairline once scrolled ---- */
  var header = document.querySelector('.site-header');
  if (header) {
    var ticking = false;
    var onScroll = function () {
      if (ticking) return;
      ticking = true;
      window.requestAnimationFrame(function () {
        header.classList.toggle('stuck', window.scrollY > 8);
        ticking = false;
      });
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  if (reduce) return;

  /* ---- scroll reveal, once, with a gentle stagger ---- */
  var targets = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && targets.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        var i = Number(el.getAttribute('data-rv-i') || 0);
        el.style.transitionDelay = (i * 85) + 'ms';
        el.classList.add('vis');
        io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });

    targets.forEach(function (el) { io.observe(el); });
  } else {
    targets.forEach(function (el) { el.classList.add('vis'); });
  }

  /* ---- slow hero settle on load ---- */
  var settle = document.querySelectorAll('.hero-settle');
  window.requestAnimationFrame(function () {
    settle.forEach(function (el, i) {
      el.style.transitionDelay = (120 + i * 130) + 'ms';
      el.classList.add('in');
    });
  });

  /* ---- cursor spotlight on the CTA mark pattern, pointer devices only ---- */
  if (window.matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('[data-spotlight]').forEach(function (band) {
      var layer = band.querySelector('.spotlight');
      if (!layer) return;
      var pending = false, px = 0, py = 0;
      band.addEventListener('pointermove', function (e) {
        var r = band.getBoundingClientRect();
        px = e.clientX - r.left;
        py = e.clientY - r.top;
        if (pending) return;
        pending = true;
        window.requestAnimationFrame(function () {
          layer.style.setProperty('--mx', px + 'px');
          layer.style.setProperty('--my', py + 'px');
          layer.classList.add('on');
          pending = false;
        });
      }, { passive: true });
      band.addEventListener('pointerleave', function () { layer.classList.remove('on'); }, { passive: true });
    });
  }

  /* ---- Google Ads conversions ----
     Booking happens on clientsecure.me, a different origin we cannot see into,
     so a completed booking is not observable. The outbound click is the closest
     honest proxy: someone went to book, called, or wrote to us.

     One listener, delegated, never blocks or delays the navigation. If the tag
     is missing or blocked this does nothing at all. */
  var ADS = 'AW-18647738482/8kGTCPO6ndEdEPLQ97tF';

  document.addEventListener('click', function (e) {
    var t = e.target;
    if (!t || typeof t.closest !== 'function') return;
    var a = t.closest('a[href]');
    if (!a) return;

    var href = a.getAttribute('href') || '';
    var kind =
      href.indexOf('clientsecure.me') > -1 ? 'book_click' :
      href.indexOf('tel:') === 0        ? 'call_click' :
      href.indexOf('mailto:') === 0     ? 'email_click' : null;
    if (!kind) return;

    if (typeof window.gtag !== 'function') return;

    /* the conversion Rachel's account is set up for */
    window.gtag('event', 'conversion', { send_to: ADS });
    /* and a named event, so the three can be told apart later */
    window.gtag('event', kind, { link_url: href });
  }, { passive: true });
})();

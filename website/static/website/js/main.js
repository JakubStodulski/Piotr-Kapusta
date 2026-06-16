// ============================================
// PIOTR KAPUSTA - RADCA PRAWNY
// Main JavaScript
// ============================================

document.addEventListener('DOMContentLoaded', function () {

    // ── AOS Init ──────────────────────────────
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 700,
            easing: 'ease-out-cubic',
            once: true,
            offset: 80,
        });
    }

    // ── Navbar scroll effect ──────────────────
    const navbar = document.getElementById('mainNavbar');
    if (navbar) {
        const handleScroll = () => {
            navbar.classList.toggle('scrolled', window.scrollY > 60);
        };
        window.addEventListener('scroll', handleScroll, { passive: true });
        handleScroll();
    }

    // ── Scroll-to-top button ──────────────────
    const scrollBtn = document.getElementById('scrollTopBtn');
    if (scrollBtn) {
        window.addEventListener('scroll', () => {
            scrollBtn.classList.toggle('visible', window.scrollY > 400);
        }, { passive: true });
        scrollBtn.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    // ── GLightbox ─────────────────────────────
    if (typeof GLightbox !== 'undefined') {
        GLightbox({
            touchNavigation: true,
            loop: true,
            autoplayVideos: true,
            preload: true,
        });
    }

    // ── Swiper (Reviews) ─────────────────────
    if (typeof Swiper !== 'undefined' && document.querySelector('.reviewsSwiper')) {
        new Swiper('.reviewsSwiper', {
            slidesPerView: 1,
            spaceBetween: 24,
            loop: true,
            autoplay: {
                delay: 5000,
                disableOnInteraction: false,
                pauseOnMouseEnter: true,
            },
            pagination: {
                el: '.swiper-pagination',
                clickable: true,
            },
            breakpoints: {
                640:  { slidesPerView: 1 },
                768:  { slidesPerView: 2 },
                1024: { slidesPerView: 3 },
            },
        });
    }

    // ── Auto-dismiss messages ─────────────────
    const alerts = document.querySelectorAll('.alert.alert-success');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    // ── Animate counter numbers ───────────────
    const animateCounters = () => {
        const counters = document.querySelectorAll('.stat-number-lg, .stat-number');
        counters.forEach(counter => {
            const target = counter.innerText.replace(/[^0-9]/g, '');
            if (!target) return;
            const suffix = counter.innerText.replace(/[0-9]/g, '');
            let current = 0;
            const increment = Math.ceil(parseInt(target) / 60);
            const timer = setInterval(() => {
                current += increment;
                if (current >= parseInt(target)) {
                    counter.innerText = target + suffix;
                    clearInterval(timer);
                } else {
                    counter.innerText = current + suffix;
                }
            }, 25);
        });
    };

    // Run counter animation when stats section is visible
    const statsSection = document.querySelector('.stats-section');
    if (statsSection) {
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    animateCounters();
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.3 });
        observer.observe(statsSection);
    }

    // ── Hero stats counter ────────────────────
    const heroSection = document.querySelector('.hero-section');
    if (heroSection) {
        const heroObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    document.querySelectorAll('.stat-number').forEach(el => {
                        const end = parseInt(el.innerText);
                        if (isNaN(end)) return;
                        const suffix = el.innerText.replace(/[0-9]/g, '');
                        let start = 0;
                        const step = Math.ceil(end / 40);
                        const interval = setInterval(() => {
                            start += step;
                            if (start >= end) { el.innerText = end + suffix; clearInterval(interval); }
                            else el.innerText = start + suffix;
                        }, 30);
                    });
                    heroObserver.disconnect();
                }
            });
        }, { threshold: 0.5 });
        heroObserver.observe(heroSection);
    }

    // ── Gallery filter animation ──────────────
    const filterBtns = document.querySelectorAll('.gallery-filter-btns .btn');
    filterBtns.forEach(btn => {
        btn.addEventListener('click', function () {
            document.querySelectorAll('#galleryGrid > div').forEach(item => {
                item.style.opacity = '0';
                item.style.transform = 'scale(0.9)';
                setTimeout(() => {
                    item.style.transition = 'all 0.4s ease';
                    item.style.opacity = '1';
                    item.style.transform = 'scale(1)';
                }, 100);
            });
        });
    });

    // ── Privacy checkbox validation ───────────
    const contactForm = document.querySelector('.contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', function (e) {
            const privacyCheck = document.getElementById('privacyCheck');
            if (privacyCheck && !privacyCheck.checked) {
                e.preventDefault();
                privacyCheck.classList.add('is-invalid');
                privacyCheck.focus();
            }
        });
        const privacyCheck = document.getElementById('privacyCheck');
        if (privacyCheck) {
            privacyCheck.addEventListener('change', function () {
                this.classList.toggle('is-invalid', !this.checked);
            });
        }
    }

    // ── Smooth scroll for anchor links ────────
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // ── Navbar collapse on mobile link click ──
    const navbarCollapse = document.getElementById('navbarNav');
    if (navbarCollapse) {
        document.querySelectorAll('#navbarNav .nav-link').forEach(link => {
            link.addEventListener('click', () => {
                const bsCollapse = bootstrap.Collapse.getInstance(navbarCollapse);
                if (bsCollapse) bsCollapse.hide();
            });
        });
    }

});

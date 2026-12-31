document.addEventListener('DOMContentLoaded', () => {
    // 1. Preloader
    const preloader = document.getElementById('preloader');
    window.addEventListener('load', () => {
        setTimeout(() => preloader.classList.add('hidden'), 350);
    });

    // 2. Cursor Glow
    const cursorGlow = document.getElementById('cursor-glow');
    if (cursorGlow && window.matchMedia('(pointer: fine)').matches) {
        window.addEventListener('mousemove', (e) => {
            cursorGlow.style.left = `${e.clientX}px`;
            cursorGlow.style.top = `${e.clientY}px`;
        });
    } else if (cursorGlow) {
        cursorGlow.style.display = 'none';
    }

    // 3. Navbar, Scroll Progress & Back to Top
    const navbar = document.getElementById('navbar');
    const progressBar = document.getElementById('scroll-progress');
    const backToTop = document.getElementById('back-to-top');
    const sections = document.querySelectorAll('section[id]');
    const navLinks = document.querySelectorAll('.nav-link');

    window.addEventListener('scroll', () => {
        const scrollY = window.scrollY;
        const docHeight = document.documentElement.scrollHeight - window.innerHeight;
        const pct = docHeight > 0 ? (scrollY / docHeight) * 100 : 0;

        progressBar.style.width = `${pct}%`;
        navbar.classList.toggle('scrolled', scrollY > 40);
        backToTop.classList.toggle('show', scrollY > 420);

        let current = 'home';
        sections.forEach((sec) => {
            if (scrollY >= sec.offsetTop - 160) {
                current = sec.getAttribute('id');
            }
        });
        navLinks.forEach((link) => {
            link.classList.toggle('active', link.getAttribute('href') === `#${current}`);
        });
    });

    backToTop.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    // 4. Mobile Menu
    const menuToggle = document.getElementById('menu-toggle');
    const navMenu = document.getElementById('nav-links');

    menuToggle.addEventListener('click', () => {
        const open = navMenu.classList.toggle('open');
        menuToggle.setAttribute('aria-expanded', open);
    });

    navMenu.querySelectorAll('a').forEach((a) => {
        a.addEventListener('click', () => {
            navMenu.classList.remove('open');
            menuToggle.setAttribute('aria-expanded', 'false');
        });
    });

    // 5. Typing Effect
    const typingEl = document.getElementById('typing-text');
    const phrases = [
        'Python Full Stack Developer',
        'Django Backend Engineer',
        'React.js & UI Enthusiast',
        'Technical Trainer & Mentor',
    ];
    let pIdx = 0;
    let cIdx = 0;
    let deleting = false;

    function typeLoop() {
        const current = phrases[pIdx];
        typingEl.textContent = deleting
            ? current.slice(0, cIdx--)
            : current.slice(0, cIdx++);

        let delay = deleting ? 45 : 85;
        if (!deleting && cIdx > current.length) {
            deleting = true;
            delay = 1600;
        } else if (deleting && cIdx < 0) {
            deleting = false;
            cIdx = 0;
            pIdx = (pIdx + 1) % phrases.length;
            delay = 350;
        }
        setTimeout(typeLoop, delay);
    }
    if (typingEl) typeLoop();

    // 6. Scroll Reveal + Skill Bars + Stat Counters
    const revealEls = document.querySelectorAll('.reveal');
    const observer = new IntersectionObserver((entries, obs) => {
        entries.forEach((entry) => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('visible');

            // Animate skill bar inside revealed card
            const bar = entry.target.querySelector('.skill-bar-fill');
            if (bar) {
                bar.style.width = `${bar.dataset.level}%`;
            }

            // Animate stat counter
            const stat = entry.target.querySelector('.stat-value');
            if (stat && !stat.dataset.animated) {
                stat.dataset.animated = 'true';
                animateCounter(stat);
            }

            obs.unobserve(entry.target);
        });
    }, { threshold: 0.16 });

    revealEls.forEach((el) => observer.observe(el));

    function animateCounter(el) {
        const raw = el.dataset.target || '';
        const hasPlus = raw.includes('+');
        const target = parseFloat(raw.replace('+', ''));
        const isDecimal = raw.includes('.');
        const duration = 1200;
        const start = performance.now();

        function step(now) {
            const progress = Math.min((now - start) / duration, 1);
            const eased = 1 - Math.pow(1 - progress, 3);
            const val = target * eased;
            el.textContent = (isDecimal ? val.toFixed(1) : Math.floor(val)) + (hasPlus ? '+' : '');
            if (progress < 1) {
                requestAnimationFrame(step);
            } else {
                el.textContent = raw;
            }
        }
        requestAnimationFrame(step);
    }

    // 7. Project Filter Tabs
    const filterBtns = document.querySelectorAll('.filter-btn');
    const projectCards = document.querySelectorAll('.project-card');

    filterBtns.forEach((btn) => {
        btn.addEventListener('click', () => {
            filterBtns.forEach((b) => b.classList.remove('active'));
            btn.classList.add('active');
            const filter = btn.dataset.filter;

            projectCards.forEach((card) => {
                const show = filter === 'all' || card.dataset.category === filter;
                card.classList.toggle('hidden-card', !show);
                if (show) {
                    card.classList.remove('visible');
                    requestAnimationFrame(() => card.classList.add('visible'));
                }
            });
        });
    });

    // 8. 3D Tilt Cards
    document.querySelectorAll('.tilt-card').forEach((card) => {
        card.addEventListener('mousemove', (e) => {
            const rect = card.getBoundingClientRect();
            const x = e.clientX - rect.left;
            const y = e.clientY - rect.top;
            const rotX = ((y / rect.height) - 0.5) * -8;
            const rotY = ((x / rect.width) - 0.5) * 8;
            card.style.transform = `perspective(900px) rotateX(${rotX}deg) rotateY(${rotY}deg) translateY(-4px)`;
        });
        card.addEventListener('mouseleave', () => {
            card.style.transform = '';
        });
    });

    // 9. Gold Particles Canvas
    const canvas = document.getElementById('gold-particles');
    if (canvas) {
        const ctx = canvas.getContext('2d');
        let particles = [];

        function resize() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        resize();
        window.addEventListener('resize', resize);

        const count = Math.min(55, Math.floor(window.innerWidth / 24));
        for (let i = 0; i < count; i++) {
            particles.push({
                x: Math.random() * canvas.width,
                y: Math.random() * canvas.height,
                r: Math.random() * 2 + 0.6,
                vx: (Math.random() - 0.5) * 0.35,
                vy: (Math.random() - 0.5) * 0.35,
                a: Math.random() * 0.55 + 0.15,
            });
        }

        function draw() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            particles.forEach((p, idx) => {
                p.x += p.vx;
                p.y += p.vy;
                if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
                if (p.y < 0 || p.y > canvas.height) p.vy *= -1;

                ctx.beginPath();
                ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
                ctx.fillStyle = `rgba(212, 175, 55, ${p.a})`;
                ctx.fill();

                for (let j = idx + 1; j < particles.length; j++) {
                    const q = particles[j];
                    const dist = Math.hypot(p.x - q.x, p.y - q.y);
                    if (dist < 115) {
                        ctx.beginPath();
                        ctx.moveTo(p.x, p.y);
                        ctx.lineTo(q.x, q.y);
                        ctx.strokeStyle = `rgba(212, 175, 55, ${0.12 * (1 - dist / 115)})`;
                        ctx.lineWidth = 0.6;
                        ctx.stroke();
                    }
                }
            });
            requestAnimationFrame(draw);
        }
        draw();
    }

    // 10. AJAX Contact Form (Django POST)
    const contactForm = document.getElementById('contact-form');
    const feedback = document.getElementById('form-feedback');
    const submitBtn = document.getElementById('submit-btn');

    if (contactForm) {
        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            feedback.textContent = '';
            feedback.className = 'form-feedback';

            const csrfToken = contactForm.querySelector('[name=csrfmiddlewaretoken]').value;
            const payload = {
                name: contactForm.name.value.trim(),
                email: contactForm.email.value.trim(),
                subject: contactForm.subject.value.trim(),
                message: contactForm.message.value.trim(),
            };

            if (!payload.name || !payload.email || !payload.subject || !payload.message) {
                feedback.textContent = 'Please fill in all fields.';
                feedback.classList.add('error');
                return;
            }

            submitBtn.disabled = true;
            submitBtn.querySelector('span').textContent = 'Sending...';

            try {
                const res = await fetch('/contact/', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': csrfToken,
                    },
                    body: JSON.stringify(payload),
                });
                const data = await res.json();
                if (res.ok && data.status === 'success') {
                    feedback.textContent = data.message;
                    feedback.classList.add('success');
                    contactForm.reset();
                } else {
                    feedback.textContent = data.message || 'Something went wrong.';
                    feedback.classList.add('error');
                }
            } catch {
                feedback.textContent = 'Network error. Please try again.';
                feedback.classList.add('error');
            } finally {
                submitBtn.disabled = false;
                submitBtn.querySelector('span').textContent = 'Send Message';
            }
        });
    }
});

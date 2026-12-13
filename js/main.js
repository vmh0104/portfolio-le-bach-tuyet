document.addEventListener("DOMContentLoaded", () => {
  // Mobile navigation toggle
  const navToggle = document.querySelector(".nav-toggle");
  const navLinks = document.querySelector(".nav-links");
  if (navToggle && navLinks) {
    const closeNav = () => {
      navLinks.classList.remove("is-open");
      navToggle.setAttribute("aria-expanded", "false");
    };

    navToggle.addEventListener("click", () => {
      const open = navLinks.classList.toggle("is-open");
      navToggle.setAttribute("aria-expanded", String(open));
    });

    navLinks.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", closeNav);
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && navLinks.classList.contains("is-open")) {
        closeNav();
      }
    });
  }

  // Scroll reading progress bar
  const progressBar = document.querySelector(".scroll-progress");
  if (progressBar) {
    let ticking = false;
    const updateProgress = () => {
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const ratio = docHeight > 0 ? Math.min(1, Math.max(0, window.scrollY / docHeight)) : 0;
      progressBar.style.transform = `scaleX(${ratio})`;
      ticking = false;
    };

    window.addEventListener(
      "scroll",
      () => {
        if (!ticking) {
          window.requestAnimationFrame(updateProgress);
          ticking = true;
        }
      },
      { passive: true }
    );
    updateProgress();
  }

  // Sticky TOC active section highlight
  const tocLinks = Array.from(document.querySelectorAll('.detail-toc a[href^="#"]'));
  if (tocLinks.length > 0 && "IntersectionObserver" in window) {
    const sections = tocLinks
      .map((link) => document.querySelector(link.getAttribute("href")))
      .filter(Boolean);

    const setCurrent = (id) => {
      tocLinks.forEach((link) => {
        link.classList.toggle("is-current", link.getAttribute("href") === `#${id}`);
      });
    };

    const observer = new IntersectionObserver(
      (entries) => {
        const visible = entries
          .filter((entry) => entry.isIntersecting)
          .sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
        if (visible.length > 0) {
          setCurrent(visible[0].target.id);
        }
      },
      {
        rootMargin: "-96px 0px -60% 0px",
        threshold: 0.05,
      }
    );

    sections.forEach((sec) => observer.observe(sec));
  }

  // Lightbox for screenshots & infographic
  const figures = Array.from(document.querySelectorAll(".evidence-figure img"));
  if (figures.length > 0) {
    const lightbox = document.createElement("div");
    lightbox.className = "lightbox";
    lightbox.setAttribute("role", "dialog");
    lightbox.setAttribute("aria-modal", "true");
    lightbox.innerHTML = `
      <button type="button" class="lightbox-close" aria-label="Đóng ảnh">Đóng</button>
      <button type="button" class="lightbox-prev" aria-label="Ảnh trước">Trước</button>
      <div class="lightbox-inner">
        <img src="" alt="" />
        <div class="lightbox-meta">
          <span class="lightbox-counter"></span>
          <span class="lightbox-caption"></span>
        </div>
      </div>
      <button type="button" class="lightbox-next" aria-label="Ảnh tiếp theo">Sau</button>
    `;
    document.body.appendChild(lightbox);

    const lbImg = lightbox.querySelector("img");
    const lbCap = lightbox.querySelector(".lightbox-caption");
    const lbCounter = lightbox.querySelector(".lightbox-counter");
    const lbClose = lightbox.querySelector(".lightbox-close");
    const lbPrev = lightbox.querySelector(".lightbox-prev");
    const lbNext = lightbox.querySelector(".lightbox-next");

    let currentIndex = 0;
    const hasMultiple = figures.length > 1;
    lbPrev.hidden = !hasMultiple;
    lbNext.hidden = !hasMultiple;

    const showAt = (index) => {
      currentIndex = (index + figures.length) % figures.length;
      const img = figures[currentIndex];
      lbImg.src = img.src;
      lbImg.alt = img.alt || "";
      const fig = img.closest("figure");
      const cap = fig ? fig.querySelector("figcaption") : null;
      lbCap.textContent = cap ? cap.textContent : img.alt || "";
      lbCounter.textContent = `${currentIndex + 1} / ${figures.length}`;
      lightbox.classList.add("is-open");
    };

    const closeLightbox = () => lightbox.classList.remove("is-open");

    figures.forEach((img, idx) => {
      img.addEventListener("click", (e) => {
        e.stopPropagation();
        showAt(idx);
      });
    });

    lbClose.addEventListener("click", closeLightbox);
    lbPrev.addEventListener("click", (e) => {
      e.stopPropagation();
      showAt(currentIndex - 1);
    });
    lbNext.addEventListener("click", (e) => {
      e.stopPropagation();
      showAt(currentIndex + 1);
    });

    lightbox.addEventListener("click", (e) => {
      if (e.target === lightbox) closeLightbox();
    });

    document.addEventListener("keydown", (e) => {
      if (!lightbox.classList.contains("is-open")) return;
      if (e.key === "Escape") closeLightbox();
      if (hasMultiple && e.key === "ArrowLeft") showAt(currentIndex - 1);
      if (hasMultiple && e.key === "ArrowRight") showAt(currentIndex + 1);
    });
  }

  // Gold-leaf lacquer dust animation
  const dustCanvas = document.querySelector(".gold-dust-canvas");
  const prefersReduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (dustCanvas && !prefersReduced) {
    const ctx = dustCanvas.getContext("2d");
    if (ctx) {
      const palette = ["#f6e2be", "#e9c592", "#d7a86e", "#c79252"];
      let width = 0;
      let height = 0;
      let dpr = 1;
      let particles = [];
      let rafId = null;

      const makeParticle = (randomY) => {
        const isLeaf = Math.random() < 0.28;
        return {
          x: Math.random() * width,
          y: randomY ? Math.random() * height : -10,
          r: isLeaf ? 1.8 + Math.random() * 2.2 : 0.7 + Math.random() * 1.4,
          vy: 0.14 + Math.random() * 0.32,
          vx: (Math.random() - 0.5) * 0.14,
          swayAmp: 0.12 + Math.random() * 0.28,
          swayFreq: 0.008 + Math.random() * 0.012,
          phase: Math.random() * Math.PI * 2,
          twinkleSpeed: 0.015 + Math.random() * 0.025,
          angle: Math.random() * Math.PI * 2,
          spin: (Math.random() - 0.5) * 0.018,
          isLeaf,
          color: palette[Math.floor(Math.random() * palette.length)],
        };
      };

      const resize = () => {
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        width = window.innerWidth;
        height = window.innerHeight;
        dustCanvas.width = Math.floor(width * dpr);
        dustCanvas.height = Math.floor(height * dpr);
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        const targetCount = width < 768 ? 22 : 44;
        if (particles.length === 0) {
          particles = Array.from({ length: targetCount }, () => makeParticle(true));
        } else if (particles.length > targetCount) {
          particles.length = targetCount;
        } else {
          while (particles.length < targetCount) {
            particles.push(makeParticle(true));
          }
        }
      };

      let tick = 0;
      const draw = () => {
        ctx.clearRect(0, 0, width, height);
        tick += 1;

        for (let i = 0; i < particles.length; i += 1) {
          const p = particles[i];
          p.y += p.vy;
          p.x += p.vx + Math.sin(tick * p.swayFreq + p.phase) * p.swayAmp;
          p.angle += p.spin;

          if (p.y > height + 12) {
            particles[i] = makeParticle(false);
            continue;
          }
          if (p.x < -12) p.x = width + 10;
          if (p.x > width + 12) p.x = -10;

          const shimmer = 0.18 + 0.54 * (0.5 + 0.5 * Math.sin(tick * p.twinkleSpeed + p.phase));
          ctx.save();
          ctx.globalAlpha = shimmer;
          ctx.fillStyle = p.color;
          ctx.shadowColor = "rgba(233, 197, 146, 0.55)";
          ctx.shadowBlur = p.isLeaf ? 6 : 4;

          if (p.isLeaf) {
            ctx.translate(p.x, p.y);
            ctx.rotate(p.angle);
            ctx.fillRect(-p.r, -p.r * 0.55, p.r * 2, p.r * 1.1);
          } else {
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fill();
          }
          ctx.restore();
        }

        rafId = window.requestAnimationFrame(draw);
      };

      const start = () => {
        if (!rafId && !document.hidden) {
          rafId = window.requestAnimationFrame(draw);
        }
      };

      const stop = () => {
        if (rafId) {
          window.cancelAnimationFrame(rafId);
          rafId = null;
        }
      };

      resize();
      start();
      window.addEventListener("resize", resize);
      document.addEventListener("visibilitychange", () => {
        if (document.hidden) stop();
        else start();
      });
    }
  }
});

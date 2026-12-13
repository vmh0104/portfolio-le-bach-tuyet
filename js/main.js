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
});

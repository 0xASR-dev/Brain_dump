(() => {
  const root = document.documentElement;
  const searchInput = document.querySelector("[data-search-input]");
  const cards = [...document.querySelectorAll("[data-card]")];
  const emptyState = document.querySelector("[data-empty]");
  const clearFilter = document.querySelector("[data-clear-filter]");
  let activeCategory = "";

  document.querySelectorAll("[data-theme-toggle]").forEach((button) => {
    button.addEventListener("click", () => {
      const isDark = root.dataset.theme !== "dark";
      root.dataset.theme = isDark ? "dark" : "light";
      button.setAttribute("aria-pressed", String(isDark));
      button.setAttribute("aria-label", isDark ? "Switch to light theme" : "Switch to dark theme");
    });
  });

  const updateArchive = () => {
    const query = searchInput?.value.trim().toLocaleLowerCase() ?? "";
    let visibleCount = 0;
    cards.forEach((card) => {
      const matchesText = card.dataset.search.includes(query);
      const matchesCategory = !activeCategory || card.dataset.category === activeCategory;
      const visible = matchesText && matchesCategory;
      card.hidden = !visible;
      visibleCount += Number(visible);
    });
    if (emptyState) emptyState.hidden = visibleCount > 0;
    if (clearFilter) clearFilter.hidden = !activeCategory && !query;
  };

  searchInput?.addEventListener("input", updateArchive);

  document.querySelectorAll("[data-filter-category]").forEach((link) => {
    link.addEventListener("click", () => {
      activeCategory = link.dataset.filterCategory;
      if (searchInput) searchInput.value = "";
      updateArchive();
      document.querySelector("#archive")?.scrollIntoView({ behavior: "smooth" });
    });
  });

  clearFilter?.addEventListener("click", () => {
    activeCategory = "";
    if (searchInput) searchInput.value = "";
    updateArchive();
    searchInput?.focus();
  });

  document.addEventListener("keydown", (event) => {
    if (
      event.key === "/" &&
      !event.metaKey &&
      !event.ctrlKey &&
      !event.altKey &&
      !["INPUT", "TEXTAREA"].includes(document.activeElement?.tagName ?? "")
    ) {
      event.preventDefault();
      searchInput?.focus();
    }
  });

  const slides = [...document.querySelectorAll("[data-slide]")];
  const carouselCount = document.querySelector("[data-carousel-count]");
  if (slides.length) {
    let currentSlide = 0;
    const updateCarousel = () => {
      slides.forEach((slide, index) => {
        slide.hidden = index !== currentSlide;
      });
      if (carouselCount) {
        carouselCount.textContent = `${String(currentSlide + 1).padStart(2, "0")} / ${String(slides.length).padStart(2, "0")}`;
      }
    };
    document.querySelector("[data-carousel-prev]")?.addEventListener("click", () => {
      currentSlide = (currentSlide + slides.length - 1) % slides.length;
      updateCarousel();
    });
    document.querySelector("[data-carousel-next]")?.addEventListener("click", () => {
      currentSlide = (currentSlide + 1) % slides.length;
      updateCarousel();
    });
    const controls = document.querySelector("[data-carousel-controls]");
    if (controls) controls.hidden = slides.length < 2;
    updateCarousel();
  }

  const progress = document.querySelector("[data-reading-progress]");
  if (progress) {
    let scheduled = false;
    const updateProgress = () => {
      const available = document.documentElement.scrollHeight - window.innerHeight;
      const fraction = available > 0 ? window.scrollY / available : 0;
      progress.style.width = `${Math.max(0, Math.min(1, fraction)) * 100}%`;
      scheduled = false;
    };
    window.addEventListener(
      "scroll",
      () => {
        if (!scheduled) {
          window.requestAnimationFrame(updateProgress);
          scheduled = true;
        }
      },
      { passive: true },
    );
    updateProgress();
  }

  const motionIsReduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const revealedText = document.querySelector("[data-scrub-text]");
  if (revealedText && !motionIsReduced && window.gsap && window.ScrollTrigger) {
    window.gsap.registerPlugin(window.ScrollTrigger);
    const text = revealedText.textContent.trim();
    revealedText.setAttribute("aria-label", text);
    revealedText.setAttribute("aria-live", "off");
    revealedText.setAttribute("aria-hidden", "false");
    revealedText.replaceChildren(
      ...text.split(/\s+/).map((word, index) => {
        const span = document.createElement("span");
        span.dataset.word = String(index);
        span.setAttribute("aria-hidden", "true");
        span.textContent = `${word} `;
        return span;
      }),
    );
    window.gsap.to(revealedText.querySelectorAll("[data-word]"), {
      opacity: 1,
      ease: "none",
      stagger: 0.08,
      scrollTrigger: {
        trigger: revealedText,
        start: "top 82%",
        end: "bottom 48%",
        scrub: 0.7,
      },
    });

    const pinnedTitle = document.querySelector("[data-pin-title]");
    const gallery = document.querySelector("[data-scroll-gallery]");
    if (pinnedTitle && gallery && window.gsap.matchMedia) {
      const responsiveMotion = window.gsap.matchMedia();
      responsiveMotion.add("(min-width: 681px)", () => {
        window.ScrollTrigger.create({
          trigger: gallery,
          pin: pinnedTitle,
          start: "top top+=46",
          end: "bottom bottom",
          invalidateOnRefresh: true,
        });
      });
    }
  }
})();

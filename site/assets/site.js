(() => {
  const root = document.documentElement;
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const searchInput = document.querySelector("[data-search-input]");
  const entries = [...document.querySelectorAll("[data-card]")];
  const filterButtons = [...document.querySelectorAll("[data-filter-category]")];
  const emptyState = document.querySelector("[data-empty]");
  const status = document.querySelector("[data-results-status]");
  let activeCategory = "";
  let lenis;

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
    entries.forEach((entry) => {
      const matchesQuery = entry.dataset.search.includes(query);
      const matchesCategory = !activeCategory || entry.dataset.category === activeCategory;
      const visible = matchesQuery && matchesCategory;
      entry.hidden = !visible;
      visibleCount += Number(visible);
    });
    filterButtons.forEach((button) => {
      const isActive = button.dataset.filterCategory === activeCategory;
      button.classList.toggle("is-active", isActive);
      button.setAttribute("aria-pressed", String(isActive));
    });
    if (emptyState) emptyState.hidden = visibleCount > 0;
    if (status) {
      status.textContent = `${visibleCount} ${visibleCount === 1 ? "note" : "notes"} shown`;
    }
  };

  searchInput?.addEventListener("input", updateArchive);
  filterButtons.forEach((button) => {
    button.addEventListener("click", () => {
      activeCategory = button.dataset.filterCategory;
      updateArchive();
    });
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

  const progress = document.querySelector("[data-reading-progress]");
  const updateReadingProgress = () => {
    if (!progress) return;
    const available = document.documentElement.scrollHeight - window.innerHeight;
    const fraction = available > 0 ? window.scrollY / available : 0;
    progress.style.width = `${Math.max(0, Math.min(1, fraction)) * 100}%`;
  };
  window.addEventListener("scroll", updateReadingProgress, { passive: true });
  window.addEventListener("resize", updateReadingProgress, { passive: true });

  if (!reducedMotion && window.Lenis && window.gsap && window.ScrollTrigger) {
    const gsap = window.gsap;
    const ScrollTrigger = window.ScrollTrigger;
    gsap.registerPlugin(ScrollTrigger);
    lenis = new window.Lenis({
      autoRaf: false,
      smoothWheel: true,
      syncTouch: false,
      lerp: 0.1,
    });
    const tick = (time) => lenis.raf(time * 1000);
    lenis.on("scroll", () => {
      ScrollTrigger.update();
      updateReadingProgress();
    });
    gsap.ticker.add(tick);
    gsap.ticker.lagSmoothing(0);

    const heroTitle = document.querySelector("[data-hero-title]");
    if (heroTitle) {
      gsap.fromTo(
        heroTitle,
        { clipPath: "inset(0 100% 0 0)" },
        { clipPath: "inset(0 0% 0 0)", duration: 0.9, ease: "power3.out", delay: 0.1 },
      );
    }

    const archiveTitle = document.querySelector("[data-archive-title]");
    if (archiveTitle) {
      gsap.fromTo(
        archiveTitle,
        { clipPath: "inset(0 0 100% 0)" },
        {
          clipPath: "inset(0 0 0% 0)",
          duration: 0.65,
          ease: "power3.out",
          scrollTrigger: {
            trigger: archiveTitle,
            start: "top 88%",
            once: true,
          },
        },
      );
    }

    const refresh = () => ScrollTrigger.refresh();
    window.addEventListener("load", refresh, { once: true });
    document.fonts?.ready.then(refresh);

    const handleVisibility = () => {
      if (document.hidden) {
        lenis.stop();
      } else {
        lenis.start();
        ScrollTrigger.refresh();
      }
    };
    document.addEventListener("visibilitychange", handleVisibility);
    window.addEventListener(
      "pagehide",
      () => {
        document.removeEventListener("visibilitychange", handleVisibility);
        gsap.ticker.remove(tick);
        lenis.destroy();
      },
      { once: true },
    );
  }

  updateArchive();
  updateReadingProgress();
})();

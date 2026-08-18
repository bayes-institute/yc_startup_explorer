# Investments

**URL:** https://www.cambio.ai/solution/investments
**Description:** Drive ROI from diligence to exit. Size retrofit opportunities, underwrite regulatory risk, and generate IC-ready reports aligned to fund strategy.

---

## Drive ROI, from diligence to disposition

### Don’t leave return on the table. Identify IRR upside in your underwriting through intelligent capex planning to win more deals

### Investment intelligence at deal speed

#### With Cambio, you can:

Get retrofit insights at acquisition

Automated retrofit opportunity analysis completed in days, not months – delivered during your DD window

Building-level capex forecasts with clear ROI and compliance risk exposures

Quantify retrofit upside and downside cases

01
Compare across deals and prioritize

Portfolio-wide retrofit intelligence across acquisitions to compare opportunities

Benchmark your live deal against the existing portfolio and other live deals

02
Assess regulatory risks that impact liquidity

Protect asset value by assessing regulatory risk at exit

Assess how an institutional next buyer will view the deal

03
Run sell / hold analysis for disposition

AI-powered scenario modeling: retrofit now vs hold and sell vs exit as-is

Quantify valuation impact of retrofits for next buyer positioning

04
Generate automated IC-ready reports

AI-generated IC memo appendix (acquisition) or dataroom materials for the next buyer (disposition)

Regulatory projections, capex estimates and timelines in investor-ready format

05

/* ================== DESKTOP ================== */
@media (min-width: 768px) {
  .w-tab-link .gap-4 {
    overflow: hidden;
    max-height: 0;
    opacity: 0;
    transition: none;
  }

  /* ONLY animate when this class is present */
  .w-tab-link .gap-4.is-animating {
    transition: max-height 220ms ease, opacity 180ms ease;
  }
}

/* ================== MOBILE ================== */
@media (max-width: 767px) {
  .tabs-mobile .tab {
    cursor: pointer;
  }

  /* GAP-4 inside tab */
  .tabs-mobile .tab .gap-4 {
    overflow: hidden;
    max-height: 0;
    opacity: 0;
    transition: max-height 300ms ease, opacity 200ms ease;
  }

  /* CONTENT BOXES hidden by default */
  .tab-content-box,
  .bg-solution,
  .video-investment {
    display: none;
    opacity: 0;
    padding-bottom: 0;
    margin-bottom: 0;
    transition: opacity 250ms ease, padding-bottom 250ms ease, margin-bottom 250ms ease;
  }

  /* OPEN STATE */
  .tab-content-box.is-open,
  .bg-solution.is-open,
  .video-investment.is-open {
    display: flex;
    flex-direction: column;
    opacity: 1;
    padding-bottom: 16px;
    margin-bottom: 16px;
  }

  /* IMAGE FADE-IN */
  .tab-content-box img,
  .bg-solution img {
    display: block;
    width: 100%;
    height: 280px;
    opacity: 0;
    transform: translateY(8px);
    transition: opacity 300ms ease, transform 300ms ease;
  }

  .tab-content-box.is-open img,
  .bg-solution.is-open img {
    opacity: 1;
    transform: translateY(0);
  }
}



document.addEventListener('DOMContentLoaded', () => {
  const BP = 767;
  const desktopTabs = [...document.querySelectorAll('.w-tab-link')];
  const mobileTabs = [...document.querySelectorAll('.tabs-mobile .tab')];

  const isMobile = () => window.innerWidth <= BP;

  /* ================== ANIMATION HELPERS ================== */
  function animateMaxHeight(el, targetHeight, duration = 800) {
    const startHeight = el.offsetHeight;
    const diff = targetHeight - startHeight;
    const startTime = performance.now();

    function step(time) {
      const elapsed = time - startTime;
      const t = Math.min(elapsed / duration, 1);
			const progress = 1 - Math.pow(1 - t, 3); // ease-out

      el.style.maxHeight = startHeight + diff * progress + 'px';
      el.style.opacity = progress;

      if (progress < 1) {
        requestAnimationFrame(step);
      } else {
        el.style.maxHeight = targetHeight + 'px';
        el.style.opacity = '1';
      }
    }

    requestAnimationFrame(step);
  }

  /* ================== DESKTOP GAP-4 ================== */
	function updateDesktopGap(initial = false) {
  let activeGap = null;

  desktopTabs.forEach(tab => {
    const gap = tab.querySelector('.gap-4');
    if (!gap) return;

    gap.classList.remove('is-animating');

    if (tab.classList.contains('w--current')) {
      activeGap = gap;
    } else {
      /* CLOSE IMMEDIATELY */
      gap.style.maxHeight = '0px';
      gap.style.opacity = '0';
    }
  });

  if (!activeGap) return;

  if (initial) {
    /* No animation on load */
    activeGap.style.maxHeight = activeGap.scrollHeight + 'px';
    activeGap.style.opacity = '1';
    return;
  }

  /* Animate ONLY the newly opened tab */
  requestAnimationFrame(() => {
    activeGap.classList.add('is-animating');
    activeGap.style.maxHeight = activeGap.scrollHeight + 'px';
    activeGap.style.opacity = '1';
  });
}


  // Run on page load
  updateDesktopGap(true);


  const desktopObserver = new MutationObserver(() => updateDesktopGap());
  desktopTabs.forEach(tab => {
    desktopObserver.observe(tab, { attributes: true, attributeFilter: ['class'] });
  });

  /* ================== MOBILE TABS ================== */
  function getContent(tab) {
    const el = tab.nextElementSibling;
    if (!el) return null;
    if (el.classList.contains('tab-content-box') || el.classList.contains('bg-solution') || el.classList.contains('video-investment')) return el;
    return null;
  }

  function closeAllMobile() {
    mobileTabs.forEach(tab => {
      const gap = tab.querySelector('.gap-4');
      if (gap) {
        gap.style.maxHeight = '0px';
        gap.style.opacity = '0';
      }

      const content = getContent(tab);
      if (content) {
        content.style.display = 'none';
        content.classList.remove('is-open');
      }
    });
  }

  function openMobile(tab) {
    const gap = tab.querySelector('.gap-4');
    if (gap) {
      gap.style.maxHeight = gap.scrollHeight + 'px';
      gap.style.opacity = '1';
    }

    const content = getContent(tab);
    if (!content) return;

    content.style.display = 'flex';
    content.classList.add('is-open');

    // Play Lotties/videos inside this content
    playMediaInBox(content);
  }

  /* ================== LOTTIE SUPPORT ================== */
  const lottieInstances = new Map();

  function initLotties(box) {
    const boxId = box.getAttribute('data-w-tab') || box.dataset.mobileId;
    if (!boxId || lottieInstances.has(boxId)) return lottieInstances.get(boxId) || [];

    const lotties = box.querySelectorAll('[data-animation-type="lottie"]');
    const instances = [];

    lotties.forEach(el => {
      el.removeAttribute('data-is-ix2-target');
      el.removeAttribute('data-animation-type');
      el.innerHTML = '';

      const anim = lottie.loadAnimation({
        container: el,
        renderer: el.getAttribute('data-renderer') || 'svg',
        loop: el.getAttribute('data-loop') === '1',
        autoplay: false,
        path: el.getAttribute('data-src'),
      });
      instances.push(anim);
    });

    if (instances.length) lottieInstances.set(boxId, instances);
    return instances;
  }

  function playMediaInBox(box) {
    const boxId = box.getAttribute('data-w-tab') || box.dataset.mobileId;
    const anims = lottieInstances.get(boxId) || initLotties(box) || [];

    anims.forEach(anim => {
      anim.stop();
      anim.resize();
      requestAnimationFrame(() => anim.play());
    });

    box.querySelectorAll('video').forEach(video => {
      video.pause();
      video.currentTime = 0;
      const p = video.play();
      if (p) p.catch(() => {});
    });
  }

  /* ================== EVENT LISTENERS ================== */
  mobileTabs.forEach((tab, index) => {
    const content = getContent(tab);
    if (content) content.dataset.mobileId = 'mobile-' + index;

    tab.addEventListener('click', () => {
      if (!isMobile()) return;
      const isOpen = content && content.classList.contains('is-open');

      closeAllMobile();
      if (!isOpen) openMobile(tab);
    });
  });

  /* ================== INITIAL LOAD ================== */
  if (isMobile() && mobileTabs.length) {
    mobileTabs.forEach(tab => {
      const content = getContent(tab);
      if (content) content.style.display = 'none';
    });
    openMobile(mobileTabs[0]);
  }

  /* ================== RESIZE HANDLER ================== */
  let mobileInitialized = false;
  window.addEventListener('resize', () => {
    if (isMobile()) {
      if (!mobileInitialized) {
        mobileTabs.forEach(tab => {
          const content = getContent(tab);
          if (content) content.style.display = 'none';
        });
        openMobile(mobileTabs[0]);
        mobileInitialized = true;
      }
    } else {
      mobileInitialized = false;
      mobileTabs.forEach(tab => {
        const gap = tab.querySelector('.gap-4');
        if (gap) {
          gap.style.maxHeight = '';
          gap.style.opacity = '';
        }
        const content = getContent(tab);
        if (content) {
          content.style.display = '';
          content.classList.remove('is-open');
        }
      });
      updateDesktopGap();
    }
  });
});





document.addEventListener('DOMContentLoaded', () => {
  const panes = document.querySelectorAll('.w-tab-pane');
  const lottieInstances = new Map();

  // Initialize Lotties in a pane
  function initLotties(pane) {
    const tabId = pane.getAttribute('data-w-tab');
    if (!tabId || lottieInstances.has(tabId)) return lottieInstances.get(tabId) || [];

    const lotties = pane.querySelectorAll('[data-animation-type="lottie"]');
    const instances = [];

    lotties.forEach(el => {
      if (el.closest('.w-background-video')) return;

      el.removeAttribute('data-is-ix2-target');
      el.removeAttribute('data-animation-type');
      el.innerHTML = '';

      const anim = lottie.loadAnimation({
        container: el,
        renderer: el.getAttribute('data-renderer') || 'svg',
        loop: el.getAttribute('data-loop') === '1',
        autoplay: false,
        path: el.getAttribute('data-src'),
      });

      instances.push(anim);
    });

    if (instances.length) lottieInstances.set(tabId, instances);
    return instances;
  }

  // Play Lotties and videos in a pane
  function playMediaInPane(pane) {
    const tabId = pane.getAttribute('data-w-tab');
    const anims = lottieInstances.get(tabId) || initLotties(pane) || [];

    anims.forEach(anim => {
      anim.stop();
      anim.resize();
      requestAnimationFrame(() => anim.play());
    });

    const videos = pane.querySelectorAll('video');
    videos.forEach(video => {
      video.pause();
      video.currentTime = 0;
      const p = video.play();
      if (p) p.catch(() => {});
    });
  }

  // Use MutationObserver to detect active tab changes
  panes.forEach(pane => {
    const observer = new MutationObserver(() => {
      if (pane.classList.contains('w--tab-active')) {
        playMediaInPane(pane);
      }
    });

    observer.observe(pane, { attributes: true, attributeFilter: ['class'] });
  });

  // Play media in initially active tab
  panes.forEach(pane => {
    if (pane.classList.contains('w--tab-active')) {
      playMediaInPane(pane);
    }
  });
});

Get retrofit insights at acquisition

Automated retrofit opportunity analysis completed in days, not months – delivered during your DD window

Building-level capex forecasts with clear ROI and compliance risk exposures

Quantify retrofit upside and downside cases01Compare across deals and prioritize

Portfolio-wide retrofit intelligence across acquisitions to compare opportunities

Benchmark your live deal against the existing portfolio and other live deals02Assess regulatory risks that impact liquidity

Protect asset value by assessing regulatory risk at exit

Assess how an institutional next buyer will view the deal03Run sell / hold analysis for disposition

AI-powered scenario modeling: retrofit now vs hold and sell vs exit as-is

Quantify valuation impact of retrofits for next buyer positioning04Generate automated IC-ready reports

AI-generated IC memo appendix (acquisition) or dataroom materials for the next buyer (disposition)

Regulatory projections, capex estimates and timelines in investor-ready format05

#### The optimal retrofit investment strategy for your underwriting - at your fingertips

#### Get started

Get in touch with our world-class Partner Strategy team

Share data room for your live deal

#### Quality assurance

Receive assessment of data quality and recommendations for next steps with the vendor

#### Receive IC memo appendix

AI-ranked retrofit opportunities with forecasted ROI, energy reduction and emissions reduction

Regulatory risk and future liquidity assessment

Ongoing command center to track and benchmark future deals

### FAQ

#### How is Cambio used in the underwriting process?

#### Does Cambio work with any asset class or geography?

#### How quickly can I receive my IC memo appendix?

#### How soon in the deal lifecycle can I engage Cambio for its analysis?

#### Is Cambio secure?

### Drive returns and impact with Cambio today

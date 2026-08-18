# Asset Management

**URL:** https://www.cambio.ai/solution/asset-management
**Description:** Portfolio intelligence for asset managers: AI-ranked retrofits, compliance risk mitigation, capex planning, and property-to-portfolio reporting in one platform.

---

## Drive NOI and asset value with AI-powered portfolio intelligence

### Eliminate hours of manual data collection and reporting so your team can focus on driving returns

### Intelligent asset management at scale

#### With Cambio, you can:

See your full asset picture - NOI, cash flow, and financing in one view

Pull information from different software products and documents

Analysis at your fingertips for every asset, every fund

01
Trace your numbers back to their source

Every figure traceable it its source system or document

Understand conflicts and variances in seconds

02
Surface risks, variances, and value-creation insights

Variance alerts against budget and prior periods, at asset and portfolio level

Grounded in your source system data, not sprawling across spreadsheets

AI-generated opportunities across leasing, debt, capex, and operations

03
Plan and track capital projects with confidence

Multi-year capital plans tied to building system health and hold period

Portfolio-wide CapEx spend tracking

Retrofit recommendations aligned to your hold period and return thresholds

04
Report seamlessly at the property, fund, or portfolio level

Budget reviews and business plans generated and customized to your templates

All teams across asset management, property management, and finance can work from a single source of truth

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
  .bg-solution {
    display: none;
    opacity: 0;
    padding-bottom: 0;
    margin-bottom: 0;
    transition: opacity 250ms ease, padding-bottom 250ms ease, margin-bottom 250ms ease;
  }

  /* OPEN STATE */
  .tab-content-box.is-open,
  .bg-solution.is-open {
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
    if (el.classList.contains('tab-content-box') || el.classList.contains('bg-solution')) return el;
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

Know what you own—down to the system level

Complete system inventory across every asset

Comprehensive tracking of all utilities and meters – across energy, water and waste01Get AI-powered retrofit recommendations that maximize returns

AI-ranked retrofit opportunities with forecasted ROI, energy reduction and emissions reduction

Identify regulatory compliance risk and fine exposures to protect liquidity02Plan and track capex with confidence

Budget-ready retrofit recommendations aligned to your hold period and return thresholds

Portfolio-wide capex spend tracking

Retrofit project manager with milestone tracking, ROI analysis and realized savings measurement03Execute efficiently with property managers and building engineering firms

Automated data collection workflows that eliminate back-and-forth with PMs

Real-time collaboration on retrofit implementation

Simple, action-oriented dashboards showing what needs to happen at each property04Report seamlessly at the property, fund, or portfolio level

Seamlessly share outcomes with LP investors, lenders and other stakeholders

Automated reporting to sustainability teams – all teams share a single source of truth05

#### The optimal retrofit investment strategy - at your fingertips

#### Get started

Get in touch with our world-class Partner Strategy team

Share your portfolio asset listing

Provide any utility or system data available

#### Quality assurance

Receive an assessment of how to improve data quality

Hands-on assist to track down utility or system data

#### Receive AI-powered retrofit analytics

AI-ranked retrofit opportunities with forecasted ROI, energy reduction and emissions reduction

Fund-level forecasting

Digitized system inventory

Ongoing command center to track execution and results

### FAQ

#### Does Cambio work with any asset class or geography?

#### How easy is it to onboard?

#### What if my company has unique processes for capex budgeting and reporting?

#### Will my team need extensive training?

#### Is Cambio secure?

### Drive returns and impact with Cambio today

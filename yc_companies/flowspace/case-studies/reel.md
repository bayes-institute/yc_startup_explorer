# Reel Paper: 50% More Capacity, 99.9% Accuracy | Flowspace

**URL:** https://flow.space/case-studies/reel
**Description:** See how Reel Paper uses Flowspace to centralize omnichannel fulfillment, increase capacity 50%, maintain 99.9% pick accuracy, and support retail growth.

---

## How Reel Paper scaled omnichannel fulfillment with Flowspace

#### Share

#### Talk to a fulfillment consultant today

Ship faster, smarter, nationwide
Simplify operations with seamless integrations
Grow confidently with full visibility

Talk to an Expert
Talk to an Expert

### Challenge

Reel Paper saw an incredible uptick in orders at the outset of the pandemic. The great toilet paper shortage of 2020 made paper products a hot commodity, and Reel needed to deliver for its customers.

Reel was working with a traditional 3PL, and the rapid increase in demand exposed its weaknesses. The 3PL was unable to keep up with order volume, and accountability became an issue as orders were shipped late or incorrectly. Lacking visibility into the supply chain and fulfillment process, Reel was unable to provide updates to customers regarding their orders.

Reel needed a partner able to handle the sustained increase in fulfillment volume as the company scaled, as well as improved visibility and control. At the same time, the company’s commitment to its customers and their rising expectations for fast delivery and widespread product availability led the company to seek solutions that could support omnichannel fulfillment and innovative delivery methods.

### Solution

Reel Paper turned to Flowspace for network optimization, omnichannel fulfillment, and the real-time visibility the platform provides.

Flowspace’s Network Optimization algorithm (which won the 2021 and 2023 Sustainability Service of the Year award) identified the optimal fulfillment centers for Reel and helped them decide where to allocate inventory.

The Flowspace software, integrated across Reel’s  network of fulfillment centers, provides real-time  visibility and the ability to manage orders, inventory, issues, and more, all in one system.

With integrations to every major ecommerce platform and marketplace, Reel enabled omnichannel fulfillment within the Flowspace platform. Reel now connects all its sales channels with Flowspace, including its DTC storefronts, multiple marketplaces, retail at Target, Gelson’s, Erewhon and Harris Teeter.

“We fulfill orders through multiple channels, and the Flowspace platform centralizes all fulfillment operations  in one place. It’s easy and efficient to manage orders and inventory for all channels, all in one system, where everyone has visibility and knows  what’s going on.”  – Hector Omoigui, Senior Operations Manager, Reel Paper

### Results

Flowspace’s 99.9% pick accuracy rate means customers get the right item every time, and costly errors are never a concern.

Reel’s products are fulfilled in three networked Flowspace locations across the country, and 98% of orders ship in Zones 1-5, ultimately reducing shipping distance and time to delivery for customers.

Reel’s fulfillment capacity has increased by more than 50%, and they’re able to add capacity as needed with the flexible, distributed Flowspace network. This allows Reel to carry more inventory and comfortably deliver on increased sales, without straining its labor force or forcing the need for overtime.

Reel has maintained an NPS score of +78 for the last year – a world-class rating in an industry that averages  a score of 44 – thanks in part to Reel’s omnichannel availability, as well its ability to provide customers with  real-time updates and issue resolution using Flowspace software.

“With Flowspace, my time is freed up to focus on other priorities. It’s been a huge part of our success.” – Hector Omoigui, Senior Operations Manager, Reel Paper

Contact Flowspace today to get started.

### Related articles

#### Made In

#### LifeAid

#### Proper Wild Cost Reduction

#### Emma Mattress

#### Proper Wild

#### Lion Pose

#### Reel

### Start simplifying fulfillment with Flowspace today

Discover how Flowspace can simplify fulfillment and help your brand scale faster, with no long-term contracts or hidden commitments.

Talk to an Expert
Talk to an Expert

### Footer

Fulfillment that grows with you

FULFILLMENT

Fulfillment Overview
DTC Ecommerce
B2B Retail
Managed Freight
Pod3PL
Warehouse Locations

PLATFORM

Platform Overview
Order Management
Inventory Management
Warehouse Management
FlowspaceAI
Network Optimization
Reporting
RetailOps
Integrations
EDI for Retail

RESOURCES

Resources Overview
Blog
News
Case Studies
Guides
Podcasts
Events
Webinars
Product Releases
Help Center
FAQ

OUR INDUSTRIES

Food and Beverage
Pet Products
Sports and Outdoors
Furniture and Home Goods
Cosmetics and Skincare
Health and Wellness

COMPANY

About Us
Careers
Sustainability
Customer Referral Program
Awards
Join Our Network
© Copyright 2026 All rights reserved.
Privacy PolicyTerms and ConditionsSystem Status

document.addEventListener("DOMContentLoaded", function() {
    const currentYear = new Date().getFullYear();
    const copyrightYearElements = document.querySelectorAll('.copyright-year');

    copyrightYearElements.forEach(function(element) {
      element.textContent = currentYear;
    });
  });

(function () {
    /* ── Wait for both fonts AND GSAP/plugins ── */
    const maxWait = 6000;
    const pollInterval = 50;

    function gsapReady() {
      return (
        typeof gsap !== "undefined" &&
        typeof SplitText !== "undefined" &&
        typeof ScrollTrigger !== "undefined"
      );
    }

    function waitForGsap() {
      return new Promise((resolve, reject) => {
        if (gsapReady()) return resolve();

        let elapsed = 0;
        const interval = setInterval(() => {
          elapsed += pollInterval;
          if (gsapReady()) {
            clearInterval(interval);
            resolve();
          } else if (elapsed >= maxWait) {
            clearInterval(interval);
            reject(new Error("GSAP not loaded within timeout"));
          }
        }, pollInterval);
      });
    }

    Promise.all([document.fonts.ready, waitForGsap()])
      .then(() => {
        gsap.registerPlugin(ScrollTrigger, SplitText);

        const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

        document.querySelectorAll('[data-animation-gsap="split-words"]').forEach((el) => {
          if (!el.textContent.trim()) return;

          if (prefersReducedMotion) {
            gsap.set(el, { opacity: 1 });
            return;
          }

          gsap.set(el, { opacity: 1 });

          const split = SplitText.create(el, {
            type: "words",
            mask: "words",
            wordsClass: "word",
          });

          const isDark = !!el.closest(".gradient_dark");
          if (isDark) {
            split.words.forEach((word) => {
              word.style.background =
                "radial-gradient(76.88% 40.1% at 50% 50%, #ffffff 38.46%, rgba(255, 255, 255, 0.7) 100%)";
              word.style.webkitBackgroundClip = "text";
              word.style.backgroundClip = "text";
              word.style.webkitTextFillColor = "transparent";
            });
          }

          const tl = gsap.timeline({ paused: true });

          tl.from(split.words, {
            yPercent: 110,
            delay: 0.2,
            duration: 0.8,
            stagger: { amount: 0.5 },
          });

          const rect = el.getBoundingClientRect();
          const isInView = rect.top < window.innerHeight && rect.bottom > 0;

          if (isInView) {
            tl.play();
          } else {
            ScrollTrigger.create({
              trigger: el,
              start: "top 93%",
              toggleActions: "play none none none",
              animation: tl,
            });
          }
        });
      })
      .catch((err) => {
        console.warn("Split animation skipped:", err.message);
        /* Fallback: reveal all hidden elements */
        document.querySelectorAll('[data-animation-gsap="split-words"]').forEach((el) => {
          el.style.opacity = "1";
        });
      });
  })();



  document.addEventListener("DOMContentLoaded", function () {
    if (typeof ScrollTrigger === "undefined") return;

    function debounce(func, delay) {
      let timer;
      return function () {
        clearTimeout(timer);
        timer = setTimeout(func, delay);
      };
    }

    setTimeout(() => ScrollTrigger.refresh(), 200);

    const debouncedRefresh = debounce(() => ScrollTrigger.refresh(), 150);
    new ResizeObserver(debouncedRefresh).observe(document.documentElement);
  });



(function () {
  function gsapReady() {
    return typeof gsap !== "undefined" && typeof ScrollTrigger !== "undefined";
  }

  function init() {
    gsap.registerPlugin(ScrollTrigger);

    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    // Map attribute values to from-vars
    const animations = {
      "fade-up":    { opacity: 0, y: 20 },
      "fade-down":  { opacity: 0, y: -20 },
      "fade-right": { opacity: 0, x: -20 },
      "fade-left":  { opacity: 0, x: 20 },
      "fade":       { opacity: 0 },
      "zoom-in":    { opacity: 0, scale: 0.95 },
    };

    document.querySelectorAll("[data-animation-gsap]").forEach((el) => {
      const type  = el.getAttribute("data-animation-gsap");
      const delay = parseFloat(el.getAttribute("data-animation-delay") || 0);
      const fromVars = animations[type];
      if (!fromVars) return;

      if (prefersReducedMotion) {
        gsap.set(el, { opacity: 1, x: 0, y: 0, scale: 1 });
        return;
      }

      gsap.set(el, fromVars);

      ScrollTrigger.create({
        trigger: el,
        start: "top 88%",
        once: true,
        onEnter: () => {
          gsap.to(el, {
            opacity: 1,
            x: 0,
            y: 0,
            scale: 1,
            duration: 0.6,
            delay,
            ease: "power2.out",
            clearProps: "transform",
          });
        },
      });
    });
  }

  // Wait for GSAP
  let elapsed = 0;
  const interval = setInterval(() => {
    elapsed += 50;
    if (gsapReady()) { clearInterval(interval); init(); }
    else if (elapsed >= 6000) clearInterval(interval);
  }, 50);
})();

/* CookieYes / CKY cookie banner button contrast fixes */

.cky-consent-container .cky-btn,
.cky-modal .cky-btn {
  font-weight: 600 !important;
  border-width: 1px !important;
  border-style: solid !important;
  opacity: 1 !important;
}

/* Customize button */
.cky-consent-container .cky-btn-customize,
.cky-modal .cky-btn-customize {
  color: #0B1B33 !important;
  background-color: #FFFFFF !important;
  border-color: #0B1B33 !important;
}

/* Reject All button */
.cky-consent-container .cky-btn-reject,
.cky-modal .cky-btn-reject {
  color: #0B1B33 !important;
  background-color: #FFFFFF !important;
  border-color: #0B1B33 !important;
}

/* Accept All button */
.cky-consent-container .cky-btn-accept,
.cky-modal .cky-btn-accept {
  color: #FFFFFF !important;
  background-color: #0B1B33 !important;
  border-color: #0B1B33 !important;
}

/* Hover / focus states */
.cky-consent-container .cky-btn-customize:hover,
.cky-consent-container .cky-btn-reject:hover,
.cky-modal .cky-btn-customize:hover,
.cky-modal .cky-btn-reject:hover {
  color: #FFFFFF !important;
  background-color: #0B1B33 !important;
  border-color: #0B1B33 !important;
}

.cky-consent-container .cky-btn-accept:hover,
.cky-modal .cky-btn-accept:hover {
  color: #FFFFFF !important;
  background-color: #3498DB !important;
  border-color: #3498DB !important;
}

/* Keyboard accessibility */
.cky-consent-container .cky-btn:focus-visible,
.cky-modal .cky-btn:focus-visible {
  outline: 3px solid #3498DB !important;
  outline-offset: 3px !important;
}

#### Fulfillment that grows with you

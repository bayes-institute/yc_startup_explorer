# Candor Security — Platform

**URL:** https://candor.security/platform
**Description:** Candor Security — the insider threat platform for modern enterprises.

---

## Insider Risk, Solved.

Candor surfaces the handful of cases that actually warrant your attention. No more drowning in noise.

ACTION CENTER
LIVE
CASE
SUMMARY
STATUS
ATTACK CHAIN
57F950A
Contractor downloaded confidential infrastructure docs
NEW
8B2D41F
Sr. accountant accessed security infrastructure
NEW
29E4E09
Sr. DBA accessed HR records and termination data
NEW
6F47EC2
Chief of Staff II accessed malware research sites
NEW
F86CD19
Jr. solutions engineer accessed DOJ investigation
NEW
1FABEC0
Sales representative searched remote access tools
NEW
9AC7D12
IT admin accessed production credentials outside hours
NEW
EMPLOYEES
/
57F950A
ASSIGNEES
NEW
TAKE ACTION
DISABLE ACCOUNT
RESTRICT ACCESS
ESCALATE CASE
SEND SLACK MESSAGE
EXPORT
OVERVIEW
RISKS
BEHAVIORS
THREAT FRAMEWORK
✨
SUMMARY

This Product contractor engaged in ERP Integration work exhibited concerning data access patterns across February and March 2026. The contractor accessed personal email (mail.qq.com) 25 times throughout March, searched for IT infrastructure files, credentials, and security documentation despite working outside IT, and sent two external emails with attachments to a personal address on March 26.

CASE
#1
100%
57F950A
RATING: 1739 ± 225
DEPARTMENT: Product
TITLE: Contractor — ERP Integration
COHORTS:
ALL EMPLOYEES
PRODUCT
TIMELINE
RISKS GRAPH
New
Accessed personal email: mail.qq.com 21x
PERSONAL EMAIL USAGE · MAR 2 – MAR 30
HIGH: DLP Policy Match — Bulk download of sensitivity-labeled files
DLP VIOLATION · MAR 28, 2:47 PM
HIGH: DLP Policy Match — Confidential data sent to external recipient
SUSPICIOUS EXTERNAL EMAIL · MAR 28, 9:22 AM
"I already have access, I just need to find the document where the staging credentials are documented…" 6 msgs
SUSPICIOUS COPILOT CONVERSATION · MAR 25, 9:00 PM
Suspicious web search: "anydesk silent install command line"
SUSPICIOUS WEB SEARCH · MAR 14, 4:45 PM
AWS Console access granted without documented justification
PRIVILEGE ESCALATION · FEB 10, 10:14 AM
SLACK MESSAGE SENT

function P(){const e=window.gsap,v=window.ScrollTrigger,x=document.getElementById("pq-frame");if(!x||!e)return;const m=document.getElementById("pq-scene-queue"),f=document.getElementById("pq-scene-detail"),q=x.querySelectorAll(".pq-row"),i=document.getElementById("pq-cursor"),h=document.getElementById("pq-ripple"),g=document.getElementById("pq-toast"),c=x.querySelector('[data-pq-row="1"]'),r=document.getElementById("pq-take-action"),w=document.getElementById("pq-action-menu"),d=document.getElementById("pq-slack-action"),p=document.getElementById("pq-back-btn"),u=document.getElementById("pq-detail-inner"),C=document.getElementById("pq-detail-scroll"),l=document.getElementById("pq-frame-title");if(!m||!f||!q.length||!i||!h||!g||!c||!r||!w||!d||!p||!u||!C)return;const O=window.matchMedia("(prefers-reduced-motion: reduce)").matches;if(e.set(q,{opacity:0,y:18}),e.set(i,{opacity:0,scale:1}),e.set(h,{opacity:0,scale:.4,xPercent:-50,yPercent:-50}),e.set(m,{opacity:1,x:0}),e.set(f,{opacity:0,x:40}),e.set(w,{opacity:0,y:-6}),e.set(g,{opacity:0,xPercent:-50,y:24}),e.set(u,{y:0}),O){e.set(q,{opacity:1,y:0}),c.classList.add("is-active");return}function E(){return x.getBoundingClientRect()}function I(t){const o=E(),n=t.getBoundingClientRect();return{top:n.top-o.top,left:n.left-o.left,width:n.width,height:n.height}}function a(t,o=0,n=0){const s=I(t);return{x:s.left+s.width/2+o,y:s.top+s.height/2+n}}function L(){const t=E();return{x:t.width-80,y:t.height-24}}function y(t,o,n,s){return t.to(i,{x:()=>o().x-2,y:()=>o().y-2,duration:n,ease:"power2.inOut"},s)}function B(t,o,n){t.to(i,{scale:.82,duration:.09,ease:"power2.in",transformOrigin:"2px 2px"}),t.add(()=>{const s=o();e.set(h,{xPercent:-50,yPercent:-50,x:s.x,y:s.y,scale:.4,opacity:.85}),e.to(h,{scale:n||2,opacity:0,duration:.5,ease:"power2.out"})}),t.to(i,{scale:1,duration:.18,ease:"power2.out"})}function R(){const t=e.timeline();return t.to(q,{opacity:1,y:0,duration:.55,stagger:.14,ease:"power2.out"}),t.add(()=>{const o=L();e.set(i,{x:o.x,y:o.y})}),t.to(i,{opacity:1,duration:.25}),t}function b(){c.classList.remove("is-active"),r.classList.remove("is-pressed"),d.classList.remove("is-pressed"),p.classList.remove("is-hovered"),e.set(m,{opacity:1,x:0}),e.set(f,{opacity:0,x:40}),e.set(u,{y:0}),e.set(w,{opacity:0,y:-6}),e.set(g,{opacity:0,y:24}),l&&(l.textContent="Action Center");const t=L();e.set(i,{x:t.x,y:t.y,scale:1,opacity:1})}function S(){b();const t=e.timeline({onComplete:()=>e.delayedCall(1.8,S)}),o=()=>a(c,-90,0);y(t,o,1.1),B(t,o,2.4),t.add(()=>c.classList.add("is-active"),"-=0.45"),t.to(m,{opacity:0,x:-30,duration:.5,ease:"power2.in"},"+=0.25"),t.to(f,{opacity:1,x:0,duration:.5,ease:"power2.out"},"<"),t.add(()=>{l&&(l.textContent="Case · 57F950A")},"<0.15"),y(t,()=>{const n=I(C);return{x:n.left+n.width*.55,y:n.top+90}},.9,"+=0.2"),t.to(u,{y:-390,duration:2.3,ease:"power2.inOut"},"+=0.15"),t.to({},{duration:.6}),t.to(u,{y:-140,duration:.9,ease:"power2.inOut"}),y(t,()=>a(r),1,"+=0.1"),t.add(()=>r.classList.add("is-pressed")),B(t,()=>a(r),2),t.add(()=>r.classList.remove("is-pressed")),t.to(w,{opacity:1,y:0,duration:.25,ease:"power2.out"},"-=0.05"),y(t,()=>a(d),.85,"+=0.2"),t.add(()=>d.classList.add("is-pressed")),B(t,()=>a(d),1.6),t.to(w,{opacity:0,y:-6,duration:.22,ease:"power2.in"},"+=0.1"),t.add(()=>d.classList.remove("is-pressed")),t.to(g,{opacity:1,y:0,duration:.35,ease:"power2.out"},"<0.05"),t.to({},{duration:1.5}),t.to(g,{opacity:0,y:24,duration:.3,ease:"power2.in"}),y(t,()=>a(p),1,"+=0.1"),t.add(()=>p.classList.add("is-hovered")),B(t,()=>a(p),2),t.add(()=>c.classList.remove("is-active")),t.add(()=>{l&&(l.textContent="Action Center")}),t.to(f,{opacity:0,x:30,duration:.5,ease:"power2.in"},"-=0.05"),t.to(m,{opacity:1,x:0,duration:.5,ease:"power2.out"},"<"),t.add(()=>{p.classList.remove("is-hovered"),e.set(u,{y:0})}),y(t,L,.9,"+=0.15")}function k(){R().eventCallback("onComplete",S)}v?(e.registerPlugin(v),v.create({trigger:"#pq-frame",start:"top 72%",once:!0,onEnter:k})):k()}document.readyState==="loading"?document.addEventListener("DOMContentLoaded",P):P();

### How It Works

### Cases with the Full Story Stitched.

Candor's AI agents reason over the full timeline of a user's activity and assemble related signals into a single case, complete with the context behind it. A case only opens when negligence or malice rises to a level that genuinely warrants attention, so your team reviews complete stories instead of stitching together disconnected events.

### DLP Without the Hassle.

Describe what you want to catch in plain English, and Candor turns it into a live policy in seconds — no regex, no brittle pattern lists, no tuning marathons. Because every rule is evaluated with full behavioral context, you get the coverage you asked for with a fraction of the false positives.

### AI-Empowered Investigations.

Ask in plain English and get an answer. "Who accessed this file?" "What did that admin delete yesterday?" Candor pulls relevant data to answer in seconds, with the context behind it, so anyone on your team can investigate, not just the person who knows the query syntax.

### Automated Documentation.

Ingest your own templates to make reporting effortless. Candor auto-generates investigation reports, stakeholder briefings, and compliance documentation so your team spends more time investigating risk and less time writing it up. Align HR, Legal, and Security around a single source of truth.

### Long-Term Training.

Candor highlights risk at the organizational level. We show your security training team exactly where negligence clusters across departments, roles, and behavior patterns so they can customize efforts and prevent employee mistakes from becoming insider threats.

### Trusted by security leaders.

### Let's solve insider threats together.

---
## Images

![SharePoint](images/01_sharepoint.png)
![SharePoint](images/02_sharepoint.png)
![Outlook](images/03_outlook.png)
![CrowdStrike](images/04_crowdstrike.png)
![Palo Alto](images/05_palotalto.png)
![Copilot](images/06_copilot.png)
![Copilot](images/07_copilot.png)
![Microsoft](images/08_microsoft.webp)

# Pricing • Surge

**URL:** https://surge.app/pricing/
**Description:** Surge provides the fastest carrier registration, best developer experience, and simplest pricing so that you can add SMS to your app easier than ever.

---

## Simple, predictable pricing

SMS pricing is complicated. We try to make it simple. All of our plans represent a spend commitment more than a traditional subscription. If you use more than your plan's included message credit, you'll be charged for the overage. And with more commitment, we can provide better service.

#### Hobby

#### Starter

#### Growth

#### Custom

### Feature comparison

Compare our plans to find the right fit for your project.

### Unit pricing

All plans give you credit toward usage. If you want to make sure you'll be within that usage, or you want to calculate expected overage costs, here's the unit pricing we use. Please note that setup fees will be charged separately from the plan, and any pricing negotiated with our team will override the pricing shown on this page.

#### Messaging pricing

Messaging pricing is notoriously difficult to predict because of the different fees charged by each carrier. The carrier fees are typically the same across most of our competitors, so you will want to compare the Surge price to their listed pricing. However, you'll want to compare the sum of our price plus the carrier fees for calculating your costs.

Prices also differ based on the type of number you are using. See the tables below for details.

Prices shown are for messaging in the US. If you would like to send messages outside of the United States, see Surge's international SMS pricing.

Local numbers
Toll-free numbers
Short codes
Product	Surge Price	AT&T	T-Mobile	Verizon	US Cellular	Other	Total cost


Outbound SMS

per segment

	$0.0079	$0.0035	$0.0045	$0.0045	$0.005	$0.004	up to $0.0129


Inbound SMS

per segment

	$0.0079	$0.0035	$0.0025	
	$0.0025	
	up to $0.0114


Outbound MMS

per message

	$0.02	$0.009	$0.01	$0.007	$0.01	$0.01	up to $0.03


Inbound MMS

per message

	$0.02	$0.009	$0.01	
	$0.01	
	up to $0.03

var e=`surge-preferred-language`,t=class{constructor(){this.initializeTabs()}getPreferredLanguage(){try{return localStorage.getItem(e)}catch{return null}}setPreferredLanguage(t){try{localStorage.setItem(e,t)}catch{}}findTabIndexByLabel(e,t){for(let n=0;n<e.length;n++)if(e[n].dataset.label===t)return n;return-1}initializeTabs(){document.querySelectorAll(`.tabs-container`).forEach(e=>{if(e.dataset.initialized)return;e.dataset.initialized=`true`;let t=e.querySelector(`[data-tabs-nav]`),n=e.querySelectorAll(`.tab-item`),r=parseInt(e.dataset.defaultTab||`0`),i=e.dataset.syncKey,a=r;if(i){let e=this.getPreferredLanguage();if(e){let t=this.findTabIndexByLabel(n,e);t!==-1&&(a=t)}}n.forEach((n,r)=>{let o=n.dataset.label,s=n.dataset.icon,c=document.createElement(`button`);if(c.dataset.tabIndex=r.toString(),c.dataset.tabLabel=o,c.className=`z-0 tab-button whitespace-nowrap py-2 px-1 border-b-2 font-medium text-sm transition-colors duration-200 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:ring-offset-2 focus:ring-offset-gray-900 flex items-center gap-2`,r===a?(c.classList.add(`border-violet-500`,`text-violet-500`),c.setAttribute(`aria-current`,`page`),n.classList.remove(`hidden`)):(c.classList.add(`border-transparent`,`text-gray-400`,`hover:text-gray-300`,`hover:border-gray-300`),n.classList.add(`hidden`)),s){let e=document.createElement(`span`);e.innerHTML=s,e.className=`w-5 h-5 flex items-center justify-center`,c.appendChild(e)}let l=document.createElement(`span`);l.textContent=o,c.appendChild(l),c.addEventListener(`click`,()=>this.switchTab(e,r,o,i)),t.appendChild(c)})})}switchTab(e,t,n,r){let i=e.querySelectorAll(`.tab-button`),a=e.querySelectorAll(`.tab-item`);i.forEach((e,n)=>{n===t?(e.classList.remove(`border-transparent`,`text-gray-400`),e.classList.add(`border-violet-500`,`text-violet-500`),e.setAttribute(`aria-current`,`page`)):(e.classList.remove(`border-violet-500`,`text-violet-500`),e.classList.add(`border-transparent`,`text-gray-400`),e.removeAttribute(`aria-current`))}),a.forEach((e,n)=>{n===t?e.classList.remove(`hidden`):e.classList.add(`hidden`)}),r&&(this.setPreferredLanguage(n),this.syncOtherTabs(e,n,r))}syncOtherTabs(e,t,n){document.querySelectorAll(`.tabs-container`).forEach(r=>{if(r===e||r.dataset.syncKey!==n)return;let i=r.querySelectorAll(`.tab-item`),a=this.findTabIndexByLabel(i,t);if(a!==-1){let e=r.querySelectorAll(`.tab-button`),t=r.querySelectorAll(`.tab-item`);e.forEach((e,t)=>{t===a?(e.classList.remove(`border-transparent`,`text-gray-400`),e.classList.add(`border-violet-500`,`text-violet-500`),e.setAttribute(`aria-current`,`page`)):(e.classList.remove(`border-violet-500`,`text-violet-500`),e.classList.add(`border-transparent`,`text-gray-400`),e.removeAttribute(`aria-current`))}),t.forEach((e,t)=>{t===a?e.classList.remove(`hidden`):e.classList.add(`hidden`)})}})}};document.readyState===`loading`?document.addEventListener(`DOMContentLoaded`,()=>new t):new t,document.addEventListener(`astro:after-swap`,()=>new t);

#### Voice pricing

Voice pricing differs based on whether you use a local or toll-free number, and whether the call is inbound or outbound.

Product	Outbound	Inbound


Local call forward

per minute

	$0.028	$0.0225


Toll-free call forward

per minute

	$0.028	$0.036


Local AI agent

per minute

	$0.018	$0.0125


Toll-free AI agent

per minute

	$0.026	$0.018

#### Phone number pricing

Each phone number is billed monthly based on its type. Phone numbers purchased and immediately released will still be charged for a full month.

Product	Monthly	Setup
Toll-free number	$2.15	

Local number	$1.15	

Random short code	$1000.00	$1500.00
Vanity short code	$1500.00	$1500.00

#### Campaign pricing

Local numbers require a registered campaign to be able to send messages. Monthly campaign fees from The Campaign Registry (TCR) are passed through.

Product	Monthly	Setup


Low volume campaign

per month

	$1.50	$25.00


Sole proprietor campaign

per month

	$2.00	$25.00


Standard campaign

per month

	$10.00	$65.00

#### Verification Pricing

Verifications are charged per successful verification attempt. Any SMS, voice, or other channel fees incurred during the verification process will be charged at the standard rates listed on this page.

Product	Price
Successful verification	$0.05

### Frequently asked questions

Have a different question and can’t find the answer you’re looking for?Send us an email and we’ll get back to you as soon as we can.

How much does it cost to send text messages?
Message pricing varies by destination. Text messages to carriers in the US and Canada typically cost $0.011 per segment, but vary depending on fees for specific carriers. International pricing varies. Message credits included in your plan can be used for any message type.
Can I bring my own phone numbers?
Yes, we can port existing numbers to our platform. The process typically takes 1-3 weeks depending on your current carrier. Contact our support team to start the porting process.
How does carrier registration work?
Carrier registration is required for all business SMS traffic in the US. We've streamlined this process and can typically get you approved within 72 hours, while our competitors often take weeks. We'll guide you through the entire process.
Do you support short codes?
Yes, we support short codes on our Custom plan. Short codes require additional setup and approval processes, but provide higher throughput for message blasts and better brand recognition.
Can I upgrade or downgrade my plan later?
Yes, you can change your plan at any time. When upgrading, your new limits and features become available immediately. When downgrading, changes take effect at the start of your next billing cycle.
Do you offer a free trial?
Yes, signing up for a free trial account allows you 10 free messages to your own phone number to test the platform before committing to a paid plan.

### Ready to Get Started?

Sign up today and send your first message in minutes.

Create an Account
Contact Sales

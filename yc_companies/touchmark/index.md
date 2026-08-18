# Touchmark — Market for AI model-inference

**URL:** https://touchmark.ai
**Description:** Market for AI model-inference — future capacity, bought today.

---

## touchmαrk

Market for AI model-inference — future capacity, bought today.

### AI capacity has no market. Every reserved deal is a private negotiation.

Today a reserved-capacity deal is negotiated privately — the price depends on who's asking, and the commitment can't be resold. Power, oil and grain trade forward on open markets. AI capacity doesn't yet.

FOR COMPANIES
Once you commit, you're stuck.

Committing forward is how you get a real discount, so companies commit. But there's no exit: if plans change or usage drops, the contract stays and you keep paying for capacity you won't use. You want the discount and a way out — today you can't have both.

FOR PROVIDERS
GPUs are financed on a guess.

A GPU buildout is committed years ahead; the revenue that pays for it arrives month by month. Providers can't see forward demand and face limitations in future capacity sales — so there's no revenue locked against the spend, and nothing to plan the next buildout on.

THE FIX
Give it a market.

Touchmark puts reserved capacity on a live order book. Buyers get the discount at a posted price; providers sell forward against demand they can see.

@media (max-width: 640px) {
          .problem-grid { grid-template-columns: 1fr !important; }
        }

#### Once you commit, you're stuck.

Committing forward is how you get a real discount, so companies commit. But there's no exit: if plans change or usage drops, the contract stays and you keep paying for capacity you won't use. You want the discount and a way out — today you can't have both.

#### GPUs are financed on a guess.

A GPU buildout is committed years ahead; the revenue that pays for it arrives month by month. Providers can't see forward demand and face limitations in future capacity sales — so there's no revenue locked against the spend, and nothing to plan the next buildout on.

#### Give it a market.

Touchmark puts reserved capacity on a live order book. Buyers get the discount at a posted price; providers sell forward against demand they can see.

### Discover the price of intelligence.

Standard capacity contracts on a live order book. The open market gives both sides a better deal than a private negotiation.

FOR BUYERS
Commit early. Pay less.

Buy inference capacity in advance at a significant discount — a fixed block of tokens on a named open model for a delivery month, served through one OpenAI-compatible key. Draw it down at your pinned per-token rates from the month’s first day.

—
Up to 20% off list for committing ahead
—
A posted price, pinned the moment you buy
—
No negotiation, no custom terms
Buy inference
FOR PROVIDERS
Sell forward. Fund the buildout.

Sell model capacity in advance to lock in revenue and finance GPU spend ahead of time. The order book shows demand at each delivery month, so GPU commitments are planned against orders already in hand. You set the price and the floor; delivery stays on your endpoints.

—
Revenue committed before the month starts
—
Demand visible by delivery month
—
Settlement handled by the market
List model capacity

#### Commit early. Pay less.

Buy inference capacity in advance at a significant discount — a fixed block of tokens on a named open model for a delivery month, served through one OpenAI-compatible key. Draw it down at your pinned per-token rates from the month’s first day.

—
Up to 20% off list for committing ahead
—
A posted price, pinned the moment you buy
—
No negotiation, no custom terms

#### Sell forward. Fund the buildout.

Sell model capacity in advance to lock in revenue and finance GPU spend ahead of time. The order book shows demand at each delivery month, so GPU commitments are planned against orders already in hand. You set the price and the floor; delivery stays on your endpoints.

—
Revenue committed before the month starts
—
Demand visible by delivery month
—
Settlement handled by the market

### Contracts for both sides of the market.

Volume contracts are live today — synthetic-unit and graded series are coming soon.

#### GLM 5.2

MODEL
GLM 5.2
VOLUME
1 B
WINDOW
Sep 1 – Oct 1
SCOPE
Tokens
DELIVERY
Connects to your API key
usable from Sep 1
SETTLEMENT
BALANCE
PRICE
$3,520

WHAT YOU GET
A fixed 1,000,000,000-Token allocation on GLM 5.2 — 1 Token = 1 output token; input counts at ×0.32, cache reads at ×0.06. You connect it to your API key and call the model as usual.
PRICING
Bought at the live best ask on a two-sided book. Today every delivery month quotes $3,520 against $4,400 at list — the curve’s 20% early-commitment cap; the discount shrinks as a month nears maturity.
SETTLEMENT
Funded from your USD balance: a synchronous purchase, the price pinned the moment you click. Sales final.
RESALE
Not available on this shelf yet — resale needs the provider’s consent, which is pending. Buy what you’ll use: unused Tokens expire when the delivery window closes.

#### Kimi-X

MODEL
Kimi-X · unreleased
VOLUME
10,000SU
WINDOW
Dec 1 – Jan 1
SCOPE
synthetic units
QUOTED IN
Synthetic units of work
settles into Tokens at launch
SETTLEMENT
INTO TOKENS
PRICE
$0.29 / unit

QUOTED IN
Synthetic units — a cross-model unit of work, sized on a fixed, versioned benchmark set. You can’t quote tokens on a model nobody has run; you can quote the work.
SETTLES
At launch, Kimi-X runs the same set, its token appetite is measured, and each unit converts into a concrete Token allocation on the model.
EITHER WAY
A hungry model settles into more Tokens, an efficient one into fewer — the work you hold is constant.
SIZING
Your Tokens per month ÷ your current model’s per-unit appetite = the units you need. 10,000 units ≈ a 1B-Token month on Kimi K3 Fast, today’s yardstick.

#### Kimi K3 Fast

MODEL
Kimi K3 Fast
VOLUME
1 B
WINDOW
Nov 1 – Dec 1
SCOPE
Tokens
DELIVERY
Connects to your API key
usable from Nov 1
SETTLEMENT
BALANCE
PRICE
$18,000

WHAT YOU GET
A fixed 1,000,000,000-Token allocation on Kimi K3 Fast, the premium block on the shelf — 1 Token = 1 output token; input counts at ×0.20, cache reads at ×0.02.
PRICING
The far end of the curve: $18,000 for November against $22,500 at list — the same 20% early-commitment cap every listed month wears today.
SETTLEMENT
Funded from your USD balance: synchronous, the price pinned at click. Sales final.
RESALE
Not available on this shelf yet — resale needs the provider’s consent, which is pending. Buy what you’ll use: unused Tokens expire when the delivery window closes.

#### Graded blend

MODEL
Withheld — routed
VOLUME
1 B
WINDOW
Oct 1 – Nov 1
SCOPE
per eval window
GUARANTEE
Served output clears GPQA ≥ 0.62 …
scored by the judge
SETTLEMENT
DNP
PRICE
$5,900

GUARANTEE
Requests route to whichever model clears the floor; served output holds a GPQA score of 0.62 across each eval window.
VERIFIED BY
the Touchmark judge — every routed call is scored
PRICING
$5,900 for the 1B-Token block against ~$4,400 at list — the premium buys the floor.
ON FAILURE
a call that fails the grade is not charged

### The price is a curve.

The market below is illustrative — 1B-token blocks on one model, one delivery month each. Committing ahead is what earns the discount: today every listed month fills at 80% of list — the curve's cap — and the discount shrinks as a month nears maturity.

Example: what a 1B-token block yields on your traffic — drag the handles to your expected raw-token mix.

GLM 5.2
GLM 5.2 Fast
Kimi K3 Fast
1 TOKEN = 1 OUTPUT · INPUT ×0.32 · CACHE READ ×0.06
EXPECTED TRAFFIC MIX
Reset to typical agent mix

Input 35% ≈ 1.44B · Output 10% ≈ 410.1M · Cached 55% ≈ 2.26B — of 1.00B Tokens

SEP26 contract $3,520 ÷ 4.10B raw tokens ≈ $0.86 per 1M raw — at your mix.

### Buy capacity on models that don't exist yet.

You can't quote tokens on an unreleased model — nobody knows how efficient it will be. So capacity is quoted in synthetic units — units of work on a fixed benchmark set — and settles into Tokens once the model ships and its appetite is measured. The work you buy is constant; only the meter changes. Coming soon — Kimi-X is first in line.

MODEL
THE SAME 1,000 TASKS
WORK
TOKENS
illustrative
Kimi K3 Fast
LIVE
0
0.00M
GLM 5.2
LIVE
0
0.00M
GLM 5.2 Fast
LIVE
0
0.00M
Kimi-X
UNRELEASED
0
measuring…

### Best price for committing early — a posted price, pinned the moment you buy.

@media (min-width: 641px) and (max-width: 949px) {
            .hiw-grid { grid-template-columns: repeat(2, 1fr) !important; }
          }

01
Fund a balance
Deposit dollars — the wallet every purchase settles from.
02
Buy the contract
Pick a model and a delivery month; buy at the live best ask. The price is pinned the moment you click.
03
Get your key
Generate an API key and connect your contract to it. From the month’s first day it’s live — use it like any other key.
04
Draw it down
Usage draws the block down at your pinned rate through the delivery month. Buy what you’ll use — unused Tokens expire when the window closes.

Enter the market
Already in the market? Sign in

### AI is a commodity. This is its index.

### Our vision: solve AI economy.

### Team

Ilia Bolgov
CO-FOUNDER
MSc in Mathematics and Finance at Imperial College. Previously Product Owner Intern in Wealth & Trading at Revolut.
LINKEDIN →
Roman Yanushevskyi
CO-FOUNDER
CS + Math degree at the National University of Singapore. Previously Quantitative Research Intern at Citadel Securities (×2) and AI Engineer at Lovable. IOI gold medalist.
LINKEDIN →

#### AI is a commodity. Touchmark is its market.

touchmark
·
© 2026 Touchmark Technologies

---
## Images

![Ilia Bolgov, Co-Founder](images/01_ilia.jpg)
![Roman Yanushevskyi, Co-Founder](images/02_roman.jpg)

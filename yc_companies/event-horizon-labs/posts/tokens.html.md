# How many agents should you run? — Event Horizon Labs

**URL:** https://www.ehl.markets/posts/tokens.html

---

### How many agents should you run?

Running a fleet of agents spends two currencies at once: wall-clock time and tokens. More agents in parallel finish sooner but burn more tokens; fewer agents are cheaper but slower. Where you should sit on that trade depends on the price you put on latency versus compute — and, more than anything, on the shape of the problem. Two toy models bracket the cases we care about: blind search, and a climb up a foggy mountain. They give opposite answers, and the gap between them is the whole design question.

TWO CURRENCIES, ONE BUDGET

Fix a task and let 
𝑁
 the agents loose. Two numbers summarize a run: the expected time to finish, 
⟨
𝑇
⟩
, and the expected token spend, 
⟨
𝐶
⟩
. Because every agent that is alive in a round consumes tokens that round, token cost is just agent-count times time, 
⟨
𝐶
⟩
=
𝑁
⟨
𝑇
⟩
. Choosing 
𝑁
 is choosing a point on a time–token frontier. To pick one point we need a price. Write the total cost of a run as a weighted blend

Cost
=
𝑎
⟨
𝑇
⟩
+
𝑏
⟨
𝐶
⟩
,

where 
𝑎
 is what you pay for latency (the value of finishing one unit of time sooner) and 
𝑏
 is the price of a token. The ratio 
𝑎
/
𝑏
 is the only thing that matters: it says how many tokens you would happily spend to save one unit of time. A line of constant Cost in the time–token plane is an iso-cost line, and the best 
𝑁
 is where that line is tangent to the frontier.

A SEARCH PROBLEM — BREADTH

---
## Images

![Frontier with an iso-cost line 10 Time plus Tokens equals 151 tangent to the curve at the cost-minimizing point Time 2.9, Tokens 122.](images/08_figure-07.png)

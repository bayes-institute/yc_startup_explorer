# When agents design execution algorithms, what actually matters? — Event Horizon Labs

**URL:** https://www.ehl.markets/posts/execution.html

---

### When agents design execution algorithms, what actually matters?

We already know an LLM-driven agentic loop can discover better trading strategies on its own — our earlier work with UW–Madison established that it does real research rather than just p-hacking. So feasibility is settled; the open question is the design one. Given that it works, how should you organize the agents — which choices actually move the results, which don't, and by how much? Working with the University of Chicago Project Lab, we ran five different research paradigms against the same backtester and the same three strategy templates and compared them head to head. The pattern that emerged was not the one we'd have guessed: across the dimensions we varied, more was usually worse. More rounds of debate, more context fed back into the loop, more forced agreement between agents — each one eroded the strategies. The setups that won did less: a single round of proposal rather than three, a short curated summary rather than the full transcript, and light, scheduled sharing rather than constant coordination. Sometimes less is more — the island model that finished first on out-of-sample PnL and Sharpe across all three templates won precisely by sharing sparingly and letting its searches run independent the rest of the time.

Every experiment shares one loop. A researcher agent reads context from a working directory, proposes and codes a change to an execution strategy, and hands it to a backtest engine; a local evaluator scores the result, the agent decides whether it is finished or should iterate, and finished runs are committed to GitHub and archived to S3, with heavier backtests farmed out to a self-hosted runner. What changes between experiments is only the research policy wrapped around that loop — how much the agent remembers, whether it argues with itself, whether it edits its own instructions, and whether many copies run in parallel and share what they find.

The shared agentic research loop. The researcher iterates against a backtester until it judges a strategy finished; results are versioned and archived. Only the policy wrapped around this loop differs across the five experiments.

All five paradigms were tested against the same three execution-strategy templates, each a tunable rule for how to work an order into the market: AFG (aggressor-flow-gate, trade with order-flow pressure), PTG (position-tier-gate, scale participation by inventory), and VRS (vol-regime-sizer, size by the volatility regime). Every result is quoted against the un-evolved base template, and the numbers that decide the contest are out-of-sample: a held-out window the agent never saw while searching.

FIVE WAYS TO ORGANIZE THE SEARCH

---
## Images

![Pipeline: Researcher to AI agent (reads a .claude directory) to backtest-engine to local evaluator, looping on 'finished testing?', then GitHub, an EC2 self-hosted runner, and an S3 bucket.](images/03_figure-01.png)
![Two regression plots: debate rounds versus PnL and Sharpe improvement over base, both with downward slopes; round one averages far above zero, rounds two and three below.](images/04_figure-02.png)
![Three islands each run Loop 1 then Loop 2, feeding into a migration step that seeds the next generation.](images/05_figure-03.png)
![Three PnL-versus-base trajectories over eight loops for the aggressor-flow, position-tier, and vol-regime islands; each steps up after migration, peaking at +233%, +31%, and +526%.](images/06_figure-04.png)
![A MAP-Elites heatmap of best PnL per behavior cell beside a scatter of PnL versus selectivity colored by timing concentration; the best cell is marked at +214% over base.](images/07_figure-05.png)

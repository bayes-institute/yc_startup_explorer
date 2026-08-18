# Evaluating AI Agents on Investment Banking Tasks - Playgent Blog

**URL:** https://www.useplaygent.com/blog/investment-banking
**Description:** How we built a benchmark for real investment banking work.

---

## Evaluating AI Agents on Investment Banking Tasks

FEB 22, 2026
•
9 MIN READ
•
Aniruddh Sriram
Neer Jain

### Introduction

AI agents are becoming scarily good at using tools. Claude Cowork and OpenClaw are great examples of this - our Clawdbot works alongside us practically as a virtual employee, helping us manage contributors, push code changes, and automate key internal processes. We believe this step-change in ability is driven by a few key trends:

New paradigms for managing hundreds of tools. How should an agent interact with the world? We think MCP has several drawbacks (bloating context, brittle schemas) and new paradigms have emerged. In our environment, we load tools on-demand and let agents interact with a filesystem directly.

LLMs are better at managing long context. It’s more than bigger context windows. Real banking tasks require synthesizing information across long PDFs and messy financials. Agents are better at staying coherent across long horizons without losing track of goals and constraints.

File outputs > chat responses. In the real world, your output isn’t a paragraph. It’s a spreadsheet, a slide deck, a PDF memo, or a code repo. If we only evaluate agents on text responses, we’re testing the wrong thing.

#### Why investment banking?

We set out to build an environment around these trends: dynamic tool use, long-context reasoning, and file-based outputs. Investment bankers:

Work within a VDR (virtual data room)
Synthesize information across long, messy financial documents
Produce structured file deliverables (models, decks, CIMs)

There’s evidence to back this too. Investment banking is becoming a proving ground for AI. McKinsey estimates generative AI could improve productivity in corporate and investment banking by 30–90%, while Deloitte projects 27–35% front-office productivity gains by 2026. Industry research suggests AI could shift bankers’ time from manual execution to higher-value judgment, strategy, and deal structuring. Yet most banks lack rigorous evaluation frameworks that reflect real-world complexity, creating a gap between AI promise and trustworthy performance. Playgent closes that gap with realistic environments and robust benchmarking tailored to investment banking workflows.

### Playgent-IB-Bench

Model Performance on PlaygentIB

Average Score
Pass @ 1

NOTES

We report the average normalized score, computed as agent_reward/total_rubric_reward per task, averaged across tasks. A score of 1.0 indicates perfect performance on all evaluated tasks.

Even the best model scores only 0.36 on average, well below human expert level. These are genuinely hard tasks that require multi-step planning, domain knowledge, and precise file outputs.

Open-weight models score near zero, highlighting the current frontier gap on complex, multi-tool finance workflows.

.benchmark-layout {
    display: flex;
    gap: 48px;
    align-items: flex-start;
    margin: 32px 0;
  }

  .benchmark-chart-col {
    flex: 2;
    min-width: 0;
    padding: 8px 0 0;
  }

  .benchmark-text-col {
    flex: 1;
    padding-top: 56px;
  }

  .benchmark-insight-label {
    font-size: 11px;
    font-weight: 700;
    font-family: 'Space Grotesk', monospace;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--accent);
    margin: 0 0 16px !important;
  }

  .benchmark-insight {
    font-size: 13px;
    line-height: 1.7;
    color: var(--muted);
    margin: 0 0 16px !important;
  }

  .benchmark-chart-title {
    font-size: 15px;
    font-weight: 700;
    font-family: 'Space Grotesk', monospace;
    color: var(--fg);
    text-align: center;
    margin: 0 0 16px !important;
  }

  .chart-toggle {
    display: flex;
    justify-content: center;
    gap: 4px;
    margin-bottom: 28px;
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 999px;
    padding: 4px;
    width: fit-content;
    margin-left: auto;
    margin-right: auto;
  }

  .toggle-btn {
    padding: 8px 20px;
    border: none;
    border-radius: 999px;
    font-size: 13px;
    font-weight: 600;
    font-family: 'Space Grotesk', monospace;
    letter-spacing: 0.02em;
    cursor: pointer;
    transition: all 0.2s ease;
    background: transparent;
    color: var(--muted);
  }

  .toggle-btn.active {
    background: var(--accent);
    color: var(--btn-primary-text);
  }

  .toggle-btn:not(.active):hover {
    color: var(--fg);
  }

  @media (max-width: 768px) {
    .benchmark-layout { flex-direction: column; gap: 24px; }
    .benchmark-text-col { padding-top: 0; }
  }

(function () {
    const s = getComputedStyle(document.documentElement);
    const accent  = s.getPropertyValue('--accent').trim();
    const muted   = s.getPropertyValue('--muted').trim();
    const fg      = s.getPropertyValue('--fg').trim();
    const border  = s.getPropertyValue('--border').trim();
    const card    = s.getPropertyValue('--card').trim();

    Chart.defaults.font.family = "'Space Grotesk', monospace";
    Chart.defaults.font.size   = 13;
    Chart.defaults.color       = muted;

    const data = {
      avg:  [0.3611, 0.3165, 0.3390, 0.1730, 0.3145],
      pass: [0.0769, 0.0513, 0.0769, 0, 0.0513]
    };

    const labels = ['Claude Opus 4.5', 'Gemini 3 Pro', 'GPT 5.2', 'GPT OSS 120B', 'GLM-5'];

    const chart = new Chart(document.getElementById('benchmarkChart'), {
      type: 'bar',
      data: {
        labels,
        datasets: [{
          data: data.avg,
          backgroundColor: accent,
          borderColor: accent,
          borderWidth: 2,
          borderRadius: 4,
          borderSkipped: false,
        }]
      },
      options: {
        indexAxis: 'y',
        responsive: true,
        maintainAspectRatio: true,
        aspectRatio: 1.8,
        animation: { duration: 400, easing: 'easeInOutQuart' },
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: card,
            titleColor: fg,
            bodyColor: muted,
            borderColor: accent,
            borderWidth: 1,
            padding: 12,
            callbacks: {
              label: ctx => ' ' + ctx.parsed.x.toFixed(2)
            }
          }
        },
        scales: {
          x: {
            min: 0,
            max: 1,
            ticks: {
              stepSize: 0.2,
              color: muted,
            },
            grid: { color: border },
            border: { display: false },
            title: {
              display: true,
              text: 'Average Score',
              color: fg,
              font: { size: 12, weight: '600' },
              padding: { top: 8 }
            }
          },
          y: {
            ticks: { color: muted },
            grid: { display: false },
            border: { color: border }
          }
        }
      }
    });

    window.switchMetric = function (metric) {
      document.querySelectorAll('.toggle-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.metric === metric);
      });
      chart.data.datasets[0].data = data[metric];
      chart.options.scales.x.title.text = metric === 'avg' ? 'Average Score' : 'Pass @ 1';
      chart.update('active');
    };
  })();

DATASET
playgent-hf/investment-banking
RL ENVIRONMENT
playgent/playgent-investment-banking

.bench-badges {
    display: flex;
    gap: 14px;
    margin: 12px 0 32px;
    flex-wrap: wrap;
  }
  .bench-badge {
    display: inline-flex;
    align-items: center;
    gap: 12px;
    padding: 14px 20px;
    border-radius: 0;
    font-size: 14px;
    font-weight: 600;
    font-family: 'Space Grotesk', monospace;
    text-decoration: none !important;
    background: var(--bg);
    color: var(--fg);
    border: 1px solid var(--border);
    transition: border-color 0.15s, color 0.15s;
    line-height: 1.2;
  }
  .bench-badge:hover {
    border-color: var(--accent);
    color: var(--accent) !important;
  }
  .bench-badge-icon {
    flex-shrink: 0;
    border-radius: 4px;
  }
  .bench-badge-content {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    gap: 2px;
  }
  .bench-badge-label {
    font-size: 11px;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    opacity: 0.7;
  }
  .bench-badge:hover .bench-badge-label {
    opacity: 0.9;
  }
  .bench-badge-name {
    font-size: 13px;
    font-weight: 600;
  }

### Our end-to-end process

We built this environment using our network of expert contributors. We interviewed experts through 4 different agencies and only accepted 14% of applications. We also built Playgent Expert Interface, our platform for expert contributors where we coordinated all task completion (tracked via Google Drive API) and quality assurance loops.

#### Scenario Generation

Each expert was tasked with coming up with a scenario modeling a deal they have worked on in the past. A scenario is defined as a client+project for an investment bank. For example, “sell-side M&A of Juniper Networks.” Experts were encouraged to choose scenarios where all data can actually be procured. Our contributors cover a wide range of experience, from private company mergers with messy data to multi-billion dollar deals.

#### Designing Tasks

The expert who created each scenario was also asked to define multiple complex tasks per scenario. Since scenarios were created based on the expert’s real experience, we asked them to define tasks that were actually done when they were on the project. We guided task creation with a few key guidelines:

Every task must clearly define ONE output deliverable
Every task must reference the specific company in the scenario
Every output deliverable must correspond to real deliverables used in investment banking
Any assumptions that are NOT discoverable from data must be provided in the task prompt

Task 1
Task 2
Task 3

Build a full 5-year LBO model (base case) for Juniper Networks using the attached CIM, assuming a 6.5× entry EBITDA multiple, 65% debt financing at L+450 with a 7-year term loan, and 2% annual revenue growth. Output a summary returns table showing IRR and MOIC at exit multiples of 5.5×, 6.0×, and 6.5× EBITDA, along with a debt paydown schedule.

function showTask(idx, btn) {
  [0,1,2].forEach(function(i) {
    var panel = document.getElementById('task-panel-' + i);
    if (panel) panel.style.display = i === idx ? '' : 'none';
  });
  document.querySelectorAll('.task-badge').forEach(function(b) {
    b.classList.remove('task-badge--active');
  });
  if (btn) btn.classList.add('task-badge--active');
}

.task-showcase {
  margin: 24px 0 0;
}
.task-badge-row {
  display: flex;
  gap: 8px;
  margin-bottom: 0;
}
.task-badge {
  padding: 5px 14px;
  font-size: 13px;
  font-family: 'Space Grotesk', monospace;
  font-weight: 600;
  border: 1px solid var(--border);
  background: var(--bg);
  color: var(--muted);
  cursor: pointer;
  border-radius: 0;
  border-bottom: none;
  transition: background 0.15s, color 0.15s;
}
.task-badge--active {
  background: var(--bg);
  color: var(--fg);
  border-color: var(--border);
}
.task-card {
  border: 1px solid var(--accent);
  background: var(--bg);
  padding: 24px 28px;
  border-radius: 0;
}
.task-prompt {
  font-size: 15px;
  line-height: 1.75;
  color: var(--fg);
  margin: 0 !important;
}

#### Quality Assurance

We randomly sampled pairs of tasks such that each task was pitted against 10 other ones, and presented them to our experts. Each expert chose between Task A, Task B, and Tie across these dimensions:

Realism: Which task is more realistic based on your professional investment banking experience?
Clarity: Which task is more prone to misinterpretation?
Complexity: Which task requires more steps to complete?
Economic Value: Which task output is more valuable if an AI could reliably perform it?
Solution Consistency: Which task has a more consistent solution (one correct answer)?

Also, for every dimension, experts were given a free text-input to say what (if changed) in the losing task would make it a tie/win.

We aggregated these pairwise preferences into a global ranking of tasks through Playgent Task Arena. We fit a Bradley-Terry model via maximum likelihood estimation (MLE), where the winning task in each comparison was determined by its total points across the 5 dimensions (+1 for a win, 0.5 for a tie). After each round, we sent all tasks which had feedback back to the original task author for changes. It was up to the original expert’s discretion to implement the changes or not, but we mentioned losing tasks would not be included in the final dataset.

We performed 3 rounds, and then filtered out the bottom 62% of tasks based on their Elo rating. Here is a breakdown of our QA filtering process:

METRIC	VALUE
Initial tasks submitted	106
Pairwise comparisons per task	10
Total evaluation rounds	3
Tasks receiving structured feedback	35
Final retained tasks (Top 38%)	40
Final removed tasks (Bottom 62%)	66

#### Seeding Environments

We sent the winning tasks back to the original authors to seed an environment. Task authors used realistic materials: financial model templates, documents that mirrored what they had seen on similar deals, and relevant articles from the Internet downloaded as PDFs. Experts were required to include all information to do the task as part of the environment, which we exposed as a Google Drive folder through our platform.

#### Performing Tasks

Once experts seeded environments, experts completed each task and produced golden deliverables. Experts worked inside a Google Drive folder where all their actions were tracked through the Playgent Expert Interface. Furthermore, experts were asked to break their work down into timestamped checkpoints where they explained their reasoning, key nuances, and how they updated the deliverable file.

#### Verifiers and Rubrics

DIMENSION	EXAMPLE	REWARD
Value	Cell C9 (takeover_price) = 45	+1/1
Value	Cell C10 (debt_financing) = 0.5	0/1
Formula	C18 uses =C14*12, not hardcoded exit price	+2/2
Formula	C13 uses =C9*(1-C10) for equity_investment	0/2
Format	C9 has input_blue	0/1
Format	C13 has formula_black	+1/1

After each task was completed, we reviewed the expert’s checkpoints and created a rubric that defines what correct work looks like. Drawing inspiration from the Rubrics as Rewards (RaR) framework, we designed rubrics across three dimensions:

Value correctness — Verifiers check for specific value matches in key cells, as verified by at least two experts. These are simple checks that determine whether the model got the right value in the right place.

Formula correctness — Verifiers check whether the agent used formulas to compute values in key cells, rather than pasting raw values that produce a static, unusable model. We evaluate the agent-written formula on the gold spreadsheet and verify it yields the correct value. This rewards models that write correct formulas even when an upstream error causes value verifiers to fail.

Formatting — Verifiers check that key output cells follow widely-accepted investment banking conventions: raw inputs in blue, formulas in black, negative numbers in parentheses, etc. The template provides formatting hints, but these verifiers ensure the model actually applies them consistently.

.rubric-section {
  margin: 24px 0 32px;
}
.rubric-section .rubric-table {
  margin-bottom: 24px !important;
}
.rubric-text p {
  line-height: 1.8;
  color: var(--muted);
  margin: 0 0 16px !important;
}
.rubric-value td:first-child { background: rgba(59, 130, 246, 0.15); color: #2563eb; font-weight: 600; }
.rubric-formula td:first-child { background: rgba(147, 51, 234, 0.15); color: #7c3aed; font-weight: 600; }
.rubric-format td:first-child { background: rgba(234, 179, 8, 0.2); color: #a16207; font-weight: 600; }
.rubric-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
  margin: 0 !important;
}
.rubric-table thead {
  border-bottom: 2px solid var(--accent);
}
.rubric-table th {
  text-align: left;
  padding: 8px 12px;
  font-weight: 700;
  font-family: 'Space Grotesk', monospace;
  font-size: 11px;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--fg);
  background: var(--card);
}
.rubric-table td {
  padding: 9px 12px;
  color: var(--muted);
  border-bottom: 1px solid var(--border);
  vertical-align: top;
  line-height: 1.5;
}
.rubric-table td:last-child {
  white-space: nowrap;
  color: var(--fg);
  font-weight: 600;
  font-family: 'Space Grotesk', monospace;
}
.rubric-table tr:hover td {
  background: var(--accent-bg);
}
.rubric-table .rubric-pass {
  background: #dcfce7 !important;
  color: #166534 !important;
}
.rubric-table .rubric-fail {
  background: #fee2e2 !important;
  color: #991b1b !important;
}
.rubric-table .rubric-pitfall td:first-child {
  font-style: italic;
  color: var(--muted);
}

### Limitations

More complex tasks exist. The benchmark covers a range of M&A and modeling workflows, but real banking involves even more multi-step, cross-document tasks that we have not yet captured.

Verifiability vs. judgment. This environment prioritizes tasks with clear, verifiable outputs. Investment banking is as much an art as it is a science. Nuance, client judgment, and strategic framing matter. Preference data from expert comparisons could be highly valuable for evaluating these softer dimensions.

Tool coverage. We can expand MCP integrations with key banking software such as FactSet and AlphaSense to better reflect how analysts work in practice.

### Conclusion

The results are clear: even top frontier models struggle on these tasks. There is still a large gap between “knowing finance” and “working in finance.” That gap represents both a challenge and an opportunity. We believe reinforcement learning in structured, domain-specific environments is the path to closing it.

If you’re in finance and want RL environments, email us at founders@useplaygent.com.

BIBTEX
Copy
@misc{playgent2026ib,
  title        = {Evaluating AI Agents on Investment Banking Tasks},
  author       = {Playgent Team},
  year         = {2026},
  month        = {feb},
  howpublished = {\url{https://playgent.com/blog/investment-banking}},
}

.bibtex-block {
  background: #fff;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  overflow: hidden;
  margin: 0;
}
.bibtex-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 16px;
  background: #f8fafc;
  border-bottom: 1px solid #e2e8f0;
}
.bibtex-label {
  font-size: 11px;
  font-weight: 700;
  font-family: 'Space Grotesk', monospace;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #64748b;
}
.bibtex-copy {
  font-size: 12px;
  font-weight: 600;
  font-family: 'Space Grotesk', monospace;
  padding: 4px 12px;
  border: 1px solid #e2e8f0;
  border-radius: 4px;
  background: #fff;
  color: #475569;
  cursor: pointer;
  transition: border-color 0.15s, color 0.15s;
}
.bibtex-copy:hover {
  border-color: #94a3b8;
  color: #1e293b;
}
.bibtex-pre {
  margin: 0 !important;
  padding: 16px !important;
  background: #fff !important;
  color: #1e293b !important;
  font-size: 13px !important;
  line-height: 1.7 !important;
  font-family: 'Space Grotesk', monospace !important;
  overflow-x: auto;
  border: none !important;
  border-radius: 0 !important;
}

function copyBibtex(btn) {
  const text = btn.closest('.bibtex-block').querySelector('.bibtex-pre').textContent;
  navigator.clipboard.writeText(text).then(function() {
    btn.textContent = 'Copied!';
    setTimeout(function() { btn.textContent = 'Copy'; }, 2000);
  });
}

---
## Images

![QA process overview](images/03_invbanking_qa.png)
![Scenario generation overview](images/04_invbanking_scenario.png)

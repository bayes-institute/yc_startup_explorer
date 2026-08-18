# Models & Fine-Tuning — Maitai

**URL:** https://trymaitai.com/product/models
**Description:** Distill smaller, faster models from your production traffic. Promote on proof — every Maitai model is benchmarked against the model it replaces.

---

## Custom models.
Sharper. Faster.

### Production traffic in.
Better models out.

Four stages, one continuous pipeline. Real production traces become a fine-tune that's measurably sharper, deployed to dedicated GPUs.

#### Build a dataset

Index every successful and failed trace from live traffic into a reviewable dataset.

req_a3f9b8c · 87% conf
req_b71c2e0 · 42% conf
!
req_c4ed51a · 91% conf
req_d9f2a14 · 38% conf
!
+ 4,816 more
dataset:support_v3

#### Prepare & clean the data

Pick AI review, human review, or both. AI does the first pass and routes low-confidence items to humans for correction.

ai · review (4,820)
ai · auto-correct (4,406)
ai · flag low-conf (414)
!
human · 412 corrected
human · 2 dropped
composition:v3_clean · 4,818

#### Fine-tune

Train a small, task-specific model on the cleaned dataset against any open-weight base.

epoch 1/5 · loss 0.412
epoch 2/5 · loss 0.287
epoch 3/5 · loss 0.198
epoch 4/5 · loss 0.124
epoch 5/5 · loss 0.087
finetune_run:r_47 ✓

#### Bench & deploy

Regression-test against your test set, then promote to a versioned endpoint on dedicated GPUs.

accuracy: +6.2% vs v8
p95 latency: 118ms (24x)
regression: passed
canary: 10% → 100%
qwen3.5-27b-ft:v9 → prod

### Better answers. 24× faster.

Capture the reasoning of your best frontier model in a fast, self-hosted student. Get teacher-level accuracy and behavior at a fraction of the latency and cost.

### Run them like you own them.

Predictable infrastructure underneath, and a system that watches production and proposes the next version when quality drifts.

#### Dedicated GPUs.
No per-token bill.

Maitai hosts every fine-tune on dedicated infrastructure with autoscaling and regional failover. Predictable cost. Sub-second tail latency.

#### Catch the drift.

Continuous Learning watches production for drift and quality regressions. When signal drops, Maitai auto-curates a new composition and trains a candidate.

### One string. Production-ready.

The same SDK shape as OpenAI. Swap the model string and you're calling your fine-tune.

### Train a model on your data.

Sharper accuracy on your workloads, sub-second latency, and dedicated GPUs you actually own. Fine-tune on production traffic in a few clicks—or talk to engineering about a custom rollout.

Start fine-tuning
Talk to engineering

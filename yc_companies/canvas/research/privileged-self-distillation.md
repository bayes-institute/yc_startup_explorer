# Privileged Self-Distillation — Canvas

**URL:** https://www.canvas.inc/research/privileged-self-distillation
**Description:** Repair failed agent rollouts, verify the repair by rerunning them, and distill the result back into the policy.

---

## Privileged Self-Distillation

Essam Sleiman
July 2026

### Introduction

Large language models are increasingly used for agentic tasks such as coding, research, and knowledge work, where success depends on carrying out a sequence of decisions over time. Post-training has driven much of this shift by teaching models to follow instructions, solve multi-step problems, and use tools effectively.

Post-training methods can be categorized across two axes:

Where do the training states come from? on-policy vs off-policy
How is that feedback used as supervision? outcome signal vs constructed signal

Off-policy methods train on data generated outside the student policy. A common example is supervised fine-tuning (SFT) on teacher trajectories or fixed datasets. These sources provide clean token-level targets, but they have a coverage limitation: states selected by the external source may not include the mistakes the student encounters in its own rollouts.

On-policy methods address this coverage gap by drawing training states from the student's own rollouts. In RLVR, a verifier scores each attempt. One common algorithm is group relative policy optimization (GRPO), which compares rewards within each sampled group.

Consider a simple scheduling task with two sampled rollouts.

### Privileged Self-Distillation

Privileged Self-Distillation is a post-training method that uses evidence from a failed rollout to construct a verified local training target, then distills that target into the unhinted policy. It proceeds in two stages: verified hint construction and local self-distillation.

Verified hint construction. Given a failed rollout, a hint constructor reads the completed trace, selects a student-reached prefix, and proposes a short hint. PSD reruns the policy from that prefix with the hint and retains the intervention only if the continuation passes the verifier.

Each accepted intervention produces a distillation target with three properties:

Local, because it is anchored to a prefix the student reached and the repair loss is applied only at the selected decision.
Verified, because the hinted continuation passes the verifier.
Teachable, because the hint is short, procedural, and screened for answer leakage.

Local self-distillation. Each accepted hint creates two views of the same student-reached state. The teacher, a frozen snapshot of the round-start policy, sees the original prefix plus the hint. The student sees the original prefix alone and is trained toward the teacher's hinted next-message distribution only at the selected decision.

### Training

Before distillation, PSD must determine which proposed repairs are reliable enough to learn from.

A PSD round has four steps:

Sample on-policy rollouts. Collect fresh trajectories from the current policy.
Construct and verify local repairs. For each failed rollout, propose hints at candidate decision points, rerun the policy from each selected prefix, and retain repairs that pass the verifier.
Compute local distillation targets. Query the frozen policy with each verified hint and construct unhinted preservation targets from passing turns.
Optimize the policy. Train with equally weighted repair and preservation losses.

pseudocode
policy = initial_checkpoint
 
for round in rounds:
    # 1. Sample on-policy rollouts
    frozen = freeze(policy)
    rollouts = sample_rollouts(frozen)
 
    # 2. Construct and verify local repairs
    verified_repairs = []
    for rollout in failures(rollouts):
        for step, hint in hint_constructor(rollout):
            prefix = rollout.prefix_before(step)
            continuation = continue_from(frozen, prefix, hint)
 
            if verifier(continuation).passes:
                verified_repairs.append((prefix, hint))
 
    # 3. Compute local distillation targets
    repair_targets = local_hinted_targets(
        verified_repairs, teacher=frozen
    )
    preservation_targets = unhinted_targets(
        collect_passing_turns(frozen), teacher=frozen
    )
 
    # 4. Optimize the policy
    policy = optimize(
        initial_policy=frozen,
        repair_targets=repair_targets,
        preservation_targets=preservation_targets,
        loss_weights=(1.0, 1.0),
    )

Local hinted distillation

### Results

Constructing supervision from failure

We compare several post-training methods for Qwen3.5-9B, using 360 BFCL tasks for training at comparable budgets and a separate 240-task held-out suite for evaluation.

Held-out performance by post-training method
Held-out BFCL multi-turn · 240 tasks · pass@1 · one training round from base
0
40
80
120
/240
base
59
Base
no training
77.2
Verified SFT
successful retries
80
OPD
path grading
86.3
PSD Self
self-generated hints
88.0
PSD Frontier
single-pass hints
105.7
PSD Agentic
frontier agent
Held-out BFCL multi-turn (240 tasks), one training round from base.

On our held-out BFCL split, the Qwen3.5-9B baseline passes 59 of 240 tasks. Verified-retry SFT reaches 77.2, while OPD reaches 80. Self-generated hints, written from the 9B policy's own failed traces without an answer key or external model, reach 86.3, above OPD at this budget. Single-pass hints from the stronger Opus 4.8 model reach slightly higher, at 88.0. Our agentic PSD setup runs Opus 4.8 in a Claude Code harness and reaches 105.7.

Learning from all-fail tasks

Tasks become invisible to group-relative RL when every sampled rollout fails. In the first collection, 183 of 360 tasks had this pattern, so they provided GRPO no group-relative signal.

### Relation to recent work

Recent work supplies pieces of this picture. HINT-SD targets failure-relevant spans rather than distilling everywhere. OPSD and π-Distill condition a self-teacher on privileged solutions or frontier traces. Pedagogical RL trains a privileged self-teacher to generate complete trajectories that are both successful and learnable. PSD uses a different unit of supervision: a local repair constructed from the student's failed trace and accepted only after it recovers the task on rerun.

### What remains

Self-diagnosis as a capability

Writing a minimal, teachable hint from a failed trace is something the student model can already partly do: its own single-pass hints reach 86.3 against 88.0 for a frontier writer. The agentic tier is where the gap remains: our frontier agent uses Opus 4.8. If agentic self-diagnosis became a native capability, PSD would need no external model at all: a policy could improve from its own mistakes with only a verifier.

BFCL is unusually friendly to repair: states can be replayed from a local prefix and success checked automatically. Long-horizon environments where state cannot be restored cheaply would require checkpointing or another way to verify counterfactual repairs.

### What this suggests

PSD rests on a simple idea: failed rollouts can become supervision if we find and verify the intervention that would have made them recover. In our experiments, PSD with self-generated hints scored higher than path distillation at a comparable budget, while Agentic PSD constructed verified supervision for 141 of GRPO's 183 first-round all-fail groups. Across three rounds, standalone PSD scored higher than GRPO, and one PSD warm-start round followed by two GRPO rounds produced our strongest result.

The broader lesson is that post-training depends not only on how behavior is scored, but on how the context that makes behavior teachable is constructed. PSD treats that context as something a hint constructor can search for, the environment can verify, and the policy can learn to act without.

### Citation

Please cite this work as:

Essam Sleiman, "Privileged Self-Distillation", July 2026. https://canvas.inc/research/privileged-self-distillation

Or use the BibTeX citation:

@misc{sleiman2026psd,
  author = {Essam Sleiman},
  title = {Privileged Self-Distillation},
  year = {2026},
  note = {https://canvas.inc/research/privileged-self-distillation},
}

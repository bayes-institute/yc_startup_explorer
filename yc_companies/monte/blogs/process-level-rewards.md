# Improving Long-Horizon RL with Process-Level Rewards — Monte

**URL:** https://trymonte.ai/blogs/process-level-rewards
**Description:** As agentic task horizons grow longer, constructing process-level reward signals becomes a necessity for effective RL training.

---

## Improving Long-Horizon RL with Process-Level Rewards

As agentic task horizons grow longer, constructing process-level reward signals becomes a necessity for effective RL training.

### Outcome-level rewards make credit assignment difficult

Reinforcement learning setups commonly use a binary reward: the model completes an entire rollout and receives a single pass/fail score at the end. This reward is considered outcome-level, because it only evaluates the final result rather than the individual steps that produced it.

Outcome-level rewards introduce the issue of credit assignment. When a trajectory passes or fails, the model receives feedback on whether the rollout succeeded, but not which steps were responsible. A successful trajectory may contain unnecessary or incorrect reasoning, while a failed trajectory may be almost entirely correct except for one late mistake. In either case, the same outcome-level binary reward is applied to every action in the trajectory.

In GRPO, weak credit assignment from terminal binary rewards creates two particularly clear problems:

Sample inefficiency: Binary rewards do not capture partial progress. GRPO calculates advantage from reward differences within a group of sampled rollouts. If every rollout in a group passes or every rollout fails, their normalized advantages are zero, and the group contributes no policy-gradient update. The rollouts may still differ in meaningful ways, but the reward does not expose those differences, so potentially useful training data is wasted.

Fig. 1 — An all-fail group: partial credit differs, the binary reward doesn't

Noisy and conflicting updates: A mostly correct rollout with one late error receives the same failing reward as a rollout that was wrong from the start. Near-identical trajectories can also receive opposite advantages because one succeeds at the final step and the other fails. The gradient may therefore reinforce and penalize many of the same actions even when the meaningful difference between the trajectories occurs much later.

### Increasing reward granularity with process-level rewards

One way to improve credit assignment is to use a process-level reward that evaluates the intermediate steps of a trajectory, rather than only whether the final task was completed. A simple version might reward the fraction of steps completed correctly:

Rprocess
=
# of correct steps
# of total steps

This rewards partially correct trajectories with partial credit, giving the model a more accurate signal on its performance as compared to a pass/fail. The reward must still be designed so that maximizing it remains aligned with completing the overall task. Depending on the task, this may require accounting for the order of steps, dependencies between them, or their relative importance.

For short or simple tasks, a terminal binary reward may already provide enough signal for effective training. As the task horizon grows, however, process-level feedback becomes more valuable because it provides a clearer signal about the quality of the intermediate actions that led to the final outcome. Although process-level rewards can be difficult or time-consuming to construct at the scale required for training, they offer a direct way to mitigate the credit-assignment problem in long-horizon RL.

### Example: Increasing reward granularity in τ²-bench retail

To demonstrate the effect of reward granularity, we perform RL training on the retail domain of τ²-bench, a benchmark of multi-turn customer service tasks. The domain consists of longer-horizon tasks where an agent converses with an LLM-simulated user, invokes tools against a product and order database, and works to resolve the customer’s issue.

We train Qwen3-4B with GRPO on 74 tasks from the retail domain and evaluate on a held-out set of 40 tasks across 16 trials. We train with two different reward functions:

Outcome-level reward: The native reward given by the environment. At the end of each trajectory, a deterministic evaluator compares the final database state with the expected state, rewarding binary pass/fail.

Hybrid reward: Weighted sum of binary pass/fail and process-level partial-credit signals evaluated directly from the domain environment. The partial credit consists of:

Golden actions — whether the agent made each of the exact tool calls a correct solution must contain.
Communicated information coverage — whether the agent communicated a required policy to the user, judged deterministically.

The addition of these rewards increases the reward granularity, making a complete failure distinguishable from a strong attempt that breaks down at later steps.

We compare evaluation performance between an untrained baseline and two models trained on each reward (holding all other hyperparameters constant).

### Conclusion

Credit assignment remains a central challenge in long-horizon RL. As trajectories grow longer, a single outcome-level reward provides less information about how well the intermediate steps were completed, making it harder to identify the behavior responsible for success or failure.

Beyond process-level rewards, process-level supervision offers a promising direction. Rather than assigning a single score to the trajectory as a whole, it applies distinct learning signals to different parts of the trajectory, directly upweighting actions that contribute to successful outcomes and downweighting those that lead the model astray.

Nonetheless, process-level rewards move toward the broader goal of constructing a more informative learning signal. By capturing partial progress and distinguishing between trajectories that receive the same final outcome, they provide a practical improvement in training signal over the terminal binary rewards common in RL today and a foundation for more precise credit assignment.

---
## Images

![Diagram of one GRPO group with three rollouts drawn as rows of step dots, teal for correct steps and red for incorrect. All three end in failure with different partial credit (4/6, 2/6, 1/6), yet every binary reward is zero — so there is no group-relative advantage.](images/01_concept-dead-zone.svg)
![Diagram of two rollouts drawn as rows of step dots with an identical five-step prefix highlighted. Rollout 1 succeeds at the final step and receives advantage +1; rollout 2 fails at the final step and receives −1 — opposite gradient push on the same prefix.](images/02_concept-cancellation.svg)
![Training curves over the first 20 steps showing EMA-smoothed task success rate for both rewards, with raw per-step rates faint in the background. Both trend upward; the hybrid run ends around 0.32, the outcome-level run around 0.30.](images/03_results-training.svg)

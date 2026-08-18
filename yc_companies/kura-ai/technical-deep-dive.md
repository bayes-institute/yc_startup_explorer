# Kura

**URL:** https://www.trykura.com/technical-deep-dive
**Description:** Kura AI, the AI agent for your browser

---

## Technical Deep Dive

We leverage a hierarchical agent architecture as our architecture of choice. We have five agents with distinct roles with three core agents progressing the task in an agent loop.

Agent Kura's Architecture

Initial Planner

The initial Planner is provided the task and is responsible for coming up with a high-level plan to seed the Agent Loop Planner. The Initial Planner leverages OpenAI's new o1 model to reason and come up with the best possible plan.

Agent Loop Planner

On each run of the Agent Loop, the Agent Loop Planner is responsible for:

Understanding if the task is complete or impossible
Coming up with the next instruction for the Executor
Revising the plan as necessary
Executor

The Executor is responsible for taking an instruction from the Agent Loop Planner and executing to the best of its ability until the instruction is complete or the Executor believes the instruction is impossible. The Executor has the following skills:

Navigate to a URL or Go Back
Read data from the current page
Take action on the screen (Click, Scroll, Type)
Agent Loop Critic

The critic is responsible for understanding if the Executor did what the Agent Loop Planner asked of the Executor and to report these findings back to the Agent Loop Planner. For complicated user interfaces such as Date Pickers, the Critic is crucial for grounding the Agent Loop Planner back into reality.

Final Critic

Once the Agent Loop Planner declares the task is complete, we have a Final Critic assess the full trajectory of the task and the final answer to understand if the task was properly completed. If not, the Final Critic will provide feedback to the Agent Loop Planner on why the task is not yet complete and kick off another loop.

Note on model usage

The current results were obtained using OpenAI's GPT-4o model for all agents besides the Initial Planner. Its worth noting that Claude's new release dramatically improves vision which may lead to an even greater performance for agent Kura.

### Initial Planner

The initial Planner is provided the task and is responsible for coming up with a high-level plan to seed the Agent Loop Planner. The Initial Planner leverages OpenAI's new o1 model to reason and come up with the best possible plan.

### Agent Loop Planner

On each run of the Agent Loop, the Agent Loop Planner is responsible for:

Understanding if the task is complete or impossible
Coming up with the next instruction for the Executor
Revising the plan as necessary

### Executor

The Executor is responsible for taking an instruction from the Agent Loop Planner and executing to the best of its ability until the instruction is complete or the Executor believes the instruction is impossible. The Executor has the following skills:

Navigate to a URL or Go Back
Read data from the current page
Take action on the screen (Click, Scroll, Type)

### Agent Loop Critic

The critic is responsible for understanding if the Executor did what the Agent Loop Planner asked of the Executor and to report these findings back to the Agent Loop Planner. For complicated user interfaces such as Date Pickers, the Critic is crucial for grounding the Agent Loop Planner back into reality.

### Final Critic

Once the Agent Loop Planner declares the task is complete, we have a Final Critic assess the full trajectory of the task and the final answer to understand if the task was properly completed. If not, the Final Critic will provide feedback to the Agent Loop Planner on why the task is not yet complete and kick off another loop.

#### Note on model usage

The current results were obtained using OpenAI's GPT-4o model for all agents besides the Initial Planner. Its worth noting that Claude's new release dramatically improves vision which may lead to an even greater performance for agent Kura.

---
## Images

![Agent Kura Architecture Diagram](images/02_Agent-Kura-Architecture.png)
![Kura Logo](images/03_logo_512.png)

# jcode - open-source AI coding agent for the terminal

**URL:** https://jcode.sh/
**Description:** jcode is an open-source AI coding agent for the terminal, written in Rust. Durable memory, background tasks, and agent swarms, installed with one command.

---

## jcode

An open source terminal coding agent, written in Rust.

curl -fsSL https://jcode.sh/install | bash
copy

All builds · Docs · Pricing · GitHub

### Mission

Jcode is built on three bets.

Parallelism is the biggest lever on coding productivity. You should never wait while coding. Every moment an agent is working is a moment you could be handing out the next task: spin up another session instead of watching this one finish, and your throughput becomes as many tasks as you can give out. Jcode makes it possible to run dozens of agents in parallel, and a dozen agents is a dozen times the output of one.
The harness matters as much as the model. The same model produces very different results depending on what surrounds it: the tools it can reach, the context it sees, the memory it keeps, and the feedback loops that catch its mistakes. Model progress arrives on its own schedule. Harness progress is ours to make, and it compounds with every model release.
Dev tools must be open source. A coding agent reads your code, edits your files, and runs commands on your machine. A tool with that much reach has to be inspectable, and it has to be modifiable: the best dev tools have always been the ones their users could open up and change, and your agent's source should be yours to customize. Jcode is MIT licensed, and everything we measure and learn is published.
read more

### Resource efficiency

The bottleneck to massive parallelism is resource efficiency. Spawn dozens of agents and RAM consumption balloons, unfeasible on most consumer machines: when each agent takes hundreds of megabytes, you run a handful and queue your work behind them. Jcode fixed that. We optimize to the bone so spawning another agent is a non-decision and running dozens of sessions is actually possible, with none of it traded for speed. Every number below is sampled from real launches of real agents on the same machine.

#### Memory per additional session

Extra proportional memory (PSS) each additional client adds once one is already running. Ten jcode sessions cost about 100 MB, less than half of one Claude Code.

TOOL	EXTRA PSS	GRAPH	COMPARISON
jcode	~10.4 MB	
	baseline
Claude Code	~212.7 MB	
	20.5× more RAM

Show the full comparison

jcode performance demonstration
20 agents in parallel

### Intelligence

---
## Images

![Jcode displaying a generated image inside the terminal interface](images/01_native-image-generation.webp)
![Jcode displaying live progress for a command running as a background task](images/02_background-task-progress.webp)
![Jcode displaying a structured edit block in a terminal session](images/03_edit-blocks.webp)
![A clean new Jcode terminal session ready for a prompt](images/04_empty-session.webp)
![Jcode rendering LaTeX mathematics inline in the terminal](images/05_latex-rendering.webp)
![Jcode showing a completed todo list with confidence scores in the terminal](images/06_completed-todos.webp)
![Jcode rendering LaTeX mathematics as an image in the terminal](images/07_latex-image-rendering.webp)
![Jcode terminal session showing its idle animation](images/08_idle-animation.webp)

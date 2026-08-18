# Evaluation Precedes Capabilities — Parametric

**URL:** https://www.parametric.company/blog/evaluation-precedes-capabilities
**Description:** Integral to robotics development will be the art of evaluation: measuring where we are today, where we want to go, and the gap between those.

---

## Evaluation Precedes Capabilities

Integral to robotics development will be the art of evaluation: measuring where we are today, where we want to go, and the gap between those.

Authors
Cody Swain, John Newsom
Published
July 2026
Time to Read
10 minutes

### So where are the robots?

In San Francisco it’s not difficult to find people that believe we’ll have ASI next year†. Yet not a single robot today can autonomously fold an entire basket of your laundry+.

It’s often echoed that a lack of data volume explains the gaps between our chatbots and robots. It’s true that we don’t have an internet-scale corpus of robot data, but this flattens the picture. More precisely, today’s frontier robotics labs are racing to scale the correct type of data. This is an open research question that spans a tight coupling between hardware, data, and modeling.

For example, a decision to use three-finger grippers constrains the data that’s collected off your hardware, which in turn constrains your model’s capabilities. Every lab is actively debating the trade-offs of decisions that cut across domains, like the following:

Should we be scaling video data, egocentric data, UMIs+, or teleoperation? In what mixture?
Should our robot have 2, 3, or 5 fingers? Can we collect UMI data for 5-fingered hands? Can we teleoperate them?
Do we need motor torque in the training recipe, or can we use motor positioning and translate position to torque mechanically (e.g. with Finrays+)?
…

Furthermore, robotics companies are racing each other in fierce competition. The speed at which a company answers these questions — and scales the correct types of data — determines its speed of growth and whether it lives or dies. Each question poses a bet on what to try next, and each bet must be validated against what the robot can do. We can think of this race for data as a search and evaluation problem.

### Accelerating Search

The Bitter Lesson succinctly describes progress in the field of artificial intelligence: bet against scalable learned algorithms and you’ll eventually lose. In robotics this lesson extends to search itself. We’re becoming increasingly better at employing scalable learned methods to explore research questions, steered by the outcomes we want.

This progression may be understood as a gradual shift of complex technical work from humans to machines. Symbolic AI, among the earliest “attempts” of AI, involved humans defining large collections of rules. Supervised learning offloaded the task of hand-writing these rules to a learned algorithm, but required humans to hand-label data meticulously. Deep reinforcement learning shifted human effort from labeling examples to defining the reward functions and environment, whether through human preference (RLHF+) or hand-specified verifiers (RLVR+). Today, agents are climbing benchmarks written in natural language, e.g. autoresearch, but the trajectory points further: state a goal, and let the agent experiment on training recipes, reward functions, and environments until it reaches that goal.

Foundational robotics models lag behind contemporary language models. But as frontier labs close in on automated researchers, and the robotics industry builds out more environments for verifiable reward, more of the search falls to autonomous systems. Eventually what’s left is the task of defining the outcomes we want, and the evaluation criteria via which we specify those.

### Where does this take us?

As robotics research advances we’ll see an accelerated progression of capabilities. Take the humble laundromat:

Today, robots in a laundromat can fold a t-shirt, medium towel, or shorts.
Soon that will expand to all clothing, even fitted sheets.
Next, we’ll see learned systems loading and unloading machines, alongside handling the folding.
This will evolve to a point where a robot handles dirty laundry on one end, and produces clean folded laundry on the other.

In a few years, robots will run our laundromats, clean our homes, cook our food, and handle many other aspects of physical labor for us. But capabilities won’t plateau.

Instead, we’ll continually re-evaluate the frontier of expectations we have for these systems. We’ll desire longer time horizons on task execution, and faster performance. We’ll also expect personalities, and behaviors matched to our human preferences. We’ll want capabilities today that are difficult to imagine, but become apparent as robots become larger parts of our lives.

Constant in all of this will be a gap between what we desire from our robots, and what we have. It’s quite possible this gap never fully saturates, and instead becomes an ever-moving target. Evaluation must adapt to continually measure this gap, and ultimately it will be via this measurement that we steer these systems towards what we want.

### Get the latest updates from Parametric.

# Selenium: Agentic Retrosynthesis for Hard Molecules | b12

**URL:** https://b12-labs.com/blog/selenium-strategy-first-retrosynthesis/
**Description:** Meet Selenium, b12's agentic retrosynthesis system for turning ambitious molecules into practical routes from purchasable starting materials.

---

## Agentic Synthesis: Making the molecules models want

July 22, 2026
·
b12 Team
·
9 min read

AGENTIC SYNTHESIS
RETROSYNTHESIS
LAUNCH

### How chemists make stuff

Retrosynthesis is how chemists create the plan for making a new molecule.1 The chemist starts with the target and reasons backward: what substances do I have to mix, to get to this product? What simpler structures could produce it? How could those in themselves be made? The process continues until it reaches simple starting materials that can actually be bought. That chain becomes the roadmap: the same reactions, run forward, that build the target from simple materials. None are guaranteed to work however, and some may never have been tried on these exact molecules.

Every molecule is a different planning problem. At each stage a chemist chooses both a reaction and its place in the sequence, and a step that looks plausible on its own can create a dead end later. A good strategy anticipates those interactions and organizes the whole synthesis around a few key decisions.

That plan determines whether a new medicine lives or dies: poor planning can make a promising molecule look years away and kill it before it reaches the lab, while smart planning can reveal a shorter, credible path. Until we can plan routes as ambitiously as models design them, synthesis remains the bottleneck.

### How we are solving synthesis planning

Chemists are trained precisely for this. Before writing down a single reaction, they study the molecule, identify where its complexity lies, anticipate the main challenges, and decide how those challenges might be overcome.

Traditional synthesis-planning systems often begin with reactions that look plausible and search through their possible combinations.2 This can produce many routes built from well-known chemistry, but it does not guarantee that the steps form a coherent plan.

Today, we are introducing Selenium, our synthesis agent. Selenium approaches the problem as a chemist would: understand the molecule, form a strategy, write the route, evaluate it, and iterate.

Selenium is a multi-agent system powered by frontier reasoning models. It runs a loop that starts by carefully analyzing the target to gain a deep understanding of its structure and form a high-level strategy. Route-developer agents turn that strategy into an actual sequence of reactions: an actionable object the system can evaluate. Other agents then criticize and evaluate each step in the route, and the loop begins again, now with better context on the strengths and shortcomings of the particular strategy. This is agentic synthesis: a way of coming up with novel synthetic ideas, making them concrete, and iterating on them to reach the full potential of each one.

At b12 labs, we treat synthesis as one connected planning problem. Selenium can incorporate strategic guidance from chemists, account for laboratory constraints, and revise its plans as new evidence appears.

When a model designs a molecule for a biological purpose, we should make that molecule, instead of quietly replacing it with an easier cousin or abandoning it because the chemistry filters deemed it “too ambitious.”

### Does it think like a chemist?

We tested Selenium on 100 molecules with published syntheses from experts. Because Selenium proposes several routes for each target, we asked two separate questions:

Does it recover the original idea? That is, can the system come up with the same strategic idea as experts?

Does it find other plans worth pursuing? Even when not the same idea as experts, are solutions still valid? Are they chemically feasible as a whole?

Across all 100 targets, Selenium recovered the expert’s strategic idea on 80% of cases, while traditional retrosynthesis systems did so on at most 20%. Its strongest routes also came very close to the expert references on the same feasibility measure, showing that different strategic ideas can still produce strong plans.

Selenium generates several distinct strategies, often all strong and strategically sensible. Surprisingly, the highest-quality route is frequently not the one that matches the expert’s: strategy and feasibility are measuring genuinely different things. The real proof, as ever, is a prospective target and the lab3, more on that later.

On 100 diverse targets, Selenium recovered the expert strategy on 80% of them, versus at most 20% for traditional systems (vertical axis). The horizontal axis is easy to overlook and just as important: how close each system's strongest route came to expert-level feasibility. General coding agents that recover the idea ~56% of the time still leave a feasibility gap of 12 points; Selenium closes it to under one point, sitting essentially on top of the expert reference.

### Making what the models want

Drug discovery has always balanced ambition against what can actually be made. Large libraries became standard because familiar building blocks and reliable reactions produce many compounds quickly4. Good for numbers, but places a boundary around what can be explored. Generative design removes that boundary:5 a model is not limited to the catalog, and can propose entirely new molecules for a biological objective, even when no one yet knows how to make them.

The most valuable of those molecules are also the least repetitive. They live in the long tail: unusual scaffolds, delicate 3D shapes, reactive groups that interfere with each other, bonds with little precedent6 where every choice depends on the rest of the molecule. This is where agentic synthesis matters most. While traditional systems scale repetition and propagate what is already known, Selenium reasons around the details of each target, even when the best path has no close precedent. For every day work, scientists are using Selenium for scouting analog routes, improving process efficiency, and steering toward building blocks that they have on their shelves.

As design models improve, more of the bottleneck moves downstream. Models can easily produce thousands of structures, but none becomes a medicine or material until it becomes a physical sample that can be tested. At b12 labs, we build the tools to break through that bottleneck. Selenium is the planning layer between molecular intelligence and the physical world, and Palladium and Cobalt carry that work into experiment design and lab automation. The goal is simple:

Make the molecules the models want.

FREE ACADEMIC ACCESS

Try Selenium on your own molecules
Try Selenium free

Today, we are opening free access to academic and nonprofit researchers. Bring the molecule you have been thinking about: the ambitious one, the one worth making. We would love to see what Selenium finds!

### Try Selenium on your own molecules

### References

Corey, “The Logic of Chemical Synthesis: Multistep Synthesis of Complex Carbogenic Molecules,” Nobel Lecture, December 8, 1990.
Segler, Preuss & Waller, “Planning chemical syntheses with deep neural networks and symbolic AI,” Nature 2018.
Strategy matches were scored by an LLM-as-judge, an approach validated in: Bran et al., “Chemical reasoning in LLMs unlocks strategy-aware synthesis planning and reaction mechanism elucidation,” Matter 2026.
Roughley & Jordan, “The Medicinal Chemist’s Toolbox: An Analysis of Reactions Used in the Pursuit of Drug Candidates,” J. Med. Chem. 2011.
Gómez-Bombarelli et al., “Automatic Chemical Design Using a Data-Driven Continuous Representation of Molecules,” ACS Cent. Sci. 2018; and recent work on generative molecular design.
Lovering, Bikker & Humblet, “Escape from Flatland: Increasing Saturation as an Approach to Improving Clinical Success,” J. Med. Chem. 2009.

### b12 labs

b12 labs builds AI agents for chemical synthesis, experiment design, and lab automation.

### Get the next synthesis note.

Short technical updates on AI agents, experiment design, and automated chemistry from the b12 labs team.

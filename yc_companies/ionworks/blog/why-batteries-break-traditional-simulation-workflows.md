# Why Batteries Break Traditional Simulation Workflows | Ionworks | Ionworks

**URL:** https://ionworks.com/blog/why-batteries-break-traditional-simulation-workflows
**Description:** Battery engineering is still stuck in build-test-iterate cycles. The simulation tools that transformed other industries haven't worked for batteries, because th

---

## Why Batteries Break Traditional Simulation Workflows

Battery engineering is still stuck in build-test-iterate cycles. The simulation tools that transformed other industries haven't worked for batteries, because the hard part isn't the geometry. It's the physics.

### Why battery modeling is different

In most engineering simulation, the physics is well understood. The challenge is scaling up the geometry. If you're designing a skyscraper, you know the shear modulus of the steel beams and the compressive strength of the concrete. The hard part is meshing a complex 3D structure and solving the equations efficiently. Aerodynamics is similar. The material properties of air are well characterized. The difficulty is resolving turbulent flow around intricate shapes.

Traditional CAD-based simulation tools were built for this kind of problem. You input your material properties (often looked up from a database), input your design as a CAD file, and the solver gives you the result. Companies like ANSYS and COMSOL have been enormously successful applying this approach to structural mechanics, fluid dynamics, and electromagnetics.

Naturally, the same companies have tried to apply this approach to batteries. It hasn't worked particularly well. The reason is that in batteries, the geometry is actually pretty simple. A cell is essentially a stack of thin layers. The hard part is the physics and the parameters.

In this sense, batteries are much closer to living organisms than they are to physical infrastructure. Their behavior depends on a web of interdependent properties. Those properties are hard to measure, hard to decouple, and often change with context. A few examples:

Interfacial properties depend on the combination of materials, not just the materials themselves. The intercalation reaction rate at an NMC cathode surface depends on the electrolyte it's paired with, the additives present, and even how the electrode was processed. You can't just look this up in a table.

Properties change their meaning at different scales. You can measure lithium diffusivity in a single particle using techniques like GITT. But the cell-scale model typically assumes spherical particles. That changes what "diffusion coefficient" actually refers to. The model parameter is no longer the fundamental material property. It's an effective parameter that absorbs the complexity of the real microstructure.

### Should we give up on physics and just use AI?

This is a question we get a lot. If the parameters are so uncertain and the models are approximations anyway, why not skip the physics entirely and train a machine learning model on the data?

There are a few reasons this doesn't work well at the R&D stage. First, we're typically working with relatively small datasets. A battery development team might have rate capability data at a handful of C-rates, a few temperatures, and maybe some cycle life data. That's not enough to train a general-purpose ML model that can extrapolate reliably to new conditions.

Second, individual datasets can't easily be combined under a single ML model. A half-cell test, a rate capability test, and an EIS measurement each tell you something different about the cell. A physics-based model provides the framework for stitching those sources into a coherent picture. A purely data-driven model would need to learn that structure from scratch. Doing so requires far more data than is typically available.

Third, we do know some physics. Conservation of mass tells us that all of the lithium in the battery has to go somewhere: mostly shuttling back and forth between the electrodes, but sometimes going into side reactions like SEI growth or lithium plating. These constraints are extremely powerful and shouldn't be thrown away.

That said, AI does show real promise at the material level, where large datasets from high-throughput experimentation or DFT calculations are more readily available. The right approach isn't physics or AI but rather physics and AI, using physical models as the backbone and data-driven methods to fill in the gaps.

### Introducing the Simulation OS

Given all of this, what does a good battery simulation workflow actually look like? We think of it as a four-step loop: measure, train, predict, optimize.

#### Measure

Every battery simulation effort starts with data. At a minimum, this includes testing data on the full cell itself: rate capability tests at different C-rates and temperatures, perhaps some drive cycles or other application-relevant profiles. Sometimes it includes more advanced characterization: half-cell testing to separate cathode and anode contributions, EIS for impedance characterization, or direct measurement of internal properties like electrode thickness and porosity.

The Simulation OS provides a system of record for this data. It harmonizes, stores, visualizes, and exposes battery R&D data in a standardized format. Every cell test lives alongside the metadata of the cell that was tested: chemistry, format, electrode specifications, electrolyte composition, and manufacturing parameters like press density and formation protocol.

#### Train

Using the data you've collected, the next step is to identify the parameters that can't be directly measured. Within the battery modeling community, this step is more commonly called "parameterization," but it's conceptually equivalent to model training in machine learning. You have a physics-based model with some known parameters and some unknown ones, and you fit the unknowns to your experimental data.

Just like in classical ML, you use train/test splits to validate that the model generalizes. You might fit the model to rate capability data and then check whether it accurately predicts a drive cycle that wasn't used in training.

#### Predict

Once you have a parameterized model, you can use it to explore scenarios that would be expensive or time-consuming to test experimentally. This is where simulation really starts to pay off.

You can predict how electrode thickness or press density shifts the tradeoff between energy density and power. You can simulate a fast-charge protocol and track internal variables that are hard or impossible to measure directly: anode potential for plating risk, core temperature, or mechanical stress in the active particles. You can evaluate how different formation protocols affect initial capacity loss and SEI stability. You can project degradation pathways under the same duty cycle, or under a completely new one.

These are questions that would otherwise take weeks or months of bench work to answer. Prediction alone still requires trial and error. You ask "if I change X, what happens to Y?" and iterate. Different electrode thicknesses, different press densities, different charge profiles, checked one at a time. It's faster than running the experiments. You're still searching through the design space by hand.

#### Optimize

Optimization flips the script. Instead of starting with a design and predicting its performance, you start with the target performance and let the system find the best design.

Instead of "if I add 5% silicon, what is the effect on energy density and swelling?", you ask "what silicon content will give me 350 Wh/kg and no more than 10% electrode expansion?" Instead of manually sweeping through formation protocols, you ask "which formation protocol maximizes coulombic efficiency while minimizing first-cycle capacity loss?" Instead of guessing at charge profiles, you ask "what is the fastest charge rate that avoids lithium plating across the full temperature range?"

This extends naturally to manufacturing parameters too. Rather than running dozens of simulations at different press densities and coating thicknesses, you specify your energy density target and cycle life requirement and let the optimizer find the combination of manufacturing parameters that gets you there.

This mode is particularly powerful because it lets engineers specify what they want and lets the model figure out how to get there. It turns simulation from a tool for checking ideas into a tool for generating them.

### The loop

It's common for the first pass through these four steps to not give perfect results. The model might not be accurate in the new operating conditions suggested by the optimizer, or you might enter a regime where a new constraint becomes important that wasn't considered initially (for example, surface temperature limits during fast charging).

This is fine, and expected. You just repeat the loop: collect new data in the regions where the model was inaccurate, add any new constraints you've identified, and retrain. The model learns to fit the newly available data, and your predictions get more reliable with each iteration.

This iterative process is very different from the traditional CAD simulation workflow of "set up the model, click solve, get the answer." It's closer to how ML practitioners think about model development: an ongoing cycle of data collection, training, validation, and refinement. The difference is the model encodes physics rather than being a black box. It generalizes better with less data. Results stay interpretable and trustworthy.

### Frequently asked questions

Q01
Why don't traditional CAD-based simulation tools work well for batteries?
+
CAD tools were built for problems where the physics is well known and the geometry is hard. Batteries are the opposite: the geometry is a simple stack of thin layers, but the physics, material properties, and parameters are difficult to measure and shift with context.
Q02
Why isn't a pure machine-learning approach enough for cell-level modeling?
+
R&D datasets are usually small and fragmented across different test types (rate capability, EIS, half-cell, cycling), and a black-box model has no way to enforce conservation of mass or other constraints we already know hold. Physics-based models supply the structure that ties those data sources together and generalizes beyond the training set.
Q03
What does "training" a physics-based model actually mean?
+
It means fitting the parameters that can't be measured directly (diffusion coefficients, exchange current densities, contact resistances) to experimental data, using the same train/test discipline as machine learning. Within battery modeling this is usually called parameterization.
Q04
How is the optimize step different from running parameter sweeps?
+
A sweep asks "what happens if I change X?" and you inspect the result. Optimization inverts the question: you specify the target (energy density, charge time, plating margin) and the solver searches the design space for the parameter combination that meets it. Book a demo or get in touch to see the Simulation OS in action.

#### Battery Parameter Estimation for R&D Teams

#### Why is parameterisation so hard?

#### Our relationship with PyBaMM

#### See how teams simulate batteries together

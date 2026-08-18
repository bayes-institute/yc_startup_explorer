# Electronic Component Search Engine | Stillwind

**URL:** https://stillwind.ai/blog/stillwind-system-builder
**Description:** Find the right electronic parts across manufacturers and datasheets instantly. Search by specs, description, or part number. Skip the datasheet digging.

---

## Stillwind Builder - From Idea to BOM in the order of minutes

Launching Stillwind Builder - The Design Copilot For Electrical Design

### How it works

Let’s stick with that small drone power-rail system. Stillwind Builder works in three stages.

Design Spec

After prompting Stillwind Builder to help us design a small drone PCB, it will first ask some clarifying questions and then proceed to draft a design document that lays out the functionality of the board. Here we need to nail down the intended flight time, power budget, size constraints, etc.

This step is meant to ground all subsequent steps to a shared source of truth regarding the design.

While we can make adjustments, we are happy with the spec and decide to go with the design and the agent moves to the next stage. The agent will now decide on all component slots we need to fill for the BOM.

Formalization

The agent now has a functional picture of the drone and knows which components it needs to search for, so it can derive a system of equations that describe the design. The agent will think through which design dimensions and resource budgets are relevant here.

For our drone this is dominated by the power rail, that needs to ensure that our voltage converter circuit supplies the MCU and all other components according to their specifications. This may take a while as complex systems can have a high number of coupled specifications.

A good way to think about this is as a constraint graph. For the drone, the 3.3 V power rail is a simple example. Each component slot exposes a few variables the agent needs to care about: input voltage range, output voltage, maximum current draw, and so on.

If the user says the board runs from a single-cell LiPo, the system can pin the battery envelope:

#### Design Spec

After prompting Stillwind Builder to help us design a small drone PCB, it will first ask some clarifying questions and then proceed to draft a design document that lays out the functionality of the board. Here we need to nail down the intended flight time, power budget, size constraints, etc.

This step is meant to ground all subsequent steps to a shared source of truth regarding the design.

#### Formalization

The agent now has a functional picture of the drone and knows which components it needs to search for, so it can derive a system of equations that describe the design. The agent will think through which design dimensions and resource budgets are relevant here.

For our drone this is dominated by the power rail, that needs to ensure that our voltage converter circuit supplies the MCU and all other components according to their specifications. This may take a while as complex systems can have a high number of coupled specifications.

#### Component Candidate Search

Once Stillwind Builder has completed, it will give a choice of matching components that fit into the design, along trade-off axes like budget or performance. Expanding each option directly shows the extracted specifications of the component that are relevant for the design and the proof of where they were extracted from in the component's datasheet.

#### Violation Detection and Backtracking

After each selection of a component the agent will check if the system of equations is still valid and all requirements are satisfied. If any of them is violated, say the GPS module and IMU together push the rail load beyond what the current regulator candidate can safely supply, the violation will be highlighted and it is up to us to decide to either relax the constraint or to re-run the search for a different component.

### What’s up next?

Stillwind Builder targets the design workflow from idea to locked design. The steps coming afterwards, specifically drawing the schematic and routing the board, are similarly cumbersome and in many cases automatable if footprints are known. We are currently working on Stillwind Router, a global footprint library and an extension of the agent to automatically derive a wired and checked schematic and eventually a routed board.

### Give it a try!

We give any new user two free requests to Stillwind Builder. We would also love to hear your feedback under contact@stillwind.ai!

---
## Images

![Matching component candidates](images/03_candidates_CTolR5Cu.webp)
![Datasheet proof of extracted specifications](images/04_datasheet_ChFBBqkL.webp)
![Component slots for the BOM](images/05_components_Dp7VSOPL.webp)
![System of equations describing the design](images/06_equations_DH5RUL4D.webp)
![Stillwind Builder - From Idea to BOM in the order of minutes](images/07_stillwind-system-builder_D2sXtRkb.webp)
![Stillwind Builder drafting a design spec](images/08_initial-request_BDxLdomU.webp)

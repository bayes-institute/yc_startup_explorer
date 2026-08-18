# Vassar Robotics — Gearbox-Free Arms for Robot Learning

**URL:** https://vassarrobotics.com/#hero
**Description:** Vassar Robotics builds transverse-flux motors and gearbox-free robot arms for embodied-AI labs — clean training data, zero-shot sim-to-real enabled at the joint, fleets that don't drift. Zero backlash, current ≈ torque, no gear wear. Software included.

---

## Gearbox-Free
Arms Built for
Robot Learning

Transverse-flux direct drive deletes the gearbox from every joint — demonstrations at full human speed, an actuator your simulator can actually model, fleets that don't drift with wear.

### Your model learns the gearbox, too

Every demonstration you record and every policy you transfer passes through a gear train first — backlash, stiction, a speed cap, and wear, written into every sample. Your model fits all of it, faithfully.

### One component, four artifacts

The gearbox trades away speed and corrupts position, force, and consistency — four artifacts per joint, multiplied by every joint in the arm. And the map from commanded current to delivered torque becomes a function nobody can write down exactly, one that changes as the teeth wear.

### You're already paying for the gearbox

Harmonic gears, real-world RL, or learning it as part of the embodiment — three workarounds, three different bills. Building the body in-house doesn't escape them — those joints still need one of the three — it just adds the biggest bill: time and resources that could have gone into data and models.

### Remove the gear train and the artifacts go with it

Vassar transverse-flux motors put torque directly at the joint: full speed, zero backlash, current that reads as torque, nothing meshing to wear. The artifacts aren't compensated, calibrated, or learned around — they're gone.

### Removing the gearbox was never the hard part — torque density was

A gearbox-free joint only works if the bare motor makes working torque: radial flux tops out near 0.3–0.5 N·m in the humanoid joint envelope — our design targets ~3 N·m, on the order of 6–10×, and the first bench prototype already delivers it: 3 N·m rated, 500 RPM, ⌀60 mm. You're going to verify our numbers anyway — we'd rather you start from accurate ones.

### One architecture, from wrist to hip

Off-the-shelf actuators climb a steep diameter-versus-torque curve — more torque means a bigger motor or a bolted-on gearbox, and a different dynamics model at every joint. One family, sized to the joint, means one actuator model, one control interface, one set of assumptions from wrist to hip.

### The joint doesn't edit your demonstrations

With no teeth in the path, demonstrations run as fast as the operator can move — dexterous, contact-rich, and the demo you give is the trajectory the robot records. And because current maps to torque, a usable force signal comes free with every demonstration.

### Physics clean enough to simulate faithfully

No backlash, no stick-slip, no load-dependent mesh friction — what's left is low-order motor physics your simulator can model in high fidelity. The closer the simulated joint sits to the real one, the smaller the gap your policy has to cross: the actuator side of zero-shot transfer, addressed at the source. Domain randomization goes back to covering the world, not your own transmission.

### The fleet you deploy stays the fleet you trained

Gear teeth wear differently on every unit, so a geared fleet slowly walks away from its own baseline. With nothing meshing to wear, month 12 behaves like day 1 — the plant doesn't wear out from under your policy.

### We do the plumbing — you keep the models

Firmware, drivers, a torque-level control API, sim-ready models — the layer between your training stack and the copper ships with the hardware. Your data and models stay yours: we're a component in your system, not a platform you have to join.

### Arms first — then the full body

A gearbox-free arm ships first — torque-level control, simulation-ready, software included. Then the same gearbox-free joints scale into the full body, and the actuator models, tooling, and control interface you build on the arm carry over. If you want your hardest task on early hardware, or to shape the spec while it's still movable, talk to us now.

### Built by people who have shipped robots before

200+ robots delivered, patents on an implementation of transverse flux that scales, US R&D with DFM and manufacturing in Asia. Designed to be made, not just demoed — when your stack depends on a joint, the supplier's ability to keep making it matters.

### Tell us what you're training

Write to us with what you're building and what your joints need to do — we'll tell you exactly where the hardware stands, measured numbers and honest targets included. Real technical questions get real technical answers.

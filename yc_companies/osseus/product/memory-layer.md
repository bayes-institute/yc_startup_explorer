# Memory layer | Osseus

**URL:** https://osseus.ai/product/memory-layer/
**Description:** The Osseus memory layer: every artefact version, result, decision, supplier constraint and owner connected in one permissioned record that every workflow can use.

---

## The robot is one system. Give its record one place to live.

Mechanical designs, robot models, software, test results and supplier feedback each sit in their own tool. The memory layer is what connects them, and what every Osseus workflow reads from.

Book a demo
How permissions work

#### CAD, drawings + BOMs

Geometry, interfaces, tolerances, electronics and released configurations

SolidWorks
Altium
Teamcenter

#### Robot description + models

Frames, joints, limits, inertia, calibration and simulation assets

#### Firmware + robot software

Real-time control, safety I/O, middleware, planning, perception and learned policies

ROS 2
RTOS / in-house

#### Tests, sim + robot data

Scenarios, bench and hardware-in-the-loop tests, calibration, logs and reports

Isaac Sim
MCAP
HIL / reports

#### The Osseus memory

Every artefact version, result, decision, supplier constraint and owner stays connected in one permissioned record that every workflow can use.

Permissions mirrored
Source-linked
Version-aware

##### Keep the reason with the change.

Review a decision with its evidence, history and rationale attached.

##### Reuse what suppliers have taught you.

Carry supplier feedback, manufacturing limits and past exceptions into future designs.

##### See what else needs to change.

Trace a hardware change into affected software, configurations and tests.

##### Turn findings into owned work.

Create an issue with the originating file, comment and decision still attached.

### Permissions mirrored

Roles, groups and confidentiality structure are read from your source systems and applied at answer time. If you cannot open it, the memory will not summarise it.

### Source-linked

Nothing is asserted without the artefact behind it. Every answer, finding and draft carries the file, the revision and the person accountable for it.

### Version-aware

Evidence is tied to the configuration it was produced at, so a result stops counting the moment the design it was measured on moves on.

### Point your own agents at the same record.

You do not have to use our agents. Query the memory layer directly and build whatever your team needs on top of it: triage bots, release gates, custom review checks.

Scoped to the caller. An agent inherits the permissions of whoever it acts for. It cannot read past that boundary, and neither can its output.
Evidence, not prose. Every response carries the artefact and the revision behind each claim, so your agent can cite its work.
Actions stay proposals. Anything that would write to a connected tool comes back pending, for a named person to approve.

POST /v1/memory/query
{ "question": "Is bracket REV-D cleared for flight?" }

200 OK
{
  "answer": "No. Thermal-vac passed on REV-C, not REV-D.",
  "citations": [{ "artefact": "TVAC-12", "rev": "REV-C" }]
}

### See it on your own programme.

Bring one real change. We will show you what the memory layer already knew about everything it touched.

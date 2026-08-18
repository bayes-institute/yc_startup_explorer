# Neuron Industries | Cortex AIC: The AI-Programmable Industrial Controller

**URL:** https://neuronindustries.com
**Description:** Cortex AIC is the AI-native industrial controller that works in place of the PLC. Describe control logic in plain English, deploy deterministic real-time Python, and get the IDE, HMI, historian, and data streaming built in. Zero runtime licenses.

---

## Meet the Cortex AIC.

AI-native industrial controller that works in place of the PLC, with the IDE, HMI, historian, and data stack built in.

Learn more
How it works
For investors

Y
Backed by Y Combinator

### The whole control stack.
One box, one browser tab.

Every Cortex serves its own IDE: nothing to install, works fully air-gapped.

#### Describe the behavior. Get real-time code you can read.

The Workspace is a conversation with your controller. State a requirement in plain English; Synapse writes deterministic real-time Python — a scan-cycle controller.py plus an event-driven supervisor — and keeps a readable behavior summary in sync. Before generating logic, it flags ambiguities and prompts you to resolve them — a safety pass over the edge cases and interlocks you haven't specified yet.

First logic in minutes, in a browser. No 2 GB vendor IDE, no dongle, no ladder dialect from the nineties.
Ordinary, auditable Python — hand-tune any line when you need to be exact.
One-click deploy verifies the cycle-time budget on target before it pushes.

#### Your wiring, discovered and drawn as it's actually installed.

Cortex scans the fieldbus and renders every module as it physically appears: printed terminal numbers, live state on every point, status letters matching the LED block. Hover a terminal to find the wire on screen; hover a row to find it on the module. Rename channels, set engineering units and calibration inline, and watch commands round-trip with a real hardware acknowledgement.

Commissioning without the spreadsheet: the drawing on screen matches the panel in front of you.
Tag names become the vocabulary the AI programs with. Label the plant once, use it everywhere.
EtherCAT, EtherNet/IP, PROFINET, and Modbus TCP reach ~99% of third-party I/O.

#### The robot is just another device on your controller.

Discover a supported arm on the fieldbus subnet and Robot Studio lights up: discrete jog, Cartesian moves, trajectory playback, and fault recovery — driven by the same controller that runs the rest of the cell.

No separate teach-pendant ecosystem to license, learn, and integrate against.
Arm and process share one program, one I/O namespace, and one test bench — interlocks live in one place, not across a fieldbus bridge.

#### Every deploy, snapshotted on the box. Restore in one click.

Each version captures the code and the full I/O setup: tags, units, calibration, all in a point-in-time snapshot versioned with Git on the controller itself. It works completely air-gapped. Connect a GitHub repository and every version also mirrors as a commit your whole team can browse.

"What changed since Tuesday?" has an answer on the machine, not in someone's laptop folder.
Restore is point-in-time and non-destructive: the running bundle is untouched until you deploy.

#### Prove the behavior before the line ever runs it.

Every behavior in the summary becomes a test. Synapse drives the relevant input with a synthetic waveform, holds everything else as preconditions, and runs your actual controller.py in a simulator — asserting the output lands within a bounded window of scan cycles. The same assistant that wrote the code writes and maintains the test specs.

Verification is the deploy gate: you see pass/fail per behavior before you trust the machine with it.
Tests are timed in scan cycles, the way control engineers actually reason about response.

#### Your machine's modes, visible instead of buried in rungs.

State machines are first-class in the runtime: named states, guarded transitions, and per-state timeouts in a few lines of Python. Synapse draws the diagram as you type and monitors it live, with a flight recorder of every transition — so "why did it fault at 2 a.m.?" is a lookup, not an archaeology project.

Process structure is explicit, reviewable, and testable — not implied by scattered bits.
Live state and transition history stream into the built-in historian.

#### A full historian, built into the controller.

Hippocampus, the on-device data store, captures field I/O, per-cycle program signals, and system state at full rate, then lets you explore it in the browser: pick channels, drag to zoom, watch live values stream in.

No third-party historian license, no per-tag pricing. On-prem by default, on hardware you own.
Commissioning, tuning, and incident forensics use the same tool operators already have open.

#### Your data, in your schema, on your broker.

Stream live measurements to the systems you already run: forward natively to InfluxDB, publish MQTT in your own schema, serve or consume OPC UA, and speak ROS 2 topics and Zenoh out of the box.

No protocol-gateway boxes, no "unlock OPC UA" upcharge. Open egress is the default.
Egress is decoupled from the control core: a slow broker can never stall the machine.

#### Upload your real P&ID. It becomes the operator screen.

Drop in the drawing you already have. It stays exactly as drawn, and Synapse pins live readings onto every tagged component. Typed elements get industry state cues: valves go green when open, rotating equipment spins while running. Commandable elements actuate from a tap, with server-side validation on every write. The same screens drive a full-screen operator kiosk mode on any display.

Operator screens without an HMI-package license, or redrawing your plant in a vendor editor.
The P&ID your engineers stamped is the interface your operators touch.

### One platform.
Two configurations.

Cortex Mini and Cortex run the same Synapse software. They differ in real-time performance, connectivity, and certifications.

COMPACT
Cortex Mini

Soft real-time control for machines, skids, and retrofits. The full AI-native stack in its smallest form.

MAX SCAN RATE
1000 Hz
P99.9 JITTER
3 µs
REAL-TIME CLASS
Soft real-time
MOTION
EtherCAT
$2,950
ONE-TIME · SOFTWARE INCLUDED · ZERO RUNTIME LICENSES
Talk to us
Full specs
PERFORMANCE
Cortex

Hard real-time with integrated motion, four Ethernet ports, and a SIL-rated safety path, for the lines that can't blink.

MAX SCAN RATE
4000 Hz
P99.9 JITTER
0.5 µs
REAL-TIME CLASS
Hard real-time
MOTION
Integrated
$6,450
ONE-TIME · SOFTWARE INCLUDED · ZERO RUNTIME LICENSES
Talk to us
Full specs

BOTH INCLUDE:
SYNAPSE IDE
DISPLAY + CAMERA
GIGE VISION
MQTT · OPC UA · REST · ROS 2 · ZENOH · GRPC
ZERO RUNTIME LICENSES

#### Cortex Mini

Soft real-time control for machines, skids, and retrofits. The full AI-native stack in its smallest form.

MAX SCAN RATE
1000 Hz
P99.9 JITTER
3 µs
REAL-TIME CLASS
Soft real-time
MOTION
EtherCAT

$2,950
ONE-TIME · SOFTWARE INCLUDED · ZERO RUNTIME LICENSES

Talk to us
Full specs

#### Cortex

Hard real-time with integrated motion, four Ethernet ports, and a SIL-rated safety path, for the lines that can't blink.

MAX SCAN RATE
4000 Hz
P99.9 JITTER
0.5 µs
REAL-TIME CLASS
Hard real-time
MOTION
Integrated

$6,450
ONE-TIME · SOFTWARE INCLUDED · ZERO RUNTIME LICENSES

Talk to us
Full specs

### Product specifications.

FEATURE	CORTEX MINI	CORTEX
Max scan rate	1000 Hz	4000 Hz
Max jitter	10 µs	2.5 µs
P99.9 jitter	3 µs	0.5 µs
Real-time class	Soft real-time	Hard real-time
Display	Yes	Yes
Camera	Yes	Yes
EtherNet/IP	Yes (no CIP Sync)	Yes
PROFINET	Yes	Yes
PROFINET IRT	No	Yes
EtherCAT	Yes	Yes
Modbus TCP	Yes	Yes
HMI support	Yes	Yes
Serial (CAN, RS485/RS422/RS232)	Yes	Yes
Motion	EtherCAT only	Integrated motion
GigE Vision	Yes	Yes
Synapse IDE	Included	Included
Ethernet ports	2× multi-purpose	2× IT · 2× OT
Data protocols	MQTT, OPC UA, REST, ROS 2 Topics, Zenoh, gRPC
Database support	InfluxDB, any ODBC SQL database
USB data logging	Yes	Yes
Certifications	UL + CE	UL + CE
Safety	None	SIL 1
COMPUTE
CPU	ARM A72 Quad + A53 Quad	ARM A72 Quad + A53 Quad
GPU	Mali-G52 MC3	Mali-G52 MC3
NPU	6 TOPS	6 TOPS
Memory	4 GB	8 GB
Storage	32 GB · expandable to 1 TB	64 GB · expandable to 1 TB

Specifications reflect current production targets and are subject to change.

### See Cortex on your process.

Thirty minutes with the founders. Bring a control problem you're fighting today. We'll walk through exactly how Cortex would handle it, from I/O tagging to deploy.

Schedule a discovery call
For investors

Prefer email? hello@neuronindustries.com

---
## Images

![Synapse Workspace: chat panel, plain-English behavior summary, and generated real-time Python side by side](images/01_synapse-workspace.jpg)
![Synapse I/O config: auto-discovered fieldbus modules drawn as physically installed, with live channel values](images/02_synapse-io-config.jpg)
![Synapse version control: point-in-time snapshots of controller code and I/O setup with one-click restore](images/03_synapse-versions.jpg)
![Synapse History: on-controller historian trending servo position and target, with drag-to-zoom](images/04_synapse-history.jpg)

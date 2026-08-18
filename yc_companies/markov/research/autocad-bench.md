# Introducing AutoCAD Bench | Markov

**URL:** https://www.markovstudios.com/research/autocad-bench
**Description:** AutoCAD Bench evaluates computer-use agents on 50 precise 2D drawing and complete 3D AutoCAD modeling tasks.

---

### 1.Presenting AutoCAD Bench

AutoCAD Bench tests whether multimodal agents can translate a dimensioned reference drawing into a correct, editable DWG. It is a fixed 50-task benchmark spanning 2D drafting and 3D reconstruction. Each agent receives a task prompt, a reference image, and a clean AutoCAD document and must work through visible mouse and keyboard actions.

### 2.The tasks

The benchmark covers complete 2D drafting and 3D reconstruction across four difficulty levels. It includes 21 2D and 29 3D tasks.

2D basic: dimensioned profile
2D project: mechanical linkage
3D basic: rounded bracket
3D project: threaded and knurled part

#### Task distribution

DIFFICULTY	2D	3D	TOTAL
Basic	3	7	10
Intermediate	6	6	12
Advanced	6	8	14
Project	6	8	14
Total	21	29	50

#### Expected output

2D: a complete Model Space drawing with correct geometry, dimensions, leaders, notes, center marks, and centerlines.

3D: true 3D Model Space geometry and a complete Layout1 sheet with every shown orthographic, isometric, section, and detail view and annotation.

### 3.The harness

Each turn observes one desktop state, emits an ordered action batch, and receives one fresh screenshot.

Diagram of the AutoCAD model harness showing task inputs, the model and available tools, its ordered action output, the AutoCAD environment, and screenshot feedback
Task
Model
Output
AutoCAD
Task prompt
Reference
Agent
click
double_click
drag
move
scroll
key
type
wait
done

Current desktop frame

FRESH EACH TURN

Computer-use actions

01
click(x, y)

02
type("...")

03
key("ENTER")

Visible desktop

Validate

Execute

Capture frame

attempt.dwg
FRESH SCREENSHOT STARTS THE NEXT TURN

The loop ends when the model saves attempt.dwg and returns done.

#### Task

#### Model

#### Output

#### AutoCAD

#### Task

Task prompt
Reference

#### Output

Computer-use actions

01
click(x, y)

02
type("...")

03
key("ENTER")

#### AutoCAD

Visible desktop

Validate

Execute

Capture frame

### 4.The sandbox

SOFTWARE
AutoCAD 2019 on Windows; one clean attempt.dwg is open at handoff.
DISPLAY
1920 × 1080, English locale, and a fixed versioned workspace.
ISOLATION
No shell, filesystem API, AutoLISP, automation API, MCP, external files, or desktop network access.
ARTIFACTS
Final DWG, screenshots, model turns, and input events are retained for audit.

### 5.Scoring

Only the final attempt.dwg affects correctness. A trusted AutoCAD evaluator opens the file and extracts entity, geometry, dimension, annotation, extent, 3D, layout, and viewport evidence. It also produces a normalized render.

The judge compares the reference, gold render, candidate render, and checksum-bound CAD evidence. Equivalent native constructions are accepted; wrong scale, proportions, orientation, missing features, and extra geometry are not normalized away. Its task score is the benchmark ground truth.

COMPONENT	WEIGHT	MEASURES
Geometry	60%	Contours, features, scale, and proportions
Dimensions	25%	Values, symbols, completeness, and association
Annotations	10%	Leaders, notes, center marks, and callouts
Presentation	5%	Legibility, overlap, clipping, and drafting fidelity

raw score = 0.60 × geometry + 0.25 × dimensions + 0.10 × annotations + 0.05 × presentation

geometry gate = 35 + 0.65 × geometry

task score = min(raw score, geometry gate)

For benchmark reporting, a task counts as completed when its evaluator score is at least 75.

### 6.Results

Completion is the share of benchmark tasks with an evaluator score of at least 75.

01 · OVERALL

Task completion by model

EVALUATOR SCORE ≥75 · 50 TASKS

0
50
100%
Sol
46.0%
23/50
Terra
14.0%
7/50
Fable 5
10.0%
5/50
Luna
8.0%
4/50
Opus 4.8
0.0%
0/50
Kimi K2.5
0.0%
0/50
Qwen3.7
0.0%
0/50
Sol leads with 23 completed tasks.

02 · MODALITY

2D versus 3D

2D N=21 · 3D N=29

Sol
2D
66.7% · 14/21
3D
31.0% · 9/29
Terra
2D
23.8% · 5/21
3D
6.9% · 2/29
Fable 5
2D
4.8% · 1/21
3D
13.8% · 4/29
Luna
2D
19.0% · 4/21
3D
0.0% · 0/29
Opus 4.8
2D
0.0% · 0/21
3D
0.0% · 0/29
Kimi K2.5
2D
0.0% · 0/21
3D
0.0% · 0/29
Qwen3.7
2D
0.0% · 0/21
3D
0.0% · 0/29
Sol leads both modalities: 14/21 in 2D and 9/29 in 3D.

03 · DIFFICULTY

Where capability holds

COMPLETION RATE

BASIC
INTERMED.
ADVANCED
PROJECT
Sol
50.0%
5/10
41.7%
5/12
50.0%
7/14
42.9%
6/14
Terra
30.0%
3/10
16.7%
2/12
7.1%
1/14
7.1%
1/14
Luna
20.0%
2/10
16.7%
2/12
0.0%
0/14
0.0%
0/14
Fable 5
30.0%
3/10
8.3%
1/12
0.0%
0/14
7.1%
1/14
Opus 4.8
0.0%
0/10
0.0%
0/12
0.0%
0/14
0.0%
0/14
Kimi K2.5
0.0%
0/10
0.0%
0/12
0.0%
0/14
0.0%
0/14
Qwen3.7
0.0%
0/10
0.0%
0/12
0.0%
0/14
0.0%
0/14
Sol retains capability across every difficulty tier.

04 · TRACE

Example of Sol successfully completing a task
REFERENCE
TASK INPUT
MODEL VIEW
STEP 01 / 46
Actions emitted

TURN 1 · 1 ACTION

01
click(764, 998)

Focus the AutoCAD command line for precise command entry.

#### Task completion by model

EVALUATOR SCORE ≥75 · 50 TASKS

#### 2D versus 3D

#### Where capability holds

#### Example of Sol successfully completing a task

##### Actions emitted

### 7.Findings

The command line became the primary interface

Models overwhelmingly drove AutoCAD through typed commands and keyboard input. Mouse use was rare, and many clicks only restored command-line focus.

88.8%

typed commands or key presses

KEYBOARD
MOUSE
Sol
5.2% mouse
Terra
7.2% mouse
Luna
8.8% mouse
Fable 5
14.6% mouse
Opus 4.8
18.3% mouse
641,347 direct interactions in the available traces across five runs. Wait and done actions are excluded.
Models act in bursts, then inspect

Long command sequences were often issued from a single screenshot. This suggests strong prediction of predictable AutoCAD state transitions, while also making a batch fragile when focus or dialog state diverges.

54.9%

of turns emitted multiple actions

90.2%

of actions occurred inside those batches

FRAME t
→
type(ARC)
key(ENTER)
type(x,y)
key(ENTER)
→
FRAME t+1

AVERAGE ACTIONS PER MODEL TURN

Sol
11.0
Terra
8.6
Luna
7.3
Fable 5
4.9
Opus 4.8
2.1
The model sees one frame, commits to a batch, then sees the result—predicting intermediate UI states rather than observing each action.
The score rewards the result, not the construction

One drawback of the benchmark is that the current evaluator judges the saved output; it does not score the intermediate action trace or construction history. A visually convincing drawing can therefore hide semantically different CAD geometry.

TARGET
SOL SUBMISSION
GEOMETRY OVERLAY

TARGET CONSTRUCTION

Radius-controlled arcs

SOL CONSTRUCTION

One S-shaped spline

FINAL EVALUATOR SCORE

86.3 / 100

In this task, Sol matched the silhouette and every displayed value, but replaced the target's radius-controlled left arcs with an unverified spline. The evaluator noticed the mismatch, yet the strong visual and dimensional match kept the score above the completion threshold.

Recognizable form was not enough

Anthropic runs often recovered the broad shape before the drafting was complete. Fable produced recognizable forms but missed exact geometry, dimensions, centerlines, annotations, and layout details. Opus performed worse: only two tasks scored above 50, and none reached 75.

Fable 5
FULL COVERAGE
Score ≥50
31/50
Score ≥75
5/50
Opus 4.8
FULL COVERAGE
Score ≥50
2/50
Score ≥75
0/50
Score ≥50 reveals the distribution only; task completion remains fixed at 75.

#### The command line became the primary interface

#### Models act in bursts, then inspect

#### The score rewards the result, not the construction

#### Recognizable form was not enough

### 8.Future Work

A stronger evaluator: pair visual scoring with entity semantics, geometric constraints, editability, and action-trace checks so visual similarity and CAD construction correctness are measured separately.

Extend the task set: the current benchmark contains only 50 tasks, which covers a fairly small distribution of real AutoCAD work. A larger, more varied set would provide a more representative measure of model capability.

### Looking for expert CAD computer-use data?

Talk to us
Browse samples

---
## Images

![AutoCAD desktop observed by Sol at model turn 1](images/01_frame_0000.webp)
![Dimensioned reference drawing for an AutoCAD task completed by Sol](images/02_reference.webp)
![Dimensioned reference drawing for an AutoCAD task completed by Sol](images/03_reference.webp)
![Sol's submitted drawing for the mouse-shaped AutoCAD task](images/04_advanced-030-candidate.png)
![Overlay comparing Sol's submitted drawing with the target](images/05_advanced-030-overlay.png)

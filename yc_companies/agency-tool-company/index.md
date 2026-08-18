# Agency Tool Company — Robot OTA Updates & Fleet Deployment

**URL:** https://agencytool.com
**Description:** Over-the-air (OTA) software updates and fleet management built for robotics. Ship code, containers and configs to field robots 20x faster than a docker pull.

---

## Field Robots
Faster.

Agency Tool Company gives robotics teams reliable infrastructure to build, deploy, manage, and operate real-world robots, so your team can focus on the things customers care about.

### Existing build and deployment systems weren’t built for robots.

Robots are more like pets than cattle. Cloud and IoT tooling assumes disposable, identical, always-connected machines. Fielded robots break those assumptions.

Deployment challenges bottleneck developer iteration and field rollouts alike. The friction and risk make operations and customer teams wary of shipping updates.

THE SOLUTION

We build tools for the reality of robotics.

### Over-the-air updates for one robot on your bench or thousands in the field.

#### One line to install

No agents to babysit, no infrastructure project. Install on a robot and ship your first update in minutes.

$ curl -fsSL ⣒⡷⡩⢌⡓⡮
the install host, withheld until launch,
 | sh

Install link coming soon

#### 20x faster than a docker pull

Smart delta updates and compression move only what changed, so even 10GB+ images update in a fraction of the time.

DOCKER PULL
ATC DEPLOY
−95%

#### Works with your setup

Smart defaults out of the box but flexible to suit the reality of robotics.

ROS 2
LEROBOT
DIM OS
CUDA
ZENOH
ETC.

### You need ATC Deploy if

### CI on the hardware you actually ship.

ATC Build is a CI runner backed by our hosted specialized embedded compute infrastructure. Your continuous integration executes on the same platform you use in production, so you can evaluate hardware accelerators, timing, and system performance long before code reaches a robot.

#### Get started with a single line

No capex, no racks of devkits to build and maintain. Point your pipeline at ATC Build and your first job runs on real Jetson hardware in minutes.

#### Practice
like you play

Measure and optimize performance in situ: on the same silicon, accelerators and clock speeds your robots run in production.

#### Avoid target-hardware bugs

No emulation, no "worked on my machine" surprises. Find out what broke the build before it makes it to a real robot.

#### Run CI on the hardware you actually ship

NVIDIA Jetson in the cloud: Orin Nano, NX, AGX, and Thor. Need something else? Reach out about specialty x86, Raspberry Pi, Rockchip, and more.

#### Plugs straight into your CI

Works as a runner for GitHub Actions or GitLab CI. Keep your workflows, swap the machine underneath.

#### No emulation

Use all the hardware, including CUDA, NVENC, DLA, and specialty accelerators, to make sure your software really works.

#### The fastest way to run CI

Cached artifacts and Docker builds keep pipelines short, so devs and test techs stop waiting on pushes.

#### Fast feedback when things break

See what’s going wrong in your pipeline, with continuous performance profiling in the cloud, plus hooks and examples to make it easy.

#### Works with or without ATC Deploy

ATC Build runs with ATC Deploy or entirely on its own.

### Ship faster than you thought possible

Deploying a single line change in a 1-layer docker image over a slow link is 10x faster with ATC Deploy

STATS

ATC Deploy finally lets you ship software as fast as your agents can write it.

commit → release: one path
rollback: one action
fleet state: one view

#### Updating robots on intermittent connections

SEGMENT · DEPLOYED ROBOTICS
ENVIRONMENT · OUTDOOR / REMOTE

CHALLENGE
Fielded robots are not known for perfect connectivity. Flaky LTE, marginal warehouse WiFi, Starlink under tree canopy, that one customer with the robot parking in a dead zone. You need your robots to stay up to date, but it’s rare to make it through a 30GB+ install uninterrupted.

INFRASTRUCTURE OUTCOME
Opportunistic, resumable software download picks up where it left off after an interruption. Byte-level delta transfers with compression make the most of your LTE budget. Custom hooks allow you to define when and how your robot pulls installs, such that download isn’t competing with teleoperation or high-priority traffic. 

Stop asking your customers to bring the robots to an area with good networking while your support team forces an update.

#### Configuration, calibration and other artifacts deployed where you need them

SEGMENT · INDUSTRIAL ROBOTICS
ENVIRONMENT · MANUFACTURING

CHALLENGE
Robot-specific files like calibrations and customer or region-specific configurations and credentials become difficult and error prone to manage manually as fleets scale.

INFRASTRUCTURE OUTCOME
ATC Deploy Channels allow you to manage and target artifacts to specific robots, fleet segments, software versions, and any filterable criteria. Deploy artifacts right alongside your software with clear observability, audit trail and triage.

#### Rapid Field Testing

SEGMENT · ROBOTICS
ENVIRONMENT · IN-SITU

CHALLENGE
Test technicians, often forward-deployed in challenging environments, waste time manually building, downloading and switching between software versions in the field.

INFRASTRUCTURE OUTCOME
ATC Deploy makes it easy to queue multiple software versions on your robot and cycle through them on-demand, improving test productivity and letting your team validate more builds faster.

#### Tracing what ran where, and when

SEGMENT · AUTONOMOUS VEHICLES
ENVIRONMENT · ON ROAD

CHALLENGE
Teams need to audit which software version ran on a vehicle during any incident, and need multiple approvals and sign-offs before a version reaches a deployed vehicle.

INFRASTRUCTURE OUTCOME
A complete deployment history per device, queryable by version, time, and environment. Approval chains and role-based signoff workflows enable software tagging, so that prototype software never runs on a deployed vehicle.

### Common questions

Don’t see your question answered here? Join the waitlist and reach out to us.

---
## Images

![A Tempo Works robot grinding a concrete floor on a job site](images/01_tempo-bot_2767884fca0a.webp)
![A terminal running atc ota push with --hook-output=always, showing captured hook logs, an 18-layer download and the push completing at 99% delta](images/02_ota-push-term_c2599af065b6.webp)
![Lineup of field robots: agricultural rover, humanoid, delivery robot, robotic arm, drone, and flatbed UGV](images/03_robot-lineup_a14fdfec52fd.webp)
![A Burro robot mowing a grass field during a field test](images/04_burro-mower_136873bdab71.webp)
![A Gather AI drone flying an inventory scan between warehouse racking](images/05_gather-drone_2fdc804f0f3f.webp)
![An engineer at a desk, a terminal running on the monitor and a single-board computer wired up beside the laptop](images/06_eng-desk_369be0481797.webp)
![A Burro robot at work in an industrial setting, the kind of environment fielded robots operate in](images/07_burro-bw-crop_63a7dd370369.webp)
![The ATC Deploy console listing calibration deliveries in a channel, each targeted at a single device serial number](images/08_deploy-calibration_a37787442695.webp)

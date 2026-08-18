# Agency Tool Company — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** Denver, CO | **Category:** Robotics Infrastructure / DevOps / OTA Deployment
**Team:** 3 founders | **Founded:** 2026 | **Website:** https://agencytool.com
**Data Confidence:** High — website fully crawled including company story, product details, and blog; founders have deep domain credibility from Scythe Robotics

---

## Industry Reality and Underlying Pain

Every robotics company eventually learns the same hard lesson: building the robot is only half the job. The other half is keeping it updated, monitored, and debugged in the field — and that operational layer is where robotics companies quietly lose months of engineering time and hundreds of thousands of dollars.

Software deployment to field robots is structurally different from deploying software to cloud servers or mobile apps. Cloud infrastructure assumes always-connected, identical, disposable machines. Field robots break every one of those assumptions: they have intermittent connectivity (LTE in agricultural fields, construction sites, warehouses, and logistics corridors), they run specialized hardware platforms (Nvidia Jetson, Raspberry Pi, custom embedded systems), they carry large software stacks (ROS 2, CUDA, sensor drivers, ML models), and each unit may have a slightly different hardware configuration. A Docker pull that takes 60 seconds on a data center connection takes 45 minutes over LTE — and fails and restarts from zero if the connection drops.

The real cost is not just the slow download speed. It is the operational coordination required around a bad deployment system: engineers staying up until 2 AM during rollouts, field managers calling customers to move robots to areas with better connectivity, rollout windows being scheduled weeks in advance because failed transfers cannot be retried without restarting completely, and software fixes languishing because deploying them is more work than building them. Every robotics company rebuilds some version of this deployment infrastructure from scratch — drawing on web deployment tools, cloud IoT platforms, and custom scripts that sort of work but require one person to fully understand and maintain.

The CI/CD problem is equally severe. Standard cloud CI runners cannot evaluate how software actually performs on an Nvidia Jetson or a Raspberry Pi with specific GPIO configurations. Teams either skip hardware-in-the-loop testing (and discover hardware-specific bugs only when code reaches field robots) or maintain expensive on-premise CI infrastructure that requires dedicated hardware labs.

## Why This Problem Deserves a Company Now

The robotics industry is scaling rapidly. Tesla Optimus, Figure, Amazon warehouse automation, agricultural robotics, construction robotics, and logistics automation are all moving from prototype to fleet deployment simultaneously. This means the long tail of robotics companies — not just the well-funded frontier players, but the hundreds of specialized robotics companies deploying 50-500 robots in specific verticals — are all hitting the deployment bottleneck at the same time.

The founding team's insight is that this infrastructure is what every robotics company keeps rebuilding because no good robotics-native solution exists. The alternative tools — AWS IoT Greengrass, Balena, Azure IoT Edge — were designed for IoT sensors and web services, not for large software stacks on compute-intensive robotics hardware. They do not understand ROS 2, they do not handle delta updates efficiently for multi-gigabyte containers, and they do not solve the hardware CI problem.

## What Customers Did Before

Agency Tool Company's founders built Scythe Robotics, an autonomous commercial mowing company that deployed hundreds of robots across the US over eight years. Their deployment system was a homegrown tool that Jack Morrison built for the first few robots. As the fleet grew, it became an ordeal — a living example of the problem the company is now solving. Other robotics companies have the same experience: they built internal deployment tools that consumed engineering time, became single points of failure when the person who built them left, and created coordination costs that slowed shipping velocity.

The standard alternative before Agency Tool Company was either building your own deployment pipeline (which every team eventually does, poorly) or adopting general-purpose IoT platforms and working around their robotics-incompatible assumptions. Neither is adequate for a robotics fleet at commercial scale.

## Product Mechanics

Agency Tool Company ships two products. ATC Deploy is an OTA (over-the-air) update system for field robots. It uses smart delta updates and compression to send only the bytes that changed since the last update — not the full container or image. The result is 20x faster than a Docker pull for large software updates, with the ability to resume transfers when connectivity drops rather than restarting from zero. Installation is a single command run on a robot. ATC Deploy works with ROS 2, LeRobot, CUDA, Zenoh, and other robotics frameworks out of the box. The homepage confirms the product is live with three launch partners across agricultural, construction, and logistics robotics.

ATC Build is a CI service backed by Agency Tool Company's hosted embedded compute infrastructure. It allows teams to run continuous integration tests on actual production hardware (Nvidia Jetson, Raspberry Pi, and other embedded platforms) rather than on cloud VMs that cannot replicate hardware-specific behavior. The single-line installation mirrors the Deploy product — low friction to start, meaningful value from first use.

## Key Wedge and Differentiation

The founding team's eight years operating Scythe Robotics — deploying hundreds of robots in the field — gives Agency Tool Company a domain specificity that no general-purpose IoT or DevOps company can match. They built ATC Deploy because they needed it and could not find it. The pain is first-hand, the technical understanding of the failure modes is real, and the product reflects decisions made by people who have felt the 2 AM rollout failures personally.

The delta-update architecture is the technical core. A 10 GB container update that takes 45 minutes as a full Docker pull takes minutes with delta compression. For robots in agricultural fields or warehouse corridors where LTE bandwidth is precious and connection reliability is poor, this is not a marginal improvement — it changes whether deployments are operationally feasible.

## Customer Profile

Agency Tool Company's customers are robotics companies deploying fleets of field robots across agricultural, construction, logistics, and service verticals. The buyer is an engineering leader or CTO at a robotics company with 10-500 deployed robots who is experiencing the deployment bottleneck firsthand. The user is the DevOps or embedded systems engineer responsible for fleet management. The decision is straightforward: the cost of not having ATC Deploy is measured in engineering hours wasted on deployment coordination and delayed software releases.

## Business Model and Pricing

Pricing is not publicly listed — the website directs interested parties to contact the team. Based on the robotics DevOps market, the most likely model is a SaaS subscription based on fleet size (robots per month) plus a per-gigabyte data transfer charge. ATC Build would be priced separately, likely per compute-minute on hosted hardware. Both products are designed for recurring revenue with usage scaling alongside fleet growth.

## Competitive Landscape

No robotics-native competitor has clearly solved this problem at scale. Balena offers fleet management for IoT devices but is not optimized for the large software stacks and specialized hardware of robotics. AWS IoT Greengrass and Azure IoT Edge address connectivity and device management but not the delta-update problem for large containers. Eclipse Milo and Zenoh provide communication infrastructure but not deployment. The absence of a strong competitor reflects how recently the field deployment problem has become acute — it only becomes painful at fleet scale, which most robotics companies are just now reaching.

## Expansion Path

The logical next step after deployment and CI is full fleet observability: monitoring, diagnostics, and remote debugging for field robots. A robotics team that has solved deployment and CI still needs to understand what is happening on each robot in the field — sensor health, system performance, error logs, model confidence scores. Agency Tool Company's installed base (all robots running ATC Deploy) is the natural foundation for a fleet observability product, following the pattern of established DevOps companies that began with deployment and expanded into monitoring.

## What Is Missing from Public Data

Pricing not publicly listed. The three launch partners are not named. Revenue and funding details not disclosed beyond YC. The scale of Scythe Robotics' fleet (referenced as "hundreds of autonomous mowers") provides context for the founding team's experience but the current Agency Tool Company customer count and fleet size are not public.

## Founder Interview Questions

1. The three launch partners span agricultural, construction, and logistics robotics. What have you learned about how deployment challenges differ across these verticals — same core problem, or meaningfully different constraints?
2. The delta-update claim is 20x faster than a Docker pull. What is the actual compression ratio and transfer time for a typical 5 GB ROS 2 container update over an LTE connection with 50% packet loss?
3. How does ATC Deploy handle rollbacks? If a bad update reaches a remote field robot and causes a malfunction, what is the process for reverting to the previous version?
4. ATC Build provides CI on actual embedded hardware. How do you manage the hardware inventory — do you maintain a fixed pool of Jetson and Pi units, or do you scale hardware capacity dynamically?
5. You are an S26 company. How quickly are you seeing enterprise robotics companies (with 100+ robot fleets) evaluate and adopt the product versus smaller startups?
6. Scythe Robotics eventually had hundreds of autonomous mowers across the US. What was the specific moment when your homegrown deployment tool became unsustainable, and what does that threshold look like for a typical Agency Tool Company customer?
7. What is your GTM strategy — are you selling directly to robotics engineering teams, going through robotics system integrators, or targeting the major robotics platforms (ROS ecosystem, Nvidia Isaac) as distribution partners?
8. Data security and IP protection are significant concerns for robotics companies deploying in competitive commercial environments. How does ATC Deploy handle encryption and access control for software artifacts in transit and at rest?
9. How do you think about the competitive dynamic if a large cloud provider (AWS, Google, Azure) decides to build a robotics-native deployment product? Is the moat the robotics domain expertise, the installed fleet base, or the technical architecture?
10. The Scythe Robotics exit gave you capital and credibility. What specifically does that founder pedigree open for you in terms of customer trust and investor conversations that a typical seed-stage team would not have?

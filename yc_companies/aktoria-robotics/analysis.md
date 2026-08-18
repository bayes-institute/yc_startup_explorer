# Aktoria Robotics — VC Analyst Investment Memo

**YC Batch:** S26 | **Location:** San Francisco, CA | **Category:** Robotics / Enterprise Software / Teleoperation
**Team:** 2 (Shreenabh Agrawal & Jaskaran Singh Walia, Co-founders) | **Founded:** 2026 | **Website:** https://aktoria.com
**Data Confidence:** Low — Website is minimal (three product categories with no detailed descriptions); analysis relies primarily on YC profile data, YC launch post title, and founder backgrounds.

---

## Industry Reality and Underlying Pain

The most significant bottleneck in the commercial robotics industry is not hardware capability — modern robots can perform a remarkable range of physical tasks — but deployment reliability. A robot placed in a novel environment, presented with an edge case it was not trained on, or encountering unexpected obstacles will fail in ways that range from minor inefficiency (stopping and waiting for human intervention) to catastrophic (damaging product, equipment, or people). The current state of autonomy for commercial robots, despite years of investment, still requires human intervention far more frequently than industrial operators would tolerate for continuous operations.

Teleoperation — having a human remotely control a robot in real time — is the established solution for situations requiring human-level judgment that autonomous systems cannot yet provide. But traditional teleoperation is expensive, requires specialized operators who are physically present or connected with low-latency links, and does not scale easily across multiple robots or geographies. A warehouse operator with 50 robots faces a dilemma when one robot encounters an edge case: dispatch a floor worker to manually intervene (expensive, slow, pulls labor from other tasks), wait for the robot to resolve it autonomously (often impossible), or maintain a standing team of teleoperation specialists (prohibitively expensive).

The "Human as API for robots" positioning reflects a specific architectural insight: rather than treating teleoperation as an emergency intervention requiring specialized staff, Aktoria is building teleoperation as an on-demand service layer — standardized interfaces that allow any qualified operator anywhere in the world to step in and control any robot in the Aktoria network when autonomous systems encounter their limits.

## Why This Problem Deserves a Company Now

Several conditions have converged to make this moment right. The physical robotics hardware market has scaled significantly: humanoid robots from Figure, Apptronik, and 1X; warehouse robots from Boston Dynamics, Locus Robotics, and Berkshire Grey; agricultural robots from Carbon Robotics and FarmWise — all represent deployed or near-deployed systems that will encounter edge cases requiring human intervention. The sheer number of robots being deployed commercially creates the volume necessary for a teleoperation-as-a-service business to build a viable operator network.

The geographic arbitrage opportunity has also emerged: high-bandwidth internet connectivity in emerging markets (India, Philippines, Eastern Europe) creates the possibility of skilled robot operators working remotely at a fraction of the cost of operators in the markets where robots are deployed. The YC launch post title — "Aktoria Robotics is the teleoperation layer to speed up robot deployments" — emphasizes speed of deployment as the customer value, suggesting that early robot deployments are delayed or abandoned because customers cannot solve the edge-case intervention problem at acceptable cost.

The CMU robotics graduate and Microsoft/MIT/Cambridge/NUS researcher background of the two founders provides the technical credibility to build robust teleoperation software, while the India/IISc Bangalore connection suggests potential early operator network development in South Asia.

## What Customers Did Before

Before solutions like Aktoria, robot deployers solved the intervention problem through several imperfect approaches. Some maintained in-house teleoperation teams with dedicated staff who monitored robot feeds and intervened when needed — expensive and difficult to scale across shifts and geographies. Others accepted higher rates of robot failure and stoppage as a cost of autonomous-only deployment, building in buffer capacity and accepting lower throughput. Established teleoperation software companies like Formant, Freedom Robotics (acquired by Symbotic), and Tangram Vision provided robot monitoring and control infrastructure, but these are platforms requiring significant integration work rather than on-demand operator services.

## Product Mechanics

The Aktoria website organizes its offering into three categories: Teleop Software, Operators, and Training Data. This three-part structure is revealing. The Teleop Software provides the technical interface layer — standardized teleoperation controls that work across different robot platforms, allowing a single operator to control robots from different manufacturers without retraining. The Operators component appears to be a staffed teleoperation service — a network of trained human operators who can be dispatched on demand to control any robot in the Aktoria ecosystem. The Training Data component suggests that teleoperation sessions generate high-quality human demonstration data that can be used to train autonomous robot policies — creating a data flywheel where each human intervention makes future autonomous performance better.

This three-layer model is architecturally sophisticated. The software provides the platform, the operators provide the immediate value (solving the edge case problem today), and the training data provides the long-term moat (teaching robots to handle edge cases autonomously using data from human demonstrations). If this model works, Aktoria's teleoperation business would naturally decrease as each robot system becomes more capable, but the training data business would grow as the data library expands — a potentially sustainable business model that does not depend on autonomous failure rates remaining high forever.

## Key Wedge and Differentiation

The key wedge is the combination of standardized cross-platform teleoperation software with an on-demand operator network. Most teleoperation software is platform-specific (designed for one robot manufacturer) and requires customers to staff their own operators. Aktoria's platform-agnostic approach and staffed operator network create a much lower barrier to deployment: a robot company can plug into Aktoria and immediately have access to both the software and the human operators necessary to maintain service quality during the autonomous capability gap.

The training data angle is a potentially powerful flywheel: Aktoria's operator network generates proprietary demonstration data across diverse robot platforms and edge case scenarios. If this data is sufficiently high-quality and diverse, it becomes a defensible asset that robot manufacturers and autonomy developers would pay for, creating a second revenue stream orthogonal to the teleoperation service.

The India Prime Minister Awardee recognition for co-founder Shreenabh Agrawal and the extensive academic research background of co-founder Jaskaran Singh Walia (Microsoft, MIT, CMU, Cambridge, NUS) suggest a team with both the technical depth to build the software layer and the potential network for early operator recruitment from academic and engineering communities in India.

## Customer Profile

The primary customers for Aktoria's teleoperation service are robot manufacturers and robot deployers. Robot manufacturers (companies like Figure, Apptronik, 1X, Boston Dynamics) need teleoperation capability as a component of their robot systems — either to provide to their customers directly or to use in-house for training data generation. Robot deployers (warehouses, manufacturing facilities, agricultural operators) need on-demand intervention capability to maintain operational SLAs. The buyer in both cases is an engineering or operations leader responsible for robot deployment success, not a software buyer making a SaaS purchasing decision. This is an enterprise and B2B technical sale with long cycles and high switching costs once integrated into a robot deployment.

## Business Model and Pricing

No pricing is publicly disclosed. The business model likely has multiple components (inference): a software licensing fee for the Teleop Software platform, a time-based fee for operator services (pay-per-hour or subscription for committed operator availability), and potentially a data licensing fee for training data generated by operator sessions. Given the enterprise nature of the customer and the operational criticality of the service, pricing is likely negotiated rather than listed publicly. Annual contract values for an enterprise robot deployment could range from $50,000 to $500,000+ depending on the number of robots, frequency of intervention, and geographic complexity (inferred).

## Competitive Landscape

The teleoperation and robot monitoring space includes several established players. Formant provides robot operations software with teleoperation capabilities and remote monitoring, serving multiple robot platforms. Reach Robotics and Phantom Auto have worked in teleoperation for autonomous vehicles. Sanctuary AI and 1X Technologies operate their own teleoperation networks to support their proprietary humanoid robots but are not platform-agnostic. The specific gap Aktoria targets — a platform-agnostic teleoperation service with a staffed operator network and training data generation — does not have a clear direct competitor that offers all three components. The risk is that robot manufacturers (Figure, Boston Dynamics, Apptronik) build their own teleoperation infrastructure rather than using a third-party service.

## Expansion Path

The expansion path follows the robot industry's development trajectory. As more robots are deployed commercially, the volume of edge cases requiring intervention grows, creating demand for more operators and a more diverse software platform. The training data business grows with each additional operator session, creating a proprietary dataset that becomes more valuable as autonomous driving and manipulation capabilities develop. Geographic expansion of the operator network from initial markets to lower-cost labor markets increases margin while maintaining service quality. A potential hardware integration — purpose-built teleoperation workstations for operators — could create an additional product revenue stream.

## What Is Missing from Public Data

The company is in the Summer 2026 batch and is extremely early stage. No customers, revenue, or deployment metrics are available. The specific technical approach to cross-platform robot compatibility — how Aktoria's software interfaces with robots from different manufacturers, each with proprietary control systems — is not detailed. Whether operator sessions are truly real-time teleoperation or some form of shared autonomy (human provides high-level guidance, robot handles low-level execution) is not clear. The operator training program and quality control for the operator network are not described. The data licensing business model and whether robot manufacturers would be willing to use third-party training data from operator sessions are significant open questions.

## Founder Interview Questions

1. Which robot platforms does Aktoria currently support, and how did you solve the cross-platform compatibility challenge given that each robot manufacturer has proprietary control interfaces?

2. The "Operators" category implies a staffed network of human operators. How many trained operators are in the network currently, how were they recruited and trained, and what geographies are they based in?

3. The training data business model is potentially the most valuable long-term component. Have you had conversations with robot manufacturers about purchasing operator-generated demonstration data, and what is their receptivity?

4. What is the latency of the teleoperation connection, and how do you handle the safety risks of delayed control response when operating in physical environments with humans present?

5. Robot manufacturers like Figure and 1X have their own internal teleoperation teams for training data generation. Why would they use Aktoria rather than building their own operator network?

6. What are the first two or three customers in your pipeline, and what is the specific robot deployment scenario they need Aktoria for?

7. The YC launch mentions "speeding up robot deployments" — does this mean Aktoria is used during the deployment ramp-up phase until autonomy improves, or as an ongoing service for perpetual edge case coverage?

8. How do you handle the liability and insurance questions when a human operator (potentially in India) remotely controls a robot that then causes physical damage in a US warehouse?

9. What is your operator quality control process — how do you ensure operators maintain service quality, and what is the consequence of a poor operator intervention?

10. The training data flywheel logic implies Aktoria's teleoperation business would eventually make itself unnecessary as robots become more autonomous. How do you think about the long-term business model evolution as autonomy capabilities improve?

# 5 Lessons for Building Robotics Products Customers Come Back To with Nick Akiona, Principal Engineer + Architect at Aescape

**URL:** https://www.mirurobotics.com/blog/5-lessons-for-building-robotics-products-customers-come-back-to-with-nick-akiona-principal-engineer-architect-at-aescape
**Description:** We distilled Nick's five most important lessons from building robotic massages that people love.

---

## 5 Lessons for Building Robotics Products Customers Come Back To with Nick Akiona, Principal Engineer + Architect at Aescape

#### 1) Retention is the most important metric

If you walk into an office of your average robotic team and look at their dashboard, their 1A metric is robot deployments. Nick and Aescape are different - their north star is whether people come back.

They track 30-day and 60-day return rates across cohorts. When they decide where to allocate resources on the roadmap, they are always considering how their work affects churn.

Our metric is actually different. It's looking at retention across cohorts... mentally I'm always thinking about minimizing that churn.

When Aescape first launched, its massage experience only covered the upper back to the glutes. It didn’t cover hamstrings or calves. Users complained about what they felt was an incomplete experience. At the same time, they had a list of known experience degradations they could fix. They could have spent months driving those failure modes to zero. Instead, they shipped the hamstring and calf features.

The new features produced measurable jumps in member retention. It turned out that the body coverage gaps were a bigger reason people didn’t come back than the occasional pauses during a session.

We could spend an infinite amount of time driving that all the way to zero, or we could spend time adding in the features that took us to the hamstrings and the calves.

#### 2) Spec your hardware one generation at a time

When designing the hardware platform for your robot, there’s a natural inclination to make it do everything. The team is brimming with ideas for what their robot can do. Nick believes this is an instinct that can trap the team by bloating the BOM and increasing supply chain complexity.

Nick’s approach is to plan the features that will be the highest priority over the next two years, and work backward to the hardware platform that supports that set.

Look at the ones [features] that you think are going to be the highest priority over the next two years, and then try to build the hardware platform that supports that feature set. Not necessarily every feature that you want in the future, because you should plan to go through multiple generations of hardware.

Nick plans on a three to five-year hardware lifespan per revision. The exact length of each generation varies between companies. Gaming consoles (PlayStation 4 → 5) take up to 7 years, whereas computing chips (NVIDIA Blackwell → Hopper) release every 2 years.

Aescape learned this the hard way. Early on, they chose Ethercat over Modbus for their linear rail. Ethercat supports richer motion control, but the features it enables are only being built now, a year and a half into market.

We built in some functionality into the linear rail, went with Ethercat versus a simpler architecture like Modbus. The features that Ethercat supported, we are just building now, even though we've been in market for a year and a half. Did we need to spend the time to go the Ethercat route up front? In hindsight, probably not.

#### 3) Trust is all about design

For a consumer to lie facedown on an Aescape massage table with two robot arms looming above them, they need to feel safe and comfortable. Nothing else matters unless they can deliver this feeling to their customer.

That trust is earned with the customer, and it starts with a thoughtful design across the entire gamut of the product experience.

Start with the arms. When a member walks into the room, the arms are always in compliant mode. You can push them around, feel their weight, and get a sense of what they'll do.

The first thing is we always leave the arms in a compliant mode. So when you walk in, you can kind of push them around and move them. And there's a bit of just feeling what to expect from that.

Once the experience starts, the focus is on making the system feel approachable and comfortable. The arms mount low, next to the sides of the table, leaving the space feeling open rather than enclosed. When they press on your back, they respond to your breathing.

The tablet interface also provides users with more visibility into their experience, which provides a sense of control. The UI always shows live markers of where both touch points are on your body. It’s a simple touch, but Nick describes it as a way of communicating that the system understands what it's doing, which makes you feel more comfortable even if you never consciously think about it.

#### 4) The product is much more than the robot

As an industry, we spend a ton of time thinking about physical AI, actuators, and all the hardware and software components that make up a robot. These are important, but in reality, that’s only a fraction of our users’ experience. For Aescape, the product surface area extends in many directions:

Our experience extends far beyond just in the [massage] room. We have the member app and the website to drive bookings. We have features we're building after the massage, helping to show the outcomes. What did you like? What did you respond to? How does that compare? Start to build in those incentive mechanisms, show streaks. And we also have a partner-facing app, call it Concierge, that they use to help manage operations.

Each one of these surfaces requires the same obsession with craft and detail that goes into the robot itself.

Aescape's apparel is a good example of what this looks like in practice. They require members to wear compression leggings and a jersey during their session. Most massages are done semi-naked. Aescape

They created custom compression leggings and a jersey for their members to wear during sessions. This was a supply-chain nightmare, and increased operational complexity for their spa locations. But because they cared so much about making the experience fantastic, they knew it was the right decision.

The apparel gives Aescape a consistent friction profile across every member, every session. It’s also another opportunity to establish trust. You don’t need to lie naked as you would with other massages. And because members stay clothed, there's no shower needed afterward.

#### 5) You can't forecast unit economics until you ship

In Nick’s experience building and shipping robots, no amount of spreadsheets and assumptions can accurately predict unit economics before shipping out the first unit. To Nick, though, this isn’t an existential crisis in the early deployments.

Early on, cost is secondary to value. If the platform can't deliver the value, the cost is moot. You have to find the model where people are willing to pay first, then work backward on cost.

If your platform can't deliver the value, the cost is moot. You need to find the model in which people are willing to pay for, and then really hone in the unit economics on cost.

In practice, this can mean selling below the cost of goods to quantify your value in the market.

In some cases, you have to sell the systems cheaper than what it costs you to build, knowing you can bring down the price over time, so that you can find the actual data points that say product-market fit is this product at this price to this consumer with this operations workflow.

Once Aescape had real market data, cost optimization became tractable. They could review every line item on their BOM and map it to the features that provided value to their customers. From there, they began to eliminate the components they felt were bloated:

### TABLE OF CONTENTS

1) Retention is the most important metric
2) Spec your hardware one generation at a time
3) Trust is all about design
4) The product is much more than the robot
5) You can't forecast unit economics until you ship

### Subscribe to our blog

Get the latest posts and product updates delivered to your inbox.

### See Miru in action

Book a personalized demo to see how your team can deploy better!

---
## Images

![Miru](images/08_logo-DJXmLm5y.svg)

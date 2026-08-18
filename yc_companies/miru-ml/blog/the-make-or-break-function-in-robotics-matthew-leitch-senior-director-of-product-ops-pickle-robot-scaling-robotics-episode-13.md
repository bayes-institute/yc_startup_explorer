# The Make-or-Break Function in Robotics | Matthew Leitch: Senior Director of Product Ops @ Pickle Robot | Scaling Robotics Episode 13

**URL:** https://www.mirurobotics.com/blog/the-make-or-break-function-in-robotics-matthew-leitch-senior-director-of-product-ops-pickle-robot-scaling-robotics-episode-13
**Description:** Scaling Robotics is an interview series with robotics leaders who have already scaled, so others can avoid the same mistakes and scale faster.

---

## The Make-or-Break Function in Robotics | Matthew Leitch: Senior Director of Product Ops @ Pickle Robot | Scaling Robotics Episode 13

### This Episode

In Episode 13, we're joined by one of the most experienced operators in Physical AI for logistics, Matt Leitch, Director of Product Operations at Pickle Robot.

Pickle builds green robots that reach into shipping containers and pull boxes off the stack and onto a conveyor. Matt's team has gotten a full deployment down to as little as six hours, from the robot hitting the dock to picking its first box.

This job, container unloading, is one of the most grueling jobs in logistics. Warehouse workers endure extreme heat inside containers (well over 100 degrees Fahrenheit), heavy cargo, and high injury rates.

We get into what he focuses on to keep the fleet humming: building product ops muscle, running a Robot Operations Center (ROC) that remotely commands the fleet, designing maintenance-ready hardware, and the change management it takes to make customers actually want the robots. Matt also shares a fun story about how a career that started as a helicopter pilot and "Battle Captain" in the US Military shaped the way he runs operations today.

If you're building or scaling a robotics operations team, or you just want to know what it really takes to run robots in the real world, this one is for you!

### Timestamps

(00:00:00) – Introduction
(00:01:01) – Background and Scale of Deployments
(00:01:55) – What Is Product Operations?
(00:04:12) – Handling Robot Failures and the Robot Operations Center
(00:07:06) – Partnering with Customers and Training
(00:08:39) – Matt's Military Background and Operations Philosophy
(00:10:45) – Building Scalable Processes
(00:11:58) – Lessons from Ocado and Six River Systems
(00:13:42) – Scaling from Startup to Enterprise
(00:15:16) – Designing for Maintenance
(00:18:18) – In-House vs. Third-Party Technicians
(00:20:30) – Preventative Maintenance
(00:22:21) – Operating at Enterprise Scale
(00:23:19) – Customer Perception and Change Management
(00:27:04) – Hiring for Product Operations
(00:28:56) – Key Metrics for Product Operations
(00:30:19) – Why Robotics?
(00:31:35) – Closing and Call to Action

### Transcript

#### 00:00:00 – Introduction

We are back with another episode of Scaling Robotics. This is a series of conversations with leaders at robotics companies who have actually scaled their fleets, and we hope to democratize their hard-earned lessons to benefit the next generation of robotics companies who themselves are scaling. Today, we have an awesome guest, Matt from Pickle Robot. Matt, thanks so much for taking the time to join us.

Do you mind introducing yourself?

Matthew Leitch 00:00:28

Yeah, absolutely. Glad to be here. My name is Matt Leitch. I'm the Director of Product Operations at Pickle Robot Company.

We make green robots that solve some of the hardest logistics challenges, including unloading trailers and containers in warehouses. I've been in this role for a couple of years now. Previously, I've been in product at robotics companies and other sorts of operations roles in robotics over the last seven, eight years.

#### 00:01:01 – Background and Scale of Deployments

Matt has seen it all in robotics and warehouse automation, so super excited to pick his brain here. For folks who aren't familiar with the robotics world and the companies that you've worked with, do you mind giving a bit more context on some of the scale of deployments or customers that you've worked with here at Pickle or in previous lives at other companies?

Matthew Leitch 00:01:19

So most of my background is in warehouse robotics. Currently, that's importers bringing freight in from overseas and unloading shipping containers and trailers that are over-the-road trailers. We're unloading those both in distribution freight and parcel freight, which is really cool to see. And then in the past, I've also been inside the four walls of the warehouse where we're doing each picking, omni-channel fulfillment, that sort of stuff.

So I've gotten a really wide exposure to all sorts of different warehouse automation environments.

#### 00:01:55 – What Is Product Operations?

You have spent and built your career in robotics around product operations. I think this is a concept that for most companies who haven't scaled their fleets and have consistent uptime and operations, they're not quite familiar with. I'd love to hear a bit more about what that actually means, what that word product operations means, and what you think makes a good product operations team in robotics.

Matthew Leitch 00:02:22

Yeah. So the way that we define product operations is everything that's required to complete the value chain after the sale. Once the ink is dried on the contract, my team takes care of everything that's required to deliver that value to the customer. So that's deployment, support, maintenance, training, customer success, and a whole lot more because we're really crucial in giving feedback from the field to our product and engineering teams.

And so that product operations team is really in the trenches, helping to bring the customer along in a journey that makes them want to continue to buy and creates champions out of our customers.

#### 00:04:12 – Handling Robot Failures and the Robot Operations Center

So you talked about deployment and then you talked about support. Let's say we have a robot that's deployed at a customer site and it goes down. How would you think about the framework of how we respond to that, what we actually do, and then how we resolve it in the end?

Matthew Leitch 00:04:28

Yeah. So all of our robots are continuously monitored at our robot operations center, which is staffed continuously. The failure could come in through a series of different sources, which is either the robot sends us a signal, a customer files a ticket, or calls the robot operations center. One of the things that we've made a lot of efforts to do is to upskill that robot operations center so they can handle almost any issue that comes across their desk.

So from the simple things where the customer just has a question to a more serious failure in the hardware, the robot operations center really stands equipped to handle that and either make a determination, is this hardware, software? Do we need to dispatch somebody to go do maintenance? Those things are baked into the process that we've got.

For us, we're measured on mean time to resolve and mean time to respond. Most of our issues are handled very quickly. And that's part of the commitment that we make to our customers that we're going to be there for them and be a partner in their success.

#### 00:07:06 – Partnering with Customers and Training

When it comes to giving feedback and also conveying value, you talked about how that's kind of the job of product operations, to convey the value of the robot to the customers, how are you making sure that you can translate between all those different folks? And have really clear signal when it comes to reporting from that first line of seeing what the robots are actually doing?

Matthew Leitch 00:07:30

Yeah, I think this is where partnering with your customer is really key. In a lot of instances, this robot is one of the first pieces of automation and almost certainly the most advanced piece of automation that's in the warehouse. And so doing the education early in the deployment and doing training with not only the end user but the shift supervisors who are going to be managing the robots at a higher level is really important.

Because then that'll feed into getting really solid ticket quality. That's a big thing. It's hard to know what's wrong if the ticket just said "robot did bad." But it's a lot easier if we say, here's the specific system that has failed and here's the error message that we got. So partnering with your customer is a really important thing.

And just being able to have a good open channel of communication, I'll get calls, our robot operations center will get calls. For us, that's really critical.

#### 00:08:39 – Matt's Military Background and Operations Philosophy

So really cool to hear on the product operations side what that actually means and what you from your seat as an executive are focused on. We want to turn back time a bit and just hear a bit more about your background and how you got here. I think you have a bit of an unconventional background compared to maybe other folks in robotics, going through the military and that shaping you. Can you tell me about what that experience in the military taught you about your role today and how you approach operations?

Matthew Leitch 00:09:09

Yeah, I'm in robotics because I think it's a really interesting problem set. And warehouse robotics is kind of the best application of that right now. My background, yeah, like you said, I came up in the military. I was a helicopter pilot and troop commander back a long time ago now.

But some of the things that really come out of military experience is the operational planning, that management level. I think that really helps me think about system-level improvements, having good scalable and repeatable processes.

One of my favorite roles in the military was the coolest title I've ever had, which is called Battle Captain. What you're doing is you're sitting in a tactical operations center that has a bunch of screens up there and you're continuously observing all the missions that are going on. You're helping to direct assets and make decisions and even authorize the use of force. That really is kind of not terribly different than what we do in the robot operations center now.

#### 00:10:45 – Building Scalable Processes

I love that. It sounds like Pickle should just start calling you Battle Captain as well. It sounds like for product operations to really be successful, it doesn't matter if you can solve an issue one-off or have delivered one customer outcome. It's about building the foundations and the systems so that you can do that repeatedly, so that you can run this playbook over and over with the next incremental customer, next incremental robot.

Is that kind of how you're thinking about building out those systems and the frame of mind there?

Matthew Leitch 00:11:16

Your processes that work at a dozen robots out in the field do not work when you get into hundreds and thousands of robots. The 1% problem at 12 robots becomes a really big problem at 100 and 200 and 500 robots. And so you've really got to think about what's going to break when the volume of data coming in starts to go exponential. Every time we encounter an issue, I think about, is this something that might break at scale?

And do we need to have a process for it?

#### 00:11:58 – Lessons from Ocado and Six River Systems

Also, for the folks familiar with the warehouse robotics game, you also spent time at Ocado and Six River Systems in the past, and they've scaled their fleets at those two companies respectively. When you're thinking about going to that scale from dozens, hundreds, thousands, whatever it might be, do you have any lessons from each of those companies that you still bring with you today in your operations?

Matthew Leitch 00:12:21

Yeah, from Six River Systems, I really developed a great appreciation for those first-line responders in the robot operations center. It takes a really special person to be empathetic to the customer issues and be able to tackle all the technical issues that you might encounter. I was blessed with really good teams to work with when I was at Six River Systems that were handling customer issues. They were able to identify really good trends and then feed that back into the product development cycle, which was really cool to see.

That was a big lesson that I took away.

At Ocado, it was more of a product-focused role. For me, understanding the workflow when you're developing a new product, understanding the customer workflow before you go and build hardware is also really key. We put a lot of work into, before we even started bolting things together, understanding what were the workflows, what were the problems that our customers were trying to solve, and starting from there, rather than "we have this technical capability, what can we do with it?"

#### 00:13:42 – Scaling from Startup to Enterprise

Being obsessed with the customer and intimately understanding what they're doing is so, so important. Now, today at Pickle, over the past few years that you've been at the company, you've kind of scaled from a company that is still serving one-off deployments to now serving enterprise customers. We talked about some of the biggest customers in the world working with Pickle. What mistakes have you seen other startups make when they start to try to break into serving customers at that scale?

And how at Pickle are you thinking about avoiding those traps that you've seen across industry?

Matthew Leitch 00:14:21

I'll speak pretty broadly here, but hardware is tough. You have expensive hardware that has to fit a pretty strict ROI at the customer site. Understanding your unit economics early so that they work at scale is absolutely critical. It takes a lot to develop hardware from the ground up.

The companies that are doing that right now need to have a really good path to positive unit economics in the future. You have to budget for things like maintenance and support and so many other things that, if you don't build the margin in at the planning stages, it's really hard to claw that back over a five-year product lifecycle or longer.

#### 00:15:16 – Designing for Maintenance

You and I have talked about some of the things that eat away at your margin when you're operating a fleet of robots. I think one of those things that a lot of early-stage founders overlook is maintenance. Actually having to supply spare parts, being able to swap them in, and the man hours that it takes to do that. What does it take to have a really great maintenance function when you're operating a fleet of robots?

Matthew Leitch 00:15:41

Yeah, I think this is a really key point. If you don't design with maintenance in mind, it's going to bite you in the long run. I come from an operational background. I got a picture of what it takes to maintain a fleet of helicopters.

Those are highly optimized over decades to lower maintenance costs and it's still a ton.

There are consumable parts. There are parts that are not meant to break. It really starts at a product and product design level. Before you're bolting anything together, you need to understand, how can I simplify this system?

#### 00:18:18 – In-House vs. Third-Party Technicians

While we're here on this rabbit hole, I have a few more questions. Something I've seen across the industry, there's kind of a bifurcation of teams that staff their own technicians in-house versus relying on third parties, different networks there. Is there any important decision-making criteria when thinking about that trade-off? Or is it a situation where at a certain scale, that's when you switch over?

How do you think about that trade-off between in-house versus third-party technicians?

Matthew Leitch 00:18:49

Yeah, I think it's mostly a question of scale and cost versus the relationship with your customer. And then also, how easy is it to train a third party to do these sorts of maintenance tasks or inspections? If you don't have the documentation, it's a lot harder to do it.

There is always a break-even point and it's also dependent a little bit upon the geographic concentration of your deployments. It's definitely a kind of idiosyncratic decision in terms of it might work here and not there. But there's a lot of great providers out there in the space right now who are maintaining large robot fleets across several different customers. It's definitely an area that you're going to see growth as robotics deployments diffuse throughout all sorts of different warehouse applications.

#### 00:20:30 – Preventative Maintenance

Last thing on maintenance. A lot of what we're talking about, some of it is preventative. The product team is really being thoughtful about what it will take to change over quickly and making sure things are documented and standard. And then we also talked about technicians and operating well on the preventative side.

How do you consider things like estimating useful life and stepping in to say, "Hey customer, we think this thing has done 10,000 cycles. You should be aware of these parts that maybe need to be changed soon." What does the preventative side look like from the operations perspective for maintenance?

Matthew Leitch 00:20:58

Personally, I think preventative maintenance is super critical. There's consumables where you have an expected lifespan and you have to be able to track that across a fleet with pretty good granularity. Cycles are obviously very important. Run times are very important.

It's kind of a balance between those things. You've got robot arms that do hundreds of thousands of cycles without needing any maintenance. But down to the air filter, that's kind of governed by the amount of runtime, the amount of air that's blown through it. Being really clear about what's going to be governed by runtime versus cycles versus calendar days, those are really critical for making sure that your preventative maintenance is aligned with the lifecycle of each component.

#### 00:22:21 – Operating at Enterprise Scale

Zooming out, thinking about what it takes to be ready to operate at an enterprise scale, what are some of the big things that you're thinking about in the future that you want to get right or are generally top of mind?

Matthew Leitch 00:22:36

Yeah, I think for me, it's making deployments as easy for our customers as possible. One of the great things that I see from our team is that we've gotten deployments down to as little as six hours from the time the robot arrives on the dock to the time it starts picking. That's a really quick time to value.

For our normal operations, if we can get the customer up and running in a day and they start to see the value immediately, that not only leads to a good first impression, but usually it means we have a whole gang of people gathered around the robot who are very excited to see what this thing can do.

#### 00:23:19 – Customer Perception and Change Management

Six hours is quite impressive, especially for how big and complicated these machines are. So you talked before about how you want your customers to perceive Pickle, the quality of the product, the quality of the experience. How would you describe what that perception should be, and how that changes how you act and operate?

Matthew Leitch 00:23:44

We do want to be seen as one of the most responsive vendors that any customer has. That starts early on in the sales cycle, coming up with a mutual action plan, investing in the process together. One of the key things for us is the education. Robotics is often pretty new in the warehouse environment.

Some folks have AMRs in the warehouse or some advanced PLC stuff with conveyors, even an ASRS. But you throw a robot arm in the mix and it's a little bit different.

There's an education process that I do think is really critical. Our customers are really coming alongside us to learn this together. Our deployment engineers do a lot of education, they do a lot of training, and those are key things that help bring the customer along in the journey.

#### 00:27:04 – Hiring for Product Operations

Getting to the closing here of this awesome conversation. I'm thinking about two big takeaways for folks who are building out their product operations team. The first one is hiring. You talked about all the different skills that folks need to be successful in robotics product ops.

When you're hiring for your team, what are you actually looking for?

Matthew Leitch 00:27:32

The technical skills are very important. I think that barrier is going to come down over the next years. Products like Miru are making configuration management a lot easier, which really helps me from a standpoint of not having my robot operations center spend as much time on configuration management.

While the technical skills are still very important, it's really about the drive to learn new things, to take on new challenges or projects, to notice a trend and say, "Hey, I need to go solve this. It's important enough that I've got to focus on this for the next little bit."

#### 00:28:56 – Key Metrics for Product Operations

No ivory towers here, we're getting down and dirty. And the second one is metrics. You talked about how fast you can deploy, mean time to resolve. What are the metrics that you live on for your team when it comes to building a great product operations function?

Matthew Leitch 00:29:17

Yeah, there's a ton that we track. Mean time to respond, the number of people we've trained, how quickly we're resolving issues. The real one for me is utilization. The customer's turning on the robot and using it and relying upon it for their planned production.

That's a great sign because that means that we integrated into their processes well, and they want to keep using the robot.

When they keep asking for more and more freight from the robot, that's a good thing. We want to lean into that. Some of the burst pick rates, the highest rates we see throughout the container, a little bit of that is vanity-based. But if our customers are using the product and using it consistently, that is a sign of success.

#### 00:30:19 – Why Robotics?

At the end of the day, customers using product, that's what matters. Everything else, just focus on customers using product and loving that product. Matt, this has been fantastic. So many great insights on product operations and we really appreciate your time.

Before I leave you, one question. Why do you love robotics?

Matthew Leitch 00:30:42

There's a whole lot of reasons. I think for me, it's a frontier industry. This industry is going to change the way we work across many different applications over the next five, ten, fifteen years. The whole warehouse is going to look different in 2030 and 2040.

It's just going to be unrecognizable. The problem is not solved yet and it's a lot of fun to try and solve that problem.

#### 00:31:35 – Closing and Call to Action

It really is. If there's any shout-outs or calls to action that you have, if the audience can help you, feel free.

Matthew Leitch 00:31:42

For us, go to the Pickle Robot LinkedIn page. Give us a look. We're always hiring, so check the jobs page. It's a great place to be.

Like I said, we're solving these frontier issues on the fly in real-world applications. We're deployed in the real world. It's not demos. We're doing production every day.

That is a fun place to be. If you're interested in it, please express some interest there. Would love to review some resumes.

### Extras

Pickle is hiring
Brought to you by Miru, RobotOps Infra for Scaling Teams:

### TABLE OF CONTENTS

This Episode
Timestamps
Transcript
00:00:00 – Introduction
00:01:01 – Background and Scale of Deployments
00:01:55 – What Is Product Operations?
00:04:12 – Handling Robot Failures and the Robot Operations Center
00:07:06 – Partnering with Customers and Training
00:08:39 – Matt's Military Background and Operations Philosophy
00:10:45 – Building Scalable Processes
00:11:58 – Lessons from Ocado and Six River Systems
00:13:42 – Scaling from Startup to Enterprise
00:15:16 – Designing for Maintenance
00:18:18 – In-House vs. Third-Party Technicians
00:20:30 – Preventative Maintenance
00:22:21 – Operating at Enterprise Scale
00:23:19 – Customer Perception and Change Management
00:27:04 – Hiring for Product Operations
00:28:56 – Key Metrics for Product Operations
00:30:19 – Why Robotics?
00:31:35 – Closing and Call to Action
Extras

### Subscribe to our blog

Get the latest posts and product updates delivered to your inbox.

### See Miru in action

Book a personalized demo to see how your team can deploy better!

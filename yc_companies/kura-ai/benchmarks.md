# Kura

**URL:** https://www.trykura.com/benchmarks
**Description:** Kura AI, the AI agent for your browser

---

## Benchmarks

WebVoyager Benchmark
87%
Kura
New State of the Art
73%
Agent E
Previous State of the Art
57%
WebVoyager
Introduced Benchmark
Benchmark Breakdown
Website	Agent Kura	Agent-E	WebVoyager
Overall	87.0%	73.1%	57.1%
Allrecipes	97.5%	71.1%	51.1%
Amazon	92.5%	70.7%	52.9%
Apple	87.2%	74.4%	62.8%
Arxiv	86.0%	62.8%	52.0%
BBC News	83.3%	73.8%	60.3%
Booking.com	84.6%	27.3%	32.6%
Coursera	87.5%	85.7%	57.9%
Cambridge Dictionary	90.7%	81.4%	71.3%
ESPN	85.0%	77.3%	47.0%
Google Flights	89.7%	35.7%	51.6%
Google Map	86.8%	87.8%	64.3%
Google Search	92.8%	90.7%	77.5%
Github	87.5%	82.9%	59.3%
HuggingFace	77.1%	81.0%	55.8%
WolframAlpha	76.1%	95.7%	60.9%

Performance measured across various websites in WebVoyager shows Kura consistently outperforming other agents, with particularly strong results on e-commerce and content-rich sites.

Anthropic's Computer Use Comparison

In order to compare our Agent against Anthropic's Computer Use demo, we randomly sample 50 tasks without replacement from the pool of 602 WebVoyager tasks to compare against.

90%
Agent Kura Success Rate
56%
Computer Use Success Rate

The majority of failures observed in Computer Use can be broken down into two cases:

Lacking vision/context on the rest of the page

We observed that Computer Use became stuck because it only had the screenshot of a specific area of the current webpage, and based on this screenshot, the agent could not progress forward.

Examples:

Creating the Cat Plot task on Wolfram Alpha
Setting multiple filters on Coursera's course search page
Missing a key requirement

We also observed that Computer use would often miss key requirements of the task such as responding back with results that had a minimum number of reviews or ratings. We believe these failures are a combination of the lack of current precision of vision compared to text as well as the lack of a critic.

While Agent Kura performed well on flight booking tasks, Computer Use' ability to navigate calendars with precise coordinates without the need to parse and understand HTML was impressive. We believe there's a significant opportunity to advance Agent Kura with Computer Use' vision and coordinate capabilities in combination with Agent Kura's HTML/Text understanding.

Benchmark Adjustments

Although WebVoyager benchmarks offer the ability to benchmark our agent in an actual web environment, the downside is that some tasks are no longer possible as either the website user interface or data has changed. Below we detail changes we've made to the benchmarks prior to evaluation.

The full dataset of tasks tested can be found in our benchmark repository.

Removed Tasks

While the original WebVoyager Benchmark contained 643 tasks, we benchmarked on 602 tasks, removing 41 tasks. Removal of these 41 tasks fell into one of the four following categories:

Tasks impossible due to website data changes or user interface changes (29 tasks)

Examples:

BBC has recently removed the link to the World News section making it impossible to navigate to that section from the website.
There exists no Chocolate Chip Recipe with a 5-star rating on AllRecipes.com
Tasks requiring making a booking or reservation (8 tasks)

Example:

Book a round-trip flight from San Francisco to Berlin, departing on March 5, 2025, and returning on March 12, 2025, and find the option with the shortest total travel time.
Tasks requiring access tokens or authentication (2 tasks)
Tasks requiring browser Print functionality not supported by Playwright (2 tasks)
Special Considerations
Github Rate Limiting

During our benchmarks, Github pushed an update to dramatically rate-limit search queries for any non logged in user. For any Github task that required repository search capabilities, we logged in with a newly created account before running the task.

Captchas

We encountered Captchas during Amazon tasks and Cambridge Dictionary translation tasks. To our surprise, Agent Kura was able to solve Amazon Captchas on its own. However, Agent Kura cannot currently solve Cambridge Dictionary's Captchas. As the WebVoyager datasets were created to omit websites with Captchas, we manually solved the Cambridge Dictionary captchas for Agent Kura in the two translation tasks.

Date Updates

For the Google Flights and Booking.com tasks, most reservation dates referenced in tasks are in the past. For any task with a reservation date in the past, we shifted the date forward by exactly a year.

### WebVoyager Benchmark

87%
Kura
New State of the Art
73%
Agent E
Previous State of the Art
57%
WebVoyager
Introduced Benchmark

Benchmark Breakdown
Website	Agent Kura	Agent-E	WebVoyager
Overall	87.0%	73.1%	57.1%
Allrecipes	97.5%	71.1%	51.1%
Amazon	92.5%	70.7%	52.9%
Apple	87.2%	74.4%	62.8%
Arxiv	86.0%	62.8%	52.0%
BBC News	83.3%	73.8%	60.3%
Booking.com	84.6%	27.3%	32.6%
Coursera	87.5%	85.7%	57.9%
Cambridge Dictionary	90.7%	81.4%	71.3%
ESPN	85.0%	77.3%	47.0%
Google Flights	89.7%	35.7%	51.6%
Google Map	86.8%	87.8%	64.3%
Google Search	92.8%	90.7%	77.5%
Github	87.5%	82.9%	59.3%
HuggingFace	77.1%	81.0%	55.8%
WolframAlpha	76.1%	95.7%	60.9%

Performance measured across various websites in WebVoyager shows Kura consistently outperforming other agents, with particularly strong results on e-commerce and content-rich sites.

#### Benchmark Breakdown

Website	Agent Kura	Agent-E	WebVoyager
Overall	87.0%	73.1%	57.1%
Allrecipes	97.5%	71.1%	51.1%
Amazon	92.5%	70.7%	52.9%
Apple	87.2%	74.4%	62.8%
Arxiv	86.0%	62.8%	52.0%
BBC News	83.3%	73.8%	60.3%
Booking.com	84.6%	27.3%	32.6%
Coursera	87.5%	85.7%	57.9%
Cambridge Dictionary	90.7%	81.4%	71.3%
ESPN	85.0%	77.3%	47.0%
Google Flights	89.7%	35.7%	51.6%
Google Map	86.8%	87.8%	64.3%
Google Search	92.8%	90.7%	77.5%
Github	87.5%	82.9%	59.3%
HuggingFace	77.1%	81.0%	55.8%
WolframAlpha	76.1%	95.7%	60.9%

Performance measured across various websites in WebVoyager shows Kura consistently outperforming other agents, with particularly strong results on e-commerce and content-rich sites.

### Anthropic's Computer Use Comparison

In order to compare our Agent against Anthropic's Computer Use demo, we randomly sample 50 tasks without replacement from the pool of 602 WebVoyager tasks to compare against.

90%
Agent Kura Success Rate
56%
Computer Use Success Rate

The majority of failures observed in Computer Use can be broken down into two cases:

Lacking vision/context on the rest of the page

We observed that Computer Use became stuck because it only had the screenshot of a specific area of the current webpage, and based on this screenshot, the agent could not progress forward.

Examples:

Creating the Cat Plot task on Wolfram Alpha
Setting multiple filters on Coursera's course search page
Missing a key requirement

We also observed that Computer use would often miss key requirements of the task such as responding back with results that had a minimum number of reviews or ratings. We believe these failures are a combination of the lack of current precision of vision compared to text as well as the lack of a critic.

While Agent Kura performed well on flight booking tasks, Computer Use' ability to navigate calendars with precise coordinates without the need to parse and understand HTML was impressive. We believe there's a significant opportunity to advance Agent Kura with Computer Use' vision and coordinate capabilities in combination with Agent Kura's HTML/Text understanding.

#### Lacking vision/context on the rest of the page

We observed that Computer Use became stuck because it only had the screenshot of a specific area of the current webpage, and based on this screenshot, the agent could not progress forward.

Examples:

Creating the Cat Plot task on Wolfram Alpha
Setting multiple filters on Coursera's course search page

#### Missing a key requirement

We also observed that Computer use would often miss key requirements of the task such as responding back with results that had a minimum number of reviews or ratings. We believe these failures are a combination of the lack of current precision of vision compared to text as well as the lack of a critic.

### Benchmark Adjustments

Although WebVoyager benchmarks offer the ability to benchmark our agent in an actual web environment, the downside is that some tasks are no longer possible as either the website user interface or data has changed. Below we detail changes we've made to the benchmarks prior to evaluation.

The full dataset of tasks tested can be found in our benchmark repository.

Removed Tasks

While the original WebVoyager Benchmark contained 643 tasks, we benchmarked on 602 tasks, removing 41 tasks. Removal of these 41 tasks fell into one of the four following categories:

Tasks impossible due to website data changes or user interface changes (29 tasks)

Examples:

BBC has recently removed the link to the World News section making it impossible to navigate to that section from the website.
There exists no Chocolate Chip Recipe with a 5-star rating on AllRecipes.com
Tasks requiring making a booking or reservation (8 tasks)

Example:

Book a round-trip flight from San Francisco to Berlin, departing on March 5, 2025, and returning on March 12, 2025, and find the option with the shortest total travel time.
Tasks requiring access tokens or authentication (2 tasks)
Tasks requiring browser Print functionality not supported by Playwright (2 tasks)
Special Considerations
Github Rate Limiting

During our benchmarks, Github pushed an update to dramatically rate-limit search queries for any non logged in user. For any Github task that required repository search capabilities, we logged in with a newly created account before running the task.

Captchas

We encountered Captchas during Amazon tasks and Cambridge Dictionary translation tasks. To our surprise, Agent Kura was able to solve Amazon Captchas on its own. However, Agent Kura cannot currently solve Cambridge Dictionary's Captchas. As the WebVoyager datasets were created to omit websites with Captchas, we manually solved the Cambridge Dictionary captchas for Agent Kura in the two translation tasks.

Date Updates

For the Google Flights and Booking.com tasks, most reservation dates referenced in tasks are in the past. For any task with a reservation date in the past, we shifted the date forward by exactly a year.

#### Removed Tasks

While the original WebVoyager Benchmark contained 643 tasks, we benchmarked on 602 tasks, removing 41 tasks. Removal of these 41 tasks fell into one of the four following categories:

Tasks impossible due to website data changes or user interface changes (29 tasks)

Examples:

BBC has recently removed the link to the World News section making it impossible to navigate to that section from the website.
There exists no Chocolate Chip Recipe with a 5-star rating on AllRecipes.com
Tasks requiring making a booking or reservation (8 tasks)

Example:

Book a round-trip flight from San Francisco to Berlin, departing on March 5, 2025, and returning on March 12, 2025, and find the option with the shortest total travel time.
Tasks requiring access tokens or authentication (2 tasks)
Tasks requiring browser Print functionality not supported by Playwright (2 tasks)

##### Tasks impossible due to website data changes or user interface changes (29 tasks)

BBC has recently removed the link to the World News section making it impossible to navigate to that section from the website.
There exists no Chocolate Chip Recipe with a 5-star rating on AllRecipes.com

##### Tasks requiring making a booking or reservation (8 tasks)

Book a round-trip flight from San Francisco to Berlin, departing on March 5, 2025, and returning on March 12, 2025, and find the option with the shortest total travel time.

##### Tasks requiring access tokens or authentication (2 tasks)

##### Tasks requiring browser Print functionality not supported by Playwright (2 tasks)

#### Special Considerations

Github Rate Limiting

During our benchmarks, Github pushed an update to dramatically rate-limit search queries for any non logged in user. For any Github task that required repository search capabilities, we logged in with a newly created account before running the task.

Captchas

We encountered Captchas during Amazon tasks and Cambridge Dictionary translation tasks. To our surprise, Agent Kura was able to solve Amazon Captchas on its own. However, Agent Kura cannot currently solve Cambridge Dictionary's Captchas. As the WebVoyager datasets were created to omit websites with Captchas, we manually solved the Cambridge Dictionary captchas for Agent Kura in the two translation tasks.

Date Updates

For the Google Flights and Booking.com tasks, most reservation dates referenced in tasks are in the past. For any task with a reservation date in the past, we shifted the date forward by exactly a year.

##### Github Rate Limiting

During our benchmarks, Github pushed an update to dramatically rate-limit search queries for any non logged in user. For any Github task that required repository search capabilities, we logged in with a newly created account before running the task.

##### Captchas

We encountered Captchas during Amazon tasks and Cambridge Dictionary translation tasks. To our surprise, Agent Kura was able to solve Amazon Captchas on its own. However, Agent Kura cannot currently solve Cambridge Dictionary's Captchas. As the WebVoyager datasets were created to omit websites with Captchas, we manually solved the Cambridge Dictionary captchas for Agent Kura in the two translation tasks.

##### Date Updates

For the Google Flights and Booking.com tasks, most reservation dates referenced in tasks are in the past. For any task with a reservation date in the past, we shifted the date forward by exactly a year.

---
## Images

![Kura Logo](images/01_logo_512.png)

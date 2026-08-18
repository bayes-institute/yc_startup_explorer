# How item exposed its product agent to ChatGPT and Claude with mcp-use | Manufact Blog

**URL:** https://manufact.com/blog/item-customer-case-study
**Description:** item already had a great internal agent inside their Next.js app. Their customers wanted to use it from their own agents. Here is how item shipped a production MCP server from the same repo, reusing the tools they already had and exposing the agent itself as a tool.

---

### Manufact

## How item exposed its product agent to ChatGPT and Claude with mcp-use

Pietro Zullo·Co-founder·May 28, 2026

### Step one: do not fork the app

item's first instinct was the right one: they did not want to rewrite their logic in a separate service just to speak MCP. Everything already existed in their Next.js codebase: the services, the auth, the tools their agent calls. Standing up a parallel project and porting that logic over would mean maintaining the same thing twice and watching the two copies drift.

The plain MCP path did not fit their setup either. It was not flexible enough for how their app was built, it made authentication harder than it needed to be, and it had no story for the next thing they wanted: an MCP app, with real UI rendered inside the client, once they were ready to ship richer experiences.

What they wanted was one source tree that could ship two things: the Next.js app and an MCP server, sharing the same code. That is exactly the setup we walk through in our Next.js integration guide, and it is the foundation item built on.

### Reuse the tools you already have

item's internal agent runs on AI SDK tools, and the MCP server reuses those exact same tools. There is no second implementation to keep in sync. The tool an external agent calls through MCP is the same tool item's own agent calls internally.

With mcp-use handling the protocol, the team got a production-grade MCP server, with authentication and their existing services intact, in a fraction of the time it would have taken to build one from scratch. Their customers had been asking for an MCP, and instead of a multi-week detour it became a focused piece of work on top of what they already had.

### Expose the agent itself as a tool

item did something here we are seeing more and more from teams with their own agents.

They did not just expose the raw tools. They went hybrid. The MCP server offers two layers:

The underlying tools, so ChatGPT or Claude can act directly on the data when a request is simple.
The item agent itself, exposed as a single MCP tool, so that for anything complex an outside agent can hand the question to item's agent instead of trying to orchestrate the raw tools on its own.

That second layer is the important one. item spent a long time building an agent that knows their domain. Exposing it as a tool means all of that context and judgment travels with it. An external agent does not have to rebuild item's reasoning from primitives; it can just ask item.

For any company that already has an internal agent, this is a clean pattern: reuse your existing tools in an MCP server, and expose your agent as a tool so the full functionality and context you built can be used by agents outside your product.

### One week in production

After about a week live, outside agents are leaning heavily on the item assistant tool rather than driving the raw tools themselves. Given the choice, they prefer to ask the agent.

That is a good outcome for item, because the agent is their value. The worry with exposing your product through MCP is that you give away what makes you valuable. Here the opposite happened. The raw tools are there for customers who want their own agents to act directly. The agent, the part item is proud of, gets called more often once it is behind MCP.

### If you have an internal agent, this is the playbook

item's path is repeatable for any team in the same spot:

Keep one source tree. Run the MCP server from your existing Next.js repo instead of forking your app into a new service. The Next.js integration guide shows how.
Reuse your existing tools. The tools your internal agent already calls are the tools you expose over MCP.
Expose the agent itself as a tool, so outside agents can defer to it for the hard questions and your domain knowledge comes along for the ride.
Let mcp-use handle the protocol and authentication so the work stays on your product, not on plumbing.

If you are building on Next.js and want your product to be reachable from ChatGPT, Claude, and Cursor, start with mcp-use or read the Next.js integration guide.

### Keep reading

How AgentMail handles 100k+ agent tool calls with Manufact

AgentMail runs 100,000+ MCP tool calls a week on Manufact's managed infrastructure, going from paying customer to production server in one week.

Pietro Zullo·Co-founder·July 13, 2026
How PredictLeads Avoided Weeks of MCP Marketplace Review

PredictLeads used Manufact's pre-submission checks to catch missing output schemas and oversized responses before review, avoiding weeks of blind resubmission.

Pranav Gunnam·GTM Lead·July 31, 2026
How Simera turned its global talent database into an agent

Simera spent years building more than a resume database: structured professional data with pre-screened skills, communication scores, and verified hiring alignment. That proprietary intelligence was the moat, but every match still ran through a person. Here is how they turned it into Agent David, one MCP app that serves their customers, their website, and their own operations team.

Pietro Zullo·Co-founder·May 28, 2026
How iAhorro shipped a mortgage simulation app on ChatGPT in 4 days

iAhorro went from an early prototype to a production-ready MCP App on ChatGPT in days, using mcp-use and Manufact Cloud.

Luigi Pederzani·Co-founder·May 29, 2026

#### How AgentMail handles 100k+ agent tool calls with Manufact

AgentMail runs 100,000+ MCP tool calls a week on Manufact's managed infrastructure, going from paying customer to production server in one week.

Pietro Zullo·Co-founder·July 13, 2026

#### How PredictLeads Avoided Weeks of MCP Marketplace Review

PredictLeads used Manufact's pre-submission checks to catch missing output schemas and oversized responses before review, avoiding weeks of blind resubmission.

Pranav Gunnam·GTM Lead·July 31, 2026

#### How Simera turned its global talent database into an agent

Simera spent years building more than a resume database: structured professional data with pre-screened skills, communication scores, and verified hiring alignment. That proprietary intelligence was the moat, but every match still ran through a person. Here is how they turned it into Agent David, one MCP app that serves their customers, their website, and their own operations team.

Pietro Zullo·Co-founder·May 28, 2026

#### How iAhorro shipped a mortgage simulation app on ChatGPT in 4 days

iAhorro went from an early prototype to a production-ready MCP App on ChatGPT in days, using mcp-use and Manufact Cloud.

Luigi Pederzani·Co-founder·May 29, 2026

### Ready to host your MCP on Manufact Cloud?

Connect GitHub once, get a live preview URL on every branch, and promote to production with managed TLS, secrets, and deploy history.

Deploy your first server
Book a demo

### Explore the rest of the platform

Cross-client testing
Run the same checks across ChatGPT, Claude, and more.
Publishing checks
Audit your MCP app against ChatGPT Apps Store and Cloud Connectors requirements.
Cloud Inspector
Trace, replay, and debug MCP traffic in production.
Public chat
Embeddable chat surfaces for your product.
Analytics
Usage, latency, and reliability in one place.
Documentation
Guides, API references, and deployment how-tos.

### Manufact

#### Pages

Docs
Developers
Templates
Manufact pricing
Blog
Careers

#### Platform

MCP Hosting
Cross-client testing
Publishing checks
Submission pack
Cloud Inspector
Public chat
Analytics

#### Products

mcp-use
Vibecode MCP Apps
Inspector

#### Socials

Github
LinkedIn
X
Discord
Product Hunt

#### Legal

Privacy Policy
Terms of Service
Trust Center

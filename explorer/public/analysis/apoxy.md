# Apoxy — VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** Not disclosed | **Category:** Developer Tools / Infrastructure / Networking
**Team:** 2 | **Founded:** 2023 | **Website:** https://apoxy.dev
**Data Confidence:** Medium — website crawled with product positioning and pricing signals, technical documentation available, but no customer count or revenue data

---

## Industry Reality and Underlying Pain

The proliferation of multi-cloud and hybrid infrastructure has created a networking complexity problem that grows superlinearly with architecture scale. A modern engineering team running workloads across AWS, GCP, and Azure — or across Kubernetes clusters and bare metal servers, or across cloud and on-premises environments — must solve a combinatorial explosion of connectivity problems. Each cloud provider has its own networking primitives: VPCs, subnets, security groups, load balancers, NAT gateways. Connecting services across cloud boundaries requires tunnels, VPN configurations, firewall rules, and routing tables that must be maintained across every environment.

The networking layer also carries two other categories of problems: security and programmability. Zero-trust networking requires that every service call be authenticated and authorized, not just services at the network perimeter. Custom business logic at the network edge — rate limiting, request transformation, authentication, data masking — requires either a gateway product (Kong, Envoy, Nginx) configured with complex plugins, or custom middleware code that must be maintained by application teams. Both approaches create friction: gateway configuration is opaque and hard to debug, and custom middleware is expensive to write and maintain correctly.

The engineering cost of plumbing multi-cloud connectivity manually is substantial. Teams spend weeks on network configuration before they can even start deploying their application workloads. On-call engineers debug mysterious connectivity failures between services that worked fine in one cloud but fail in another. Security teams maintain parallel firewall rule sets in each environment that drift over time and create audit surface area.

## Why This Problem Deserves a Company Now

Several structural forces converge in 2023 that make this the right timing for Apoxy. Multi-cloud architectures have moved from a best-practice aspiration to a widespread operational reality — most companies above 100 engineers operate across at least two cloud providers or between cloud and on-premises. Kubernetes has standardized the container runtime layer, but has not standardized the network layer above it, leaving a gap that every team must solve individually.

The AI infrastructure wave is also relevant: AI companies build GPU clusters across cloud providers based on availability, then need to connect those clusters to inference services, data pipelines, and application backends. This creates exactly the kind of multi-cloud connectivity problem that Apoxy is designed to solve. The founding team background is relevant here — Matt Ward (CEO) built YouTube video player and Mux API for video, and Dmitry Ilyevsky spent 15 years on compute clusters and networking fabrics at Google, Cruise, Mux, and Render. Their specific experience is in the infrastructure layer of high-scale consumer and AI applications.

## What Customers Did Before

Teams building multi-cloud connectivity before Apoxy had several options, each with meaningful limitations. HashiCorp Consul and its Connect service mesh provides service discovery and encrypted communication, but requires Consul agents running everywhere and significant configuration. Cloudflare Tunnels (cloudflared) provides outbound-only connectivity for web services but lacks the programmability for custom business logic. Wireguard-based tools (Tailscale, Netbird) provide excellent secure tunneling but lack the traffic management and filter programmability that application teams need at the edge. API gateways like Kong and Envoy provide programmability and security but require the team to solve the connectivity problem separately and run complex gateway infrastructure.

The custom approach — writing glue code between cloud SDKs, maintaining VPN configurations, building custom middleware — is what most engineering teams without a dedicated platform team end up doing. This approach is slow, error-prone, and creates a maintenance burden that grows with every new service or cloud environment added.

## Product Mechanics

Apoxy is a programmable, tunneled network layer combining secure site-to-site networking with a high-performance runtime for custom TypeScript and Go filters. The core product works as follows: teams install the Apoxy agent (supporting Kubernetes clusters, bare metal processes, and other runtimes) in each environment they want to connect. The Apoxy control plane establishes encrypted tunnels between these environments, creating a unified network fabric across cloud boundaries. Traffic flows through this fabric with observable telemetry for debugging.

The programmability layer is the key differentiator. Instead of configuring gateway plugins or writing middleware, teams write TypeScript or Go filter functions that run at the edge. These filters can inspect, modify, authenticate, rate-limit, or route requests based on any available signal. The business logic is deployed as code rather than configuration, making it testable, reviewable, and maintainable.

The pricing structure visible on the website: bandwidth at $0.05/GB (100 GB free to start), 35+ point-of-presence locations, and logs/traces at $0.25/GB (first 10 GB free with 30-day retention). This consumption-based pricing model is well-suited to variable network workloads.

## Key Wedge and Differentiation

The key insight is combining tunneled connectivity with programmable filters in a single product driven by API and CLI. Most existing solutions force teams to choose: either a connectivity tool (Tailscale, Cloudflare Tunnels) that lacks programmability, or a programmable gateway (Kong, Envoy) that lacks built-in multi-cloud tunneling. Apoxy combines both in a developer-native interface — no complex UI, just API calls and CLI commands.

The "no plumbing, no glue code" positioning is the value proposition articulated most clearly. Engineering teams want to focus on building their application, not on network configuration. By making connectivity declarative and programmable through a clean API, Apoxy reduces the operational overhead of network management significantly.

The observability emphasis — "sub-second troubleshooting built in" — addresses a major pain point. Networking failures are notoriously hard to debug, especially across cloud boundaries. Built-in logs and traces that surface meaningful signals quickly reduces mean time to resolution.

## Customer Profile

The primary customer is a platform engineer, DevOps engineer, or infrastructure lead at a mid-size technology company operating across multiple cloud providers or mixed cloud and on-premises environments. The buyer is typically the VP of Engineering or Head of Platform Engineering. The decision maker cares about reducing operational overhead, improving security posture, and enabling product teams to ship faster without being blocked on network configuration tickets.

Secondary customers include AI companies building multi-cloud GPU infrastructure and companies with strict data residency requirements who need to route traffic through specific geographic paths without exposing it to public internet.

## Business Model and Pricing

Apoxy uses a consumption-based pricing model with a generous free tier. Bandwidth is priced at $0.05/GB with 100 GB free to start. Log and trace storage is $0.25/GB with 10 GB free and 30-day retention. Point-of-presence coverage spans 35+ locations. Enterprise pricing for larger customers with dedicated support, custom SLAs, and volume discounts is likely (inference) available on request. The free tier is designed for experimentation and small-scale use, with costs scaling naturally as production traffic grows.

## Competitive Landscape

Apoxy competes against a fragmented set of point solutions. Tailscale provides excellent WireGuard-based mesh networking but lacks programmable traffic filters and is primarily aimed at developer access rather than service-to-service traffic. Cloudflare Tunnels provide outbound connectivity for web services but are limited in programmability and do not handle arbitrary TCP/UDP traffic well. Ngrok provides tunneling for development and webhook testing but is not designed for production multi-cloud networking. In the programmable API gateway space, Kong, Tyk, and Gravitee provide plugin-based programmability but lack native multi-cloud tunneling. Envoy and Istio are open-source options with steep configuration complexity. The positioning as "networking for operators and agents" with AI-agent traffic in mind suggests Apoxy is also tracking the AI infrastructure wave as a specific use case driver.

## Expansion Path

The natural expansion path for Apoxy is from networking infrastructure toward the broader platform engineering toolchain: secrets management (rotating credentials across cloud environments), service mesh features (circuit breaking, retry policies), and deeper observability integrations with existing tooling (DataDog, Grafana, Honeycomb). A second vector is the AI agent networking use case: as AI agents proliferate across infrastructure, they need exactly the kind of secure, observable, programmable connectivity that Apoxy provides — an opportunity to be positioned as the default network layer for AI agent infrastructure.

Geographic expansion of the PoP network and dedicated private peering for high-throughput customers would allow Apoxy to compete more effectively in the enterprise segment where network performance guarantees are a procurement requirement.

## What Is Missing from Public Data

Customer count is not disclosed. Revenue figures are not available for a two-person team at this stage. The specific programming language support for filters beyond TypeScript and Go is not fully detailed. How the tunnel encryption is implemented (WireGuard, custom protocol, or other) is not stated on the public website. The team has no disclosed location, which makes it harder to assess regulatory compliance for data processing in specific geographies. Integration depth with major Kubernetes distributions (EKS, GKE, AKS) versus generic Kubernetes is not detailed.

## Founder Interview Questions

1. Who are your first five paying customers and what specific use case drove them to choose Apoxy over Tailscale, Cloudflare Tunnels, or building their own WireGuard-based connectivity?
2. The programmable filter runtime is the core differentiator — what are the most common filter use cases your customers are building, and are TypeScript and Go the right languages or are there others being requested?
3. At two founders and no disclosed location, how are you managing customer success and support for production networking infrastructure, which typically requires 24/7 reliability and incident response?
4. What is your current monthly recurring revenue and how is it growing, and at what ARR do you think you need to be to justify adding your first non-founder headcount?
5. How do you think about the competition from Cloudflare, which could theoretically build the programmable multi-cloud tunneling capability you offer given their existing network infrastructure and Workers programmability layer?
6. The AI agent networking angle is mentioned in your current positioning — do you have AI companies as customers today, and what specific networking problem are they bringing to you?
7. What is your underlying tunnel technology — WireGuard, IPSec, custom protocol — and what are the performance and security tradeoffs of that choice?
8. How do you think about the sales motion: do you need a PLG bottoms-up motion through engineers who self-service the free tier, or is this a top-down infrastructure platform sale to VP Engineering?
9. What is the path to profitability given the bandwidth-based pricing model, and what does gross margin look like at current pricing given your infrastructure costs?
10. Ngrok recently raised significant capital and expanded beyond developer tunneling into production networking — how do you differentiate against an increasingly well-funded and broader Ngrok?
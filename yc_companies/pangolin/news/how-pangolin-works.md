# How Pangolin Works | Pangolin

**URL:** https://pangolin.net/news/how-pangolin-works
**Description:** Learn how Pangolin connects sites, resources, identity, and policy to provide zero trust remote access without opening ports.

---

## How Pangolin Works

March 8, 2026
ARCHITECTURE
ZERO-TRUST
NETWORKING

Discover Pangolin
Book a demo

### Architecture overview

Pangolin separates control plane and data plane. The Pangolin server is the control plane: it handles authentication, stores access policies, and coordinates authorization. It does not sit in the path of user or machine traffic. The data plane is made up of sites (connectors in your networks) and clients (on user devices or machines). Sites run a WireGuard peer; clients authenticate and then connect directly “peer-to-peer” to the appropriate sites to reach authorized resources. This gives you centralized policy and governance without a single choke point for traffic.

Access is deny-by-default. Deploying a site does not expose any resources. Defining a resource does not grant access until you assign users or roles. Zero-trust is enforced by explicit policy: you define what exists, who can access it, and under what conditions. Logs and audit trails support compliance and incident response.

Lets walk through how to setup the system:

### Core workflow

#### Step 1: Connect Infrastructure with Sites

Sites extend Pangolin’s secure access to your networks: edge locations, office LANs, cloud VPCs, data centers, etc. A site is a logical representation of a network segment connected via the Newt connector: a lightweight software component you install (binary or container) on a host that already has network access. Newt creates secure, outbound-only tunnels to the Pangolin control plane. No public IP addresses or inbound firewall rules are required; infrastructure remains behind the perimeter.

Sites run inside your perimeter. They maintain outbound connectivity to the server and, by default, do not allow any traffic until you define resources and assign access in policy. Adding a site does not expose the network; it registers the segment so you can later define resources and enforce who may access them. They also run a WireGuard peer sitting and waiting for clients to establish peer-to-peer connections.

Each site is provisioned with credentials (endpoint, ID, secret) and supported deployment options: Unix, Windows, Docker, Kubernetes, and many others. Credentials can be rotated without re-deploying the connector.

Organizations typically deploy multiple sites for redundancy (one or two per network). Each site is a policy enforcement point for the resources attached to it. Users and machines never think about connecting “to a site” directly; they think about connecting to authorized resources that the site can see on the network. Sites provide the underlying connectivity; resources and policy define what can be accessed.

#### Step 2: Define Resources and Policy

Resources are the applications, hosts, or network segments you expose for secure access. They are bound to sites and have no access until you define policy: which roles and users (or machine identities) may reach them. This application, and resource, level model supports least-privilege access and reduces the attack surface compared to network-wide VPN access.

Pangolin supports two resource types: public (browser-based, reverse proxy) and private (client-based, ZTNA-style access to specific hosts or CIDRs). Both share the same identity and policy framework.

#### Public Resources: Secure Application Access

Public resources provide secure web access to internal and third-party applications. They function as identity-aware reverse proxies: users access a URL in the browser, authenticate (via SSO, MFA, or password), and are routed to the backend based on policy. No client is required on the user device. Pangolin handles TLS termination, routing, and policy enforcement at the control plane level before forwarding down a tunnel to a site.

You configure backend targets (addresses and ports), path-based routing, optional path rewriting, and health checks. Traffic is sent only to healthy targets. Applications remain behind the firewall; only the site’s outbound tunnel is used.

Health status is visible per resource and per target, so operations teams can monitor availability and troubleshoot before user impact.

Policy for public resources can require authentication, enforce MFA, and apply rules based on user, role, group, geography, IP, or path. This supports secure access to internal tools, admin consoles, and SaaS-style applications with a consistent policy model.

#### Private Resources: Least-Privilege Infrastructure Access

Private resources provide access to specific hosts or network ranges, like databases, SSH servers, internal APIs, or subnets, for users or machines that have the Pangolin client. Access is scoped to the resources you grant. There is no broad network access. This is zero-trust network access (ZTNA): only explicitly authorized resources are reachable.

For each private resource you define the destination (hostname, IP, or CIDR), optional internal DNS alias, and port policy (TCP, UDP, ICMP). Port-level restrictions limit exposure compared to full-network VPN access.

Access is granted per resource by roles and users (and optionally machine clients). Administrative roles retain access; all other access is explicitly assigned in policy.

#### Step 3: Identity, Roles, and Device Trust

Access is granted only after authentication and authorization. The Pangolin server enforces policy and typically integrates with your existing identity provider (IdP) so that workforce identity, SSO, and MFA are consistent across applications and infrastructure.

#### Federated Identity and Login

Users authenticate via the Pangolin login page or the client. Organizations can use a single identity provider, like Microsoft Entra ID, Google Workspace, Okta, or another OIDC/SAML-compatible IdP, for SSO and MFA. It consumes identity from the IdP and applies the roles and resource entitlements you configure. Pangolin can also manage its own set of internal users if you are not working with an IdP.

#### Users and Role-Based Access Control

Users and roles are managed in the admin console. Users are linked to an identity (e.g. email) and an IdP. You assign one or more roles per user. Roles define entitlements: which resources (public and private) can be accessed, plus SSH and other capability settings. This role-based access control (RBAC) keeps policy manageable at scale and supports compliance and audit requirements.

Roles can include SSH-specific policy: whether SSH is allowed, sudo level (none, full, or restricted commands), Unix groups, and home directory provisioning for use with Pangolin's ssh daemon which can run on the site or as a remote auth daemon on the same network the site can access. This gives a single place to define infrastructure access behavior for each role. See How to SSH with Pangolin for how SSH access works in practice.

#### Endpoints and Device Trust

For private resource access, users (or automated systems) use the Pangolin client on supported endpoints (Mac, Windows, Linux, iOS, Android). The client authenticates, receives the set of authorized resources, and establishes encrypted tunnels directly to the appropriate sites. No per-application configuration is required; the client fully handles routing and tunnel management.

### Related reading

How to SSH with Pangolin
How ZTNA Works
What Are Pangolin Remote Nodes?
Pangolin vs. Tailscale

‍Device approval can be required so that new devices cannot access resources until an administrator approves them. This extends zero-trust to the endpoint: valid credentials alone are not sufficient without device trust.

Pending requests appear in a dedicated approvals queue so administrators can review device details and grant or deny access in one place.

Devices can be blocked (e.g. lost, stolen, or compromised) so that access is revoked immediately. The device record is retained for audit and compliance.

### Key Concepts Summary

So to recap we have the:

Pangolin Server (control plane): Central policy, authentication, and coordination. Available as Pangolin Cloud (managed) or self-hosted. Does not sit in the data path; enforces who may access what.
Sites: Network segments connected via the Newt connector. No public IPs or open inbound ports. Sites enable resource definitions and policy enforcement at the edge.
Resources : Applications and infrastructure exposed for access. Public = identity-aware reverse proxy (browser). Private = ZTNA-style access to specific hosts/CIDRs (client). Both are deny-by-default and policy-driven.
Clients: Endpoint software for users and machines. Single sign-on; access to all resources permitted by role. Handles routing and tunnels without application changes.

### How Pangolin Differs from Traditional VPN and Proxy

Vs. reverse proxy:  Pangolin’s public resources provide identity- and context-aware reverse proxy capabilities without requiring public IPs or open ports; sites use outbound tunnels only so you can route to networks anywhere.
Vs. VPN: Private resources provide access to specific applications and segments, not entire networks. Least-privilege and role-based access reduce over-permission and support zero-trust and compliance objectives.
Vs. mesh VPN: Sites are intelligent proxies that can route anywhere on the network and are not required to be run on every host. Sites don't communicate with each other and traffic is unidirectional between clients and sites. This makes access controls easy by distilling access down to which users and roles (clients) can access downstream resources on sites. A site does not need to
Unified platform: One policy model for web and infrastructure access. Single integration with your IdP; consistent RBAC and auditability across use cases. No separate reverse proxy and VPN products to operate and reconcile.

### Enterprise Use Cases and Benefits

Secure hybrid workforce access: Provide identity-centric access to internal applications and infrastructure from any location, with SSO/MFA and device trust, without exposing the corporate network or maintaining VPN concentrators.
Application and infrastructure access without perimeter exposure: Replace bastion hosts and jump boxes with role-based access to SSH, databases, and internal services. No inbound SSH or database ports; policy is enforced at the application and resource level.
Unified access policy and auditability: Define users, roles, and resource entitlements in one place. Full visibility into who and which devices accessed what, supporting compliance, incident response, and access reviews.
Reduced attack surface: No public IPs or open inbound ports for access. Sites and clients use outbound connectivity and NAT traversal. Firewall posture can remain restrictive while enabling secure access.
Identity-centric access: Integrate with enterprise IdPs for SSO and MFA. Govern access by user and role rather than IP; align with existing identity and access management (IAM) processes.

For organizations that need both secure web application access and least-privilege infrastructure access under a single policy model - with full auditability and no open ports - Pangolin is designed for that requirement.

### Get Started

You can use Pangolin Cloud for a managed control plane, or self-host the server for full control over data and infrastructure. The same architecture and concepts apply: connect sites, define resources, assign users and roles, and enforce secure access across your environment.

### Keep reading

Pangolin Remote Nodes: Cloud Control Plane & Failover
Pangolin Remote Nodes: Cloud Control Plane & Failover

Pangolin remote nodes let you keep the traffic edge on infrastructure you control while Pangolin Cloud handles DNS, certificates, health checks, and failover.

REMOTE-ACCESS
SELF-HOSTED
DEPLOYMENT
Product
April 23, 2026
Comparison - Pangolin vs. Twingate
Comparison - Pangolin vs. Twingate

How two identity-based remote access platforms differ in architecture, web access, and deployment options.

COMPARISON
ZERO-TRUST
NETWORKING
Product
February 3, 2026
Comparison - Pangolin vs. Zscaler
Comparison - Pangolin vs. Zscaler

How a self-hostable open-source access platform and an enterprise cloud security suite differ in architecture, traffic routing, deployment, and fit.

COMPARISON
ZERO-TRUST
ENTERPRISE
Product
March 3, 2026

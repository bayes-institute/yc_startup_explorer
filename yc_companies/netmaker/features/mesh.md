# Mesh VPN | Peer to Peer Distributed Networks

**URL:** https://www.netmaker.io/features/mesh
**Description:** Experience secure connectivity across devices with a powerful Mesh VPN. Protect your data and ensure privacy while enabling seamless remote access across resources.

---

## Mesh Overlay

### A Mesh VPN is the main feature of Netmaker, and is created by default.

#### Virtual Subnet

#### Super Speed

#### Base Camp

### How the Mesh VPN works

### Differences between traditional VPNs and Mesh VPNs

In traditional VPN setups, the architecture is typically either client-server or point-to-point. Imagine you're configuring a traditional VPN: you'd set up a VPN server, and each client connects to that server in order to communicate with other devices. For example, setting up a traditional VPN might involve installing OpenVPN on a server and configuring each client to connect to it.

And then, adjusting firewall settings, and routing configurations on both the server and client sides. It works, but it introduces a single point of failure and can become a bottleneck, especially as the scale increases. Netmaker can make these traditional VPN setups easier with our Internet Gateway feature and can create traffic forwarders using relays.

Netmaker can instead implement a mesh VPN. With a mesh setup, instead of all devices connecting through a central server, each device connects directly to every other device in the network. It's akin to a spiderweb, where each thread connects directly to multiple other points.

For those of us dealing with transferring large amounts of data or managing distributed services, this is a game-changer.

### Enhanced reliability and redundancy with Mesh VPNs

When a node fails—let's say due to hardware issues or network congestion—the mesh network automatically re-routes traffic through other operational nodes. It's almost like having an always-on "Plan B", ensuring continuous network service without manual intervention.

Screenshot from Netmaker’s Graph tab.

Taking the example further, let's say we wanted to ensure a specific critical service always remains accessible. We could deploy several instances across our mesh network and use DNS-based load balancing to distribute the load. Any performance hiccups or downtime in one instance would trigger automatic rerouting to the healthiest available instance, minimizing service disruption. And the best part? Updates and configurations are propagated network-wide, ensuring consistency and reducing configuration drift.

### Mesh VPN Scalability

The foundation of Mesh VPN scalability lies in its peer-to-peer nature. Each device connects directly to every other device, without bottlenecks or single points of failure. This means that as you add more devices to your network, the increase in connections is managed in a way that doesn't degrade performance. Imagine deploying a fleet of servers across different cloud providers and connecting them all without worrying about the usual VPN tunnel congestion. It's a game-changer.

When you start with Netmaker, deploying another node is as simple as running a single command on the new machine or downloading the Netclient. For instance:

Behind the scenes, Netmaker handles the distribution of public keys, ports, and endpoints to all other nodes, ensuring secure, direct connections throughout the entire network. The simplicity and automation of adding new nodes make scaling almost feel like an afterthought.

Another aspect of scalability is managing complex network configurations as your mesh grows. ACLs (Access Control Lists) become your best friend here. With Netmaker, setting up ACLs to refine which devices talk to each other is straightforward:

### Mesh VPN performance and speed

Consider a scenario where you're transferring a large dataset between servers located in different geographical locations. With a traditional VPN, your transfer speeds might hover around 50 Mbps, if you're lucky and the wind's blowing the right way. Switch to a Mesh VPN setup using WireGuard, and you'll see speeds that can often reach into the gigabits per second range, depending on your base internet speeds, of course. The latency drops significantly as well, making real-time applications and video conferencing smoother and more reliable.

### Use Cases for a Mesh VPN

#### Remote work environments and Mesh VPNs

For remote work environments, the advent of Mesh VPNs like Netmaker is not just an innovation; it's a game-changer. A mesh VPN offers a robust, scalable, and efficient solution. By leveraging direct, peer-to-peer connections, we can significantly enhance the performance and reliability of our networks, making our lives, and the lives of our remote teams, considerably easier. The era of complex, centralized VPNs feels like a relic of the past.

#### Multi-site businesses and Mesh VPNs

Let’s say your business has operations in New York, London, and Tokyo. In a hub-and-spoke setup, if New York wants to send data to Tokyo, it must first go through the central hub, possibly located in London. This not only increases latency but also puts unnecessary load on the London hub. Now, let's consider a Mesh VPN setup. In this scenario, New York and Tokyo would have a direct, secure line to communicate, bypassing London entirely unless necessary. This architecture significantly reduces latency and distributes the load more evenly across the network.

#### IoT Networks and Mesh VPNs

Imagine having a myriad of IoT devices—sensors, cameras, and controllers, scattered across different geographical locations. The traditional VPN approach would route all these device connections through a central hub, creating potential bottlenecks and introducing latency issues. But with a Mesh VPN, each of these devices connects directly to each other, forming a high-speed, secure network. This peer-to-peer model not only enhances speed but also distributes the network load evenly.

By leveraging Netmaker's capability to create a virtual subnet, IoT devices behave as if they are on the same local network. This setup provides a seamless environment for managing devices, applying updates, or instituting group policies—all without the complexity of traditional network configurations.

Working in the IoT space, the transition to a Mesh VPN model can significantly simplify the daunting task of network management. Not only does it streamline device connectivity and security, but it also opens up new possibilities for real-time data processing and automation across distributed devices. With Netmaker, setting up and scaling your IoT networks becomes a straightforward task, freeing up time to focus on harnessing the true potential of your IoT solutions.

##### Secure connectivity across all your devices with zero trust principles built in.

---
## Images

![image](images/03_661ea0ba161ca2d262ea4003_1XqSsbE6p_g.webp)
![image](images/04_661ea430abdd0a51ed5c139a_mesh-vpn.webp)
![image](images/05_661eb0eaa77d39249dd24798_meshvpn.webp)
![image](images/06_661ea099ce1a6ef712e40c2d_PaeGdmZ0aQu.webp)
![image](images/07_661ea0994b241a81b31d99d9_NvOSFVpsZp-.webp)
![image](images/08_6418257b6c79a803e4c59454_Main.webp)

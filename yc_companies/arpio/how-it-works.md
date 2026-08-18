# How It Works - Arpio

**URL:** https://arpio.io/how-it-works/

---

## Complete Application Disaster Recovery in the Cloud

Dig into how Arpio protects, replicates, and restores your data and infrastructure.

Recover Everything Your Apps Depend On

Production Environment
Typical DR Solution Coverage

Database

Storage

Arpio Recovers More than Just Your Data

Containers

Serverless

VMs

Network

Security

Identity

Effortless Failback Anytime You Need It

Recovery Environment

Locked-down cloud account

"Turned-down" for lowest costs

Online in minutes when needed

Continuous replication of all services needed for recovery built on the native capabilities of the cloud .

Database

Storage

Containers

Serverless

VMs

Network

Security

Identity

### Production Environment

#### Typical DR Solution Coverage

#### Arpio Recovers More than Just Your Data

Containers

Serverless

VMs

Network

Security

Identity

### Recovery Environment

#### Continuous replication of all services needed for recovery built on the native capabilities of the cloud .

Database

Storage

Containers

Serverless

VMs

Network

Security

Identity

### How Arpio Uses Native Cloud Capabilities to Recover Entire Environments on Demand

Environment Replication
How we approach replication of your entire cloud estate

Arpio is an orchestration layer over the native backup and recovery mechanisms of AWS & Azure. We understand how to replicate all of your resources—data and infrastructure—and rebuild in an alternate environment, so you can seamlessly recover from any disaster.

We know disasters can take many shapes in the cloud, and so we support the ability to replicate your environment to a secondary geographic region, as well as to a secondary air-gapped account by default for every service we support.





How we handle real-time and non-real-time replication

For non-real-time recovery point objectives (RPOs), Arpio uses snapshots & other native backup capabilities to replicate your data. For real-time RPOs, we use real time data replication techniques native to each cloud provider. In both cases, we can also roll you back to a previous point in time if desired.

How we replicate infrastructure

We are the only Cloud DR solution built for the cloud. Our solution protects both data and infrastructure for dozens of services and resources across AWS & Azure. Arpio’s backups include dependencies and configuration for virtual server workloads, containerized workloads, serverless workloads, and all of your managed data services. Yes—even for Kubernetes Clusters, Encryption Keys, and Secrets. Arpio can also support replication for more complex networking scenarios, such as multi-account infrastructure in AWS. .

If you’ve been putting off the infrastructure replication of your DR plan, or contemplating going DIY with Terraform or other IaC solutions , Arpio’s here to give you back your time and resources.





Data & Infrastructure Recovery
How Arpio builds a recovery environment that looks the same as your production environment — so your application keeps running as normal during recovery

Arpio’s “Pilot-Light” DR solution ensures a fast recovery, creating a full-fidelity replica of your production environment. This “digital twin” recovery environment ensures that your application doesn’t even know it’s running in a different place.

Here’s how it works:
Arpio will replicate all of your IP addresses — if you want us to.
Arpio will create DNS aliases for your managed host names, so your application can use the original host names from the original environment, even while connected to replicated databases
We don’t rename your infrastructure when you move it – you can still call everything by its original name.
What happens when you "hit the Arpio button?" to initiate recovery?

We’ll recover and recreate your environment, and get it running as fast as your cloud provider can launch it. That said, you will still need to hit the switch to update DNS entries when you’re ready for customers to get served the recovery environment. Think of it as practical magic.





Testing
How testing in Arpio works

Arpio’s test feature uses our complex automation to restore a replica of your application to your recovery environment, while your production environment is still taking traffic. When you’re done testing, click one button, and we’ll tear it all down for you. The whole process can be completed in an hour or two.

How to test safely with Arpio, without disrupting production

Arpio builds out a parallel environment for testing while your production environment operates independently and continues to take traffic. The test environment only takes traffic that you intentionally send there. Arpio also allows you to optionally firewall your DR environment, creating an additional layer of protection to ensure that when your applications come alive in the recovery environment, they can’t reach out and inadvertently affect production.

Ransomware
Your backups will be protected if you get hacked.

Arpio uses a multi-account protocol, which means that immutable backups are stored in an air-gapped “bunker” account.

Recovering from a ransomware attack without getting immediately ransomwared again

Arpio is the only solution on the market that can recover your workloads safely so they’re quarantined from the network if there’s malware on the systems. Arpio automates the forensics process so you can find malware, inoculate systems, and get other uninfected workloads online. Arpio can roll you back to a previous point in time before the attack to get you safely back online.

Environment Replication
Data & Infrastructure Recovery
Testing
Ransomware

View Services We Support

#### Environment Replication

How we approach replication of your entire cloud estate

Arpio is an orchestration layer over the native backup and recovery mechanisms of AWS & Azure. We understand how to replicate all of your resources—data and infrastructure—and rebuild in an alternate environment, so you can seamlessly recover from any disaster.

We know disasters can take many shapes in the cloud, and so we support the ability to replicate your environment to a secondary geographic region, as well as to a secondary air-gapped account by default for every service we support.

How we handle real-time and non-real-time replication

For non-real-time recovery point objectives (RPOs), Arpio uses snapshots & other native backup capabilities to replicate your data. For real-time RPOs, we use real time data replication techniques native to each cloud provider. In both cases, we can also roll you back to a previous point in time if desired.

How we replicate infrastructure

We are the only Cloud DR solution built for the cloud. Our solution protects both data and infrastructure for dozens of services and resources across AWS & Azure. Arpio’s backups include dependencies and configuration for virtual server workloads, containerized workloads, serverless workloads, and all of your managed data services. Yes—even for Kubernetes Clusters, Encryption Keys, and Secrets. Arpio can also support replication for more complex networking scenarios, such as multi-account infrastructure in AWS. .

If you’ve been putting off the infrastructure replication of your DR plan, or contemplating going DIY with Terraform or other IaC solutions , Arpio’s here to give you back your time and resources.

##### How we approach replication of your entire cloud estate

##### How we handle real-time and non-real-time replication

##### How we replicate infrastructure

#### Data & Infrastructure Recovery

How Arpio builds a recovery environment that looks the same as your production environment — so your application keeps running as normal during recovery

Arpio’s “Pilot-Light” DR solution ensures a fast recovery, creating a full-fidelity replica of your production environment. This “digital twin” recovery environment ensures that your application doesn’t even know it’s running in a different place.

Here’s how it works:
Arpio will replicate all of your IP addresses — if you want us to.
Arpio will create DNS aliases for your managed host names, so your application can use the original host names from the original environment, even while connected to replicated databases
We don’t rename your infrastructure when you move it – you can still call everything by its original name.

What happens when you "hit the Arpio button?" to initiate recovery?

We’ll recover and recreate your environment, and get it running as fast as your cloud provider can launch it. That said, you will still need to hit the switch to update DNS entries when you’re ready for customers to get served the recovery environment. Think of it as practical magic.

##### How Arpio builds a recovery environment that looks the same as your production environment — so your application keeps running as normal during recovery

##### What happens when you "hit the Arpio button?" to initiate recovery?

#### Testing

How testing in Arpio works

Arpio’s test feature uses our complex automation to restore a replica of your application to your recovery environment, while your production environment is still taking traffic. When you’re done testing, click one button, and we’ll tear it all down for you. The whole process can be completed in an hour or two.

How to test safely with Arpio, without disrupting production

Arpio builds out a parallel environment for testing while your production environment operates independently and continues to take traffic. The test environment only takes traffic that you intentionally send there. Arpio also allows you to optionally firewall your DR environment, creating an additional layer of protection to ensure that when your applications come alive in the recovery environment, they can’t reach out and inadvertently affect production.

##### How testing in Arpio works

##### How to test safely with Arpio, without disrupting production

#### Ransomware

Your backups will be protected if you get hacked.

Arpio uses a multi-account protocol, which means that immutable backups are stored in an air-gapped “bunker” account.

Recovering from a ransomware attack without getting immediately ransomwared again

Arpio is the only solution on the market that can recover your workloads safely so they’re quarantined from the network if there’s malware on the systems. Arpio automates the forensics process so you can find malware, inoculate systems, and get other uninfected workloads online. Arpio can roll you back to a previous point in time before the attack to get you safely back online.

##### Your backups will be protected if you get hacked.

##### Recovering from a ransomware attack without getting immediately ransomwared again

#### Select

#### Environment Replication

#### Data & Infrastructure Recovery

#### Testing

#### Ransomware

#### Have a Question?

We’d love to hear from you. Contact us today.

4000 Sancar Way
Suite 130
Durham, NC 27713
+1 919 336 1601
info@arpio.io

#### Quick Links

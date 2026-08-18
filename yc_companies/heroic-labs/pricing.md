# Heroic Cloud pricing and support - Heroic Labs

**URL:** https://heroiclabs.com/pricing/
**Description:** Heroic Cloud pricing for Nakama and Satori, including managed infrastructure, support tiers, and options for scaling game backends.

---

## Heroic Cloud Pricing

Hosted Nakama and Satori on Heroic Cloud with automated scale out - run and grow your games with peace of mind.

### Nakama on Heroic Cloud Pricing

Nakama CPU
average range of Heroic Cloud deployments
1
2
4
8
12
16
24
64+
Database CPU
average range of Heroic Cloud deployments
1
2
3
4
6
8
12
16+
Continuous Integration
Resilience
High Availability
Scale Up
Nakama on Heroic Cloud Pricing:
Cost: $600/month
Sign up on Heroic Cloud
All plans include
Nakama Enterprise
No DAU/MAU/CCU limits
Dedicated hardware resources
Dedicated managed database instance
Continuous Integration for server modules
Automatic Database Backups
Metrics and monitoring
System Scaling
Load Balancer
SSL Certificates
Log Aggregation
Read more about Nakama
Read more about Heroic Cloud
SOC 2 Type II compliant infrastructure and services to ensure the security, availability, processing integrity, confidentiality, and privacy of customer data.

Looking for a smaller tier for development? Burstable CPU, Micro Database, Continuous Integration. SIGN UP

const app=new Vue({el:"#app",data:{nakama_cpus:1,db_cpus:1,single:[[!0,"Continuous Integration"],[!1,"Resilience"],[!1,"High Availability"],[!1,"Scale Up"]],multi:[[!0,"Continuous Integration"],[!0,"Resilience"],[!0,"High Availability"],[!0,"Scale Up"]]},computed:{nakama_selected(){const e=this.nakama_cpus;switch(Number(e)){case 1:return{value:1,points:this.single};case 2:return{value:2,points:this.multi};case 3:return{value:4,points:this.multi};case 4:return{value:8,points:this.multi};case 5:return{value:12,points:this.multi};case 6:return{value:16,points:this.multi};case 7:return{value:24,points:this.multi};case 8:return{value:64,points:this.multi}}},db_selected(){const e=this.db_cpus;switch(Number(e)){case 1:return{value:1};case 2:return{value:2};case 3:return{value:3};case 4:return{value:4};case 5:return{value:6};case 6:return{value:8};case 7:return{value:12};case 8:return{value:16}}},cost(){const e=this.nakama_selected.value*400+this.db_selected.value*200;return parseInt(e).toLocaleString()},plus(){return this.nakama_selected.value==64||this.db_selected.value==16?"+":""}}})

### Nakama CPU

average range of Heroic Cloud deployments

### Database CPU

average range of Heroic Cloud deployments

##### Nakama on Heroic Cloud Pricing:

##### All plans include

Nakama Enterprise
No DAU/MAU/CCU limits
Dedicated hardware resources
Dedicated managed database instance
Continuous Integration for server modules
Automatic Database Backups
Metrics and monitoring
System Scaling
Load Balancer
SSL Certificates
Log Aggregation
Read more about Nakama
Read more about Heroic Cloud

SOC 2 Type II compliant infrastructure and services to ensure the security, availability, processing integrity, confidentiality, and privacy of customer data.

### Satori on Heroic Cloud Pricing

Starts from $600/month
Event-based ingestion pricing
Satori on Heroic Cloud Pricing:

Starts from $600/month (Contact us for bespoke pricing)

Sign up on Heroic Cloud
All plans include
Managed Satori LiveOps
No DAU/MAU/CCU or event limits
Dedicated hardware resources
Dedicated managed database instance
Automatic Database Backups
Metrics and monitoring
System Scaling
Load Balancer
SSL Certificates
Read more about Satori
Read more about Heroic Cloud
SOC 2 Type II compliant infrastructure and services to ensure the security, availability, processing integrity, confidentiality, and privacy of customer data.

Smaller deployment options available for development and testing. SIGN UP

##### Satori on Heroic Cloud Pricing:

Starts from $600/month (Contact us for bespoke pricing)

##### All plans include

Managed Satori LiveOps
No DAU/MAU/CCU or event limits
Dedicated hardware resources
Dedicated managed database instance
Automatic Database Backups
Metrics and monitoring
System Scaling
Load Balancer
SSL Certificates
Read more about Satori
Read more about Heroic Cloud

SOC 2 Type II compliant infrastructure and services to ensure the security, availability, processing integrity, confidentiality, and privacy of customer data.

### Support

Our support packages are offered to studios, enabling Heroic Labs’ engineers to help your game teams with integration, onboarding, and development knowledge across all of your game projects.

### Adhoc

Short-term (remote or on-site) engineering engagement that covers best practices using Nakama, Satori or Hiro, and how best to tailor the solutions to fit your games.

### Retainer

Heroic engineers will extend your development team (remote or on-site) to help with implementing the most scalable solutions for your game.

### Training

We offer remote and on-site options engineering and events training and architectural review. Certification is available depending on the training completed.

### SOC 2 Type II Certified

Heroic Labs has achieved SOC 2 Type II compliance certification, providing independent validation that our security controls meet enterprise standards. This certification demonstrates our commitment to the security, availability, processing integrity, confidentiality, and privacy of your player data.

Game studios trust us with their multiplayer infrastructure and LiveOps systems. We undergo regular audits, annual penetration testing, and continuous security monitoring to maintain these standards—infrastructure built specifically for the unique demands of gaming at scale.

### Private Cloud

We will deploy, operationalize, and maintain a managed cloud on your Private Cloud (GCP, AWS, etc). Our team will deploy Kubernetes, our proprietary automation tools, and a chatbot for ease of deployment. We’ll also handle all metrics, logs, monitors, health-checks, etc on your machines.

Heroic Labs engineers will be your dedicated operations team for your infrastructure and handle all on-call responses needed in the event of server/cluster issues. Private Cloud includes all server licenses needed to run your games at scale as well as our Studio Premium support package.

For more details, contact us.

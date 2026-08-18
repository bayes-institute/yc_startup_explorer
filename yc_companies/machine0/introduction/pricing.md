# Pricing - [ m0 ] DOCUMENTATION

**URL:** https://docs.machine0.io/introduction/pricing

---

## PRICING

### ​
CPU

Size	vCPU	RAM	Disk	$/hour	~$/month
small	1	1 GB	25 GB	$0.013	$9
medium	2	2 GB	60 GB	$0.034	$25
large	2	4 GB	80 GB	$0.052	$38
xl	4	8 GB	160 GB	$0.104	$76
xxl	8	16 GB	320 GB	$0.208	$152
large-nvme	2	4 GB	80 GB	$0.061	$45
xl-nvme	4	8 GB	160 GB	$0.121	$88
xxl-nvme	8	16 GB	320 GB	$0.243	$177
xl-premium	4	8 GB	50 GB	$0.236	$172
xxl-premium	8	16 GB	100 GB	$0.473	$345
xxxl	16	64 GB	200 GB	$0.825	$602
4xl	32	128 GB	480 GB	$1.980	$1,445
5xl	48	192 GB	720 GB	$2.970	$2,168
6xl	60	240 GB	900 GB	$3.714	$2,711

The -nvme sizes run on newer-generation CPUs with NVMe storage for significantly higher disk IOPS — same vCPU, RAM, and disk as their regular counterparts.

The -premium sizes are dedicated (not shared) vCPUs, the fastest single-thread performance we offer.

### ​
GPU

Size	GPU	VRAM	vCPU	RAM	Disk	$/hour
gpu-4000ada-1	1x RTX 4000 Ada	20 GB	8	32 GB	500 GB	$0.836
gpu-l40s-1	1x L40S	48 GB	8	64 GB	500 GB	$1.727
gpu-6000ada-1	1x RTX 6000 Ada	48 GB	8	64 GB	500 GB	$1.727
gpu-mi300x-1	1x MI300X	192 GB	20	240 GB	720 GB	$2.849
gpu-h100-1	1x H100	80 GB	20	240 GB	720 GB	$4.851
gpu-h200-1	1x H200	141 GB	24	240 GB	720 GB	$4.917
gpu-mi300x-8	8x MI300X	1,536 GB	160	1,920 GB	2 TB	$22.792
gpu-h100-8	8x H100	640 GB	160	1,920 GB	2 TB	$34.232
gpu-h200-8	8x H200	1,128 GB	192	1,920 GB	2 TB	$39.336

### ​
Regions

Region	Location
us-east	New York
us-west	San Francisco
uk	London
eu	Amsterdam
asia	Singapore

GPU sizes are available in us-east, uk, eu, and asia — not us-west. GPU VMs are placed on GPU capacity within the region, which may be a nearby datacenter (for example, us-east GPU VMs may run in Toronto).

### ​
What gets billed

Resource	Rate	Notes
Machines	Per-minute at the size rate	Billed while running and stopped (resources reserved). Suspend to stop machine billing.
Images	$0.078/GB/month, billed hourly as it accrues	Charged for snapshots and suspended VM images.
Bandwidth	$0.01/GiB overage	1-10 TB free allowance per size.
Disks	~$0.1667/GB/month, billed hourly as it accrues	Persistent block storage volumes. Billed while READY — including when the VM they’re attached to is suspended — until removed with disks rm.

### ​
Wallet

machine0 account           # check balance
machine0 topup --amount 10  # add funds (minimum $5)

Unused credits are refundable. When your balance can’t cover 1 hour of runtime, running machines are snapshotted and destroyed. Snapshots are retained — top up and recreate from them.

Auto-topup is on by default: once you have a saved card, your wallet is automatically recharged before machines are suspended. You can turn it off from the billing page in the web dashboard.

### On this page

CPU
GPU
Regions
What gets billed
Wallet

# smol machines — the same smol machine on your laptop, in the cloud, or self-hosted

**URL:** https://smolmachines.com/

---

## Hero

Fast, isolated Linux VMs — the same smol machine on your laptop, in the cloud, or self-hosted.

## about

## install + usage

## use this for

## comparison

## how it works

## platform support

Run any workload in a fast, hardware-isolated Linux VM. The same SDK and the same .smolmachine artifact run identically:

Develop locally, then deploy to the hosted cloud — or self-host with smolvm, open source and 4.6k stars on GitHub.

sandbox untrusted code — run untrusted programs in a hardware-isolated VM. Host filesystem, network, and credentials are separated by a hypervisor boundary.

pack into portable executables — turn any workload into a self-contained binary. All dependencies are pre-baked — no install step, no runtime downloads, boots in <200ms.

persistent machines for development — create, stop, start. Installed packages survive restarts.

GPU-accelerated workloads — Vulkan access to the host GPU inside isolated VMs.

Each workload gets real hardware isolation — its own kernel on Hypervisor.framework (macOS), KVM (Linux), or Windows Hypervisor Platform. Pack it into a .smolmachine and it runs anywhere the host architecture matches.

Defaults: 4 vCPUs, 8 GiB RAM. Memory is elastic via virtio balloon — the host only commits what the guest actually uses. libkrun VMM + custom kernel: libkrunfw. No daemon — the VMM is a library linked into the smolvm binary.

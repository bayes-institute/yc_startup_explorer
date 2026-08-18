# Metalware | Secure your firmware

**URL:** https://www.metalware.com/
**Description:** Metalware | Secure your firmware.

---

## Find hidden bugs in firmware, fast.

## Understand every vulnerability.

## ROOT CAUSE ANALYSIS

## STACK TRACE

## Debug with tools you know.

## Integrate into your pipeline.

## Secure your firmware and supply chain.

## Automotive

## Aerospace

## Medical

## ICS & IoT

## Trusted by government and defense.

Autonomous binary pentesting.
No source code, no hardware, no test harnesses.

Every crash comes with an explanation, a stack trace, and a reproducible input. No reverse engineering required.

The crash is caused by a buffer overflow in HAL_SPI_TxRxCpltCallback. An MMIO-derived 16-bit length value (0xc915 = 51477 bytes) read from the SPI FIFO data register at 0x40003c30 is stored at address 0x24001800. This length is subsequently used in a memcpy call that copies data to a destination buffer starting at 0x24002000. The excessive length causes the copy to extend to 0x2400E915, overwriting adjacent memory including the SPI handle structure at 0x24006908. The SPI handle's Instance pointer (first field at offset 0) is corrupted with zero.

When HAL_SPI_Abort is later called, it reads the corrupted Instance pointer (now NULL) from the SPI handle at 0x24006908 and attempts to dereference it at 0x800dca0, causing the null pointer access failure.

Replay any crash in GDB, Ghidra, or Binary Ninja.

Enhance your CI/CD with nightly fuzzing campaigns, short PR regression checks, automatic ticket filing and PDF reports.

Support industry requirements for robustness testing, vulnerability management, and Secure Software Development Lifecycle.

ECUs, telematics, ADAS controllers, supply chain.

Avionics, satellite systems, flight controllers.

Infusion pumps, patient monitors, implantable devices.

Protect your critical infrastructure.

Metalware works with the United States and its allies to protect the hidden foundation of defense and critical infrastructure.

Discover vulnerabilities at scale across device fleets and firmware repositories.

Analyze firmware from third-party vendors and COTS components without source code.

Leverage our expertise to address unique national security challenges.

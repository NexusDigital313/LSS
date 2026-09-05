---
name: Kali Live Setup
description: Decision rationale for the user's Chromebook + Kali Live system, including encrypted swap on the internal eMMC
type: project
originSessionId: bc3adf0b-ef59-435d-b6f0-2fb8a61b01f1
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

User's primary working system: Chromebook running Kali Live with LUKS-encrypted persistence. As of 2026-04-22.

**Encrypted swap on the internal eMMC** (`/dev/mmcblk1p1`, 10.5 GB):
- Plain dm-crypt with random per-boot key from `/dev/urandom`, AES-256-XTS
- Fronted by zswap (lz4 compressor, zsmalloc allocator, 25% RAM pool)
- `vm.swappiness=100` (counterintuitive — see below)
- Config files: `/etc/crypttab`, `/etc/fstab`, `/etc/sysctl.d/98-swap.conf`, `/etc/tmpfiles.d/zswap.conf`

**Known boot-time issue (confirmed 2026-04-24):** swap does NOT come up automatically. The systemd-cryptsetup generator runs before the persistence overlay mounts `/etc/`, so it sees the squashfs's empty `/etc/crypttab` and never creates the `systemd-cryptsetup@cryptswap.service` unit. Boot log shows "Timed out waiting for device dev-mapper-cryptswap.device". Manual workaround after each boot:
```
sudo cryptsetup open --type=plain --cipher=aes-xts-plain64 --key-size=256 --key-file=/dev/urandom /dev/mmcblk1p1 cryptswap
sudo mkswap /dev/mapper/cryptswap
sudo swapon --discard /dev/mapper/cryptswap
```
Persistent fix would be a systemd unit ordered After=live-persistence.service (or similar) that runs the above — not yet implemented.

**Why these decisions (not derivable from configs):**
- **eMMC over the 1TB Seagate USB HDD:** swap workloads are dominated by random 4K I/O; eMMC ~50× faster than the HDD for that pattern. Sequential throughput would favor the HDD slightly but doesn't matter for swap.
- **High swappiness with zswap:** common advice ("lower swappiness on low-RAM systems") is wrong when zswap fronts disk swap — zswap compresses pages in RAM before they touch disk, so cranking swappiness uses the fast compressed cache aggressively rather than holding pages in uncompressed RAM.
- **ChromeOS stateful wipe was acceptable:** ChromeOS is recoverable from another machine via the Chromebook Recovery Utility. Caveat: if user later flashes custom firmware (Mr Chromebox / coreboot), they'd need to reflash stock firmware before recovery works.

**How to apply:** Before suggesting any change to swap, `/etc/fstab`, `/etc/crypttab`, or anything that touches `mmcblk1` — read this first. If a future plan would destroy the swap setup, surface that explicitly and ask before acting.

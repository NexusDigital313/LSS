---
name: Phones — fogo + cancun, suspected active compromise
description: User owns two Motorola phones being treated as compromised; tooling lives under 01-Scripts-and-Tools/{Fogo,Cancun}-Forensics
type: project
originSessionId: 1b392ade-3527-4c6b-91ce-24ac8237b84b
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

User owns two Motorola phones, both with unlocked bootloaders, both being treated as actively compromised as of 2026-04-30. Trigger: apps appearing on the phone(s) the user did not install or request.

- **fogo** = Moto G 5G (2024), XT2417. Bootloader unlocked (cannot relock).
- **cancun** = Motorola codename, also unlocked. User did not state model — verify with `fastboot getvar product` or `adb shell getprop ro.product.device` before assuming.

**Tooling on disk** (mirrored layout per device):
- `01-Scripts-and-Tools/Fogo-Forensics/Fogo - Flash, Forensics, and Wipe Tools (working directory)/` — fogo-forensics.sh, fogo-wipe.sh, fogo-flash.sh, finish-flash.sh
- `01-Scripts-and-Tools/Cancun-Forensics/Cancun - Flash, Forensics, and Wipe Tools (working directory)/` — cancun-forensics.sh, cancun-wipe.sh (built 2026-04-30; no flash.sh yet — stock firmware not yet acquired)

**Why:** Bootloader-unlocked phones with suspected compromise need full stock-firmware flash via fastboot — `pm uninstall` and Settings → factory reset do not touch /system, /boot, /vendor, or /persist where persistent malware lives.

**How to apply:**
- Don't propose `pm uninstall` or app-disable scripts as a "clean" — they aren't, and the user knows.
- The wipe pipeline is: forensic capture (adb) → fastboot fetch all partitions → flash stock + `fastboot -w` + erase metadata + erase persist.
- After flash: NO Google sign-in, NO restore-from-backup (carries the persistence).
- Stock firmware for Moto: lolinet mirror or Lenovo official; verify SHA-256 before unzip.
- The fogo-wipe.sh helper-path bug (`$HOME/fogo-forensics.sh`) was fixed 2026-04-30 to resolve script-relative.
- cancun-wipe.sh auto-builds FLASH_MAP from files in $STOCK_DIR (cancun's exact partition layout not assumed).

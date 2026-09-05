---
name: Preinstalled finance apps aren't bloat
description: When debloating phones/systems, never assume preinstalled = unused. Confirm before removing anything that could be a real service the user uses.
type: feedback
originSessionId: 098510fb-0654-4f72-9644-5970ac346682
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

When debloating, do NOT classify preinstalled finance/banking/utility apps as "carrier push" or "promo bloat" without explicit confirmation from the user.

**Why:** On 2026-04-24, during a Motorola 5G debloat, I uninstalled `com.onedebit.chime` (Chime bank), `com.sofi.mobile` (SoFi), and `com.meetcleo.cleo` (Cleo) thinking they were carrier promo junk. They were apps the user actively used. Because they lived in `/data/` (user-installed via carrier preload mechanism, not system image), `pm uninstall --user 0` wiped them fully — `install-existing` couldn't restore. User had to reinstall from Play Store.

**How to apply:**
- Before removing anything that could be a real consumer service (banks, wallets, ride-share, delivery, streaming, work tools, messaging), show the user the specific line and get a yes on that item.
- "Preinstalled" is not a safety signal. Many legit apps ship via carrier preload.
- Before any batch uninstall, distinguish system apps (`/system/` or `/product/`) from user apps (`/data/app/`) with `pm path <pkg>` — user-app removal is irreversible via adb.
- When user says "get rid of what you think" after a batch already ran, that's delegating taste on ambiguous items — not retroactive permission for things already removed. If mistakes surfaced, own them immediately and help recover.

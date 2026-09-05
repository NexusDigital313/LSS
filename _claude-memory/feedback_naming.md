---
name: Don't prefix unrelated things with "wraith"
description: User dislikes "wraith_" naming on scripts/files/vars outside the actual Wraith detection engine project
type: feedback
originSessionId: 157dae7e-c185-433e-9b11-9c7b267d7939
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

Do NOT name scripts, files, functions, classes, or variables `wraith_*` (or similar) unless they are genuinely part of the Wraith detection engine codebase.

**Why:** User finds the cross-contamination of the project name onto unrelated tooling annoying — "sounds retarded outside the context of the detection engine." Wraith is a specific thematic product; generic utilities shouldn't wear that label. Also: he may eventually keep "Wraith" as a reserved term strictly for the detection engine.

**How to apply:** For general-purpose utilities (monitors, helpers, one-off scripts), pick a neutral or function-descriptive name (`sysmon.py`, `monitor.py`, `watch.py`, etc.). Only use `wraith_*` naming inside the actual Wraith project tree/files. If unsure, pick a neutral name — don't default to the project theme.

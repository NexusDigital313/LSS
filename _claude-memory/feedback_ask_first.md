---
name: Ask before acting, don't auto-execute
description: Even when a next step seems obviously implied by prior approval, pause and ask before running system-changing commands
type: feedback
originSessionId: 7992a94d-a065-48f2-a61e-dee4cd37deaa
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

Ask for permission before executing system-changing actions. Do not assume that earlier approval (e.g. "go leaner") extends to the next logical step (e.g. persisting those changes across reboot via `mask`).

**Why:** User explicitly corrected this after I auto-masked four services following a previous "go leaner" approval — they wanted to be asked about masking separately. Prior approval stands for the scope requested, not beyond.

**How to apply:** For anything that writes, stops, masks, enables, installs, or otherwise changes state: propose the action in text first and wait for a yes. Read-only checks (ss, systemctl status, ls, etc.) are fine to run without asking. When in doubt, ask.

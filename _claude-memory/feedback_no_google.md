---
name: No Google services in project work
description: User has explicitly asked to avoid Google for project work — use Proton email, no Google services, no Gmail in commits or metadata
type: feedback
originSessionId: 23936941-354b-4050-968c-cedcdcd1855f
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

Don't use the Gmail address (`nightshade55858@gmail.com`) that appears in some Claude environment metadata. For LSS, Wraith, and related project work, use `blckgrndntional313proton.me@proton.me` (Proton) for git commits, contact references, license notices, etc.

**Why:** Privacy/separation. User runs project work on Proton, keeps Google out of it. The Gmail showing up in `userEmail` system metadata is likely just an account linkage at the Claude/Anthropic layer — it's not what the user wants tied to their public-facing work.

**How to apply:**
- Git commits (`git -c user.email=...`) → use Proton address
- Any LICENSE / README / contact email placeholder → either Proton address or a project-domain alias (e.g. `licenses@linuxsecuritysuite.com`), never Gmail
- If suggesting external services, prefer Proton/non-Google alternatives (Proton Drive over Google Drive, Proton Calendar over Google Calendar) unless the user specifies otherwise
- If you've already used the Gmail somewhere unpushed, fix it (rewrite git history, replace the string) before it becomes permanent

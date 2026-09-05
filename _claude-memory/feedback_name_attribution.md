---
name: Don't put real name on project artifacts unless legally required
description: User prefers to keep their real name off project metadata (git commits, package metadata, posts) unless it's needed for ownership/legal validation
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

Don't put "J. Parmenter" on git commits, pyproject author fields, README references, launch post bylines, or any other project artifact — UNLESS the artifact is one where the name is legally needed to validate ownership (e.g. copyright notice in LICENSE, formal IP filings, contracts).

**Why:** User wants minimal personal attribution attached to public-facing project work. Likely tied to the same privacy concerns that drive the no-Google preference and the move to Proton email. Wraith memory notes user was personally targeted by real C2 — operational privacy matters.

**How to apply:**
- Git commit author → use the project name ("Linux Security Suite") or an email-only identity (Proton address). Not the real name.
- `pyproject.toml` `authors` field → use project name or omit; don't include the real name.
- README, launch posts, blog posts → first person ("I built…") or project voice ("LSS does…"). Don't name the maintainer.
- LICENSE copyright line → keep the name (this is the ownership-validation case the user explicitly carved out). If they form an LLC later, swap to the LLC name.
- If a buyer or auditor specifically requires legal identity (contract signing, support escalation), that's also fine.

---
name: Hardening principle — force a meaningful jump in attacker effort
description: When presenting hardening options, frame them by how big a step they force an attacker to take, and lean toward options that create a real escalation requirement
type: feedback
originSessionId: b5468b7a-e92d-41bd-ba39-7b34e421242b
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

For any hardening decision (audit findings, lockdown choices, defense layering), evaluate options by **how big a jump in attacker capability/cost** they impose. Don't just satisfy compliance — pick the option that turns "any local network MITM" into "compromise multiple Tier-1 operators simultaneously," or "any local non-root process" into "kernel exploit," or similar real escalations.

**Why:** User explicitly endorsed this framing after the chrony+NTS upgrade (2026-04-22 audit, finding 2.1.1) — went from systemd-timesyncd (any MITM can drift the clock) to chrony with NTS to Cloudflare + Netnod (must compromise multiple independent NTS operators AND break NTS crypto). User's response: "that whole meaningful jump — that's what I want system wide." This aligns with the user's threat model (real C2 targeting, Wraith author).

**How to apply:**
- For every remaining audit finding and every lockdown decision, present at least the bare-compliance option AND the meaningful-jump option side-by-side. Don't hide the upgrade option as "optional" — name it as the recommended one when it's a real jump.
- Quantify the jump explicitly: "this changes attacker requirement from X to Y." Vague "more secure" doesn't count.
- Don't recommend defense-in-depth layers that only marginally raise cost — only those that force an attacker to acquire fundamentally new capability (cross-org compromise, kernel exploit, physical access, breaking crypto, etc.).
- When the bare-compliance fix is good enough (no realistic upgrade path), say so plainly — don't invent jumps that don't exist.

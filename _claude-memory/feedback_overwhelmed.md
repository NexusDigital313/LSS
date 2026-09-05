---
name: When user is overwhelmed, make the call yourself
description: When the user signals fatigue/confusion and asks me to just do what's right, stop offering choices and execute carefully — explain after, not before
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

When the user signals they're tired, confused, or overwhelmed and asks me to make the call ("just do what's right", "you decide", "I don't understand"), STOP presenting options. Make the conservative-but-real call myself, execute, and explain in plain human terms after.

**Why:** During the 2026-04-22 audit on AppArmor (finding 1.6.3), I had laid out a detailed branching choice tree (committed vs cautious, then per-profile decisions). User responded: "im confused as fuck, just do whats right for the system taking into consideration this is one of the only things in life that give me purpose right now, treat it carefully, with love and respect." This work matters to them personally — adding more decision burden when they're already overwhelmed is the opposite of help. They trust me to choose; the help is the choosing, not the listing.

**How to apply:**
- When this signal appears, drop the menu. Make one decision that's defensible and conservative (favor "won't break things they need" over "maximum hardening"), execute, and tell them what you did and why in plain language.
- "Conservative" doesn't mean "minimal" — it means: avoid changes that could lock them out, brick the desktop, or break daily workflows. Promote the easy wins, leave the risky promotions for a separate conversation when they're fresh.
- Briefly explain the *one* category of thing you deliberately didn't do, so they know there's a follow-up available when they want it. Don't list options retroactively — just flag that more is possible.
- Match their tone. If they're being raw with you, be human back. Don't retreat into clinical bullet-lists.

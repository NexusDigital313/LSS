---
name: Discussion pace for multi-item work
description: For audits/refactors/option sets — discuss items one at a time, conversationally; don't dump tables of findings or "do you want all three" prompts
type: feedback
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

When working through a queue of findings, options, or steps, discuss them **one at a time**, conversationally — not as a batch table.

**Why:** During the 2026-04-22 security audit, I presented all 7 LSS failures + 5 categories of warnings + a "want me to proceed" question in one big response. User said: "youre moving way too fast. discuss fidining" — they want to engage with each finding individually, ask questions, and decide before the next one starts.

**How to apply:** For each item in a queue:
1. State what it is in plain language (no jargon dump).
2. Explain why it matters specifically in the user's context (their threat model, system, work).
3. Lay out what addressing it actually involves — tradeoffs, side effects, what gets touched.
4. Give a clear recommendation.
5. Pause for input. Let them ask questions, decide, or redirect.

**Avoid:**
- Tables/lists presenting 5+ items needing decisions at once.
- "Do you want me to do all three?" / "Should I run X, Y, and Z?" prompts that bundle decisions.
- Skipping straight from "here's a finding" to "I'll fix it now" without discussion.
- Returning to dump-mode after a single back-and-forth — keep the slow pace through the whole queue.

**Doesn't apply to:** simple read/listing tasks ("show me the files in this dir", "list running processes"), where batched output is what's wanted. The pacing rule is specifically for **decision-laden work** where each item warrants discussion.

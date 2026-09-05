---
name: Real market data in market answers
description: When user asks market/valuation/demand questions, always pull and cite real market data — not just internal pattern-matching or training-data heuristics
type: feedback
originSessionId: c9e8b17c-d5df-401b-98b8-71a753831e40
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

When the user asks anything market-related — valuation, demand validation, pricing comparisons, competitor analysis, sales forecasts, addressable market — include real, verifiable, currently-pullable market data with citations. Don't lean on training-data pattern-matching alone.

**Why:** User caught me giving IP-transfer valuation numbers that were derivation-heavy and inference-driven, then asked "show your work." They flagged as a positive that real-time data is valuable to them ("when it comes to real time data, that's perfect"). Their tolerance for confident-sounding reasoning chains without verifiable grounding is low — same instinct that informs `feedback_cosmetic_pass_pattern.md`: surface-level plausibility hides defects.

**How to apply:**
- Use WebSearch + WebFetch to pull live signals before answering: GitHub stars, subreddit subscriber counts, public revenue (IndieHackers, OpenSourceFunding), Acquire.com active listings, public pricing pages, recent forum threads showing pain.
- Cite specific URLs and numbers in the response.
- Distinguish data-grounded claims (live URL or numeric source) from inference (reasoning chains that derive from data).
- If a specific claim cannot be grounded, label it as "inference" or "extrapolation" — never present it as fact.
- Applies to all market-shaped questions, not just LSS — also Wraith, future products, hiring/comp questions, and any "what would happen if" demand modeling.

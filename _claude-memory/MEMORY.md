<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

- [Wraith Project](project_wraith.md) — C2 detection framework: manifold-based detection, deception, neutralization, evidence
- [Wraith Paper v1 Published](project_wraith_paper.md) — Zenodo DOI 10.5281/zenodo.19561081 (2026-04-13) — priority established
- [User Profile](user_jparmenter.md) — J. Parmenter, independent security researcher, Wraith author
- [User Background](user_background.md) — non-academic; Wraith originated from being personally targeted by real C2; no research network
- [Naming feedback](feedback_naming.md) — don't prefix unrelated scripts/files with "wraith_"; reserve for the detection engine
- [Linux Security Suite](project_lss.md) — commercial product: CIS hardening + audit + rollback. Landing page approved; CLI productionization next.
- [LSS v0.1 Review & Hardening Plan](project_lss_v01_review.md) — 2026-04-21 brutal review found XSS, shell injection, CIS drift; tracks fix phases.
- [LSS v0.5.0 Ship State](project_lss_v0_5_ship_state.md) — 2026-04-28 — v0.5.0 committed + tagged at 6adc374; 206 ctrls / 172 auto-fix; 6 BLOCKERs caught in pre-ship QA; awaiting smoke test + gh push + Gumroad
- [LSS state-loss bug 2026-05-01](project_lss_state_loss_2026_05_01.md) — `.git` missing from active LSS source; landing page never tracked; recovery plan inside; supersedes ship-state's "working tree clean" claim
- [LSS session 2026-05-01](project_lss_2026_05_01_session.md) — implemented v1.1 path-resolver (HTML → user home); edits on disk; pending git recovery + changelog + editable install
- [Cosmetic-pass bug class](feedback_cosmetic_pass_pattern.md) — hunt for fixes that write config X while the system reads Y or doesn't reload; highest-risk hidden defect class in LSS-shaped tools
- [No Google services](feedback_no_google.md) — use Proton email `blckgrndntional313proton.me@proton.me`; never the Gmail in env metadata.
- [Name attribution](feedback_name_attribution.md) — keep real name off project artifacts unless legally required (LICENSE OK, commits/pyproject not).
- [Kali Live Setup](project_kali_live_setup.md) — Chromebook + Kali Live + encrypted swap on internal eMMC
- [Security Audit 2026-04-22](project_audit_2026_04_22.md) — in-progress audit; LSS done (83%, 7 fails); next finding to discuss is 4.2.3 (world-readable logs)
- [Discussion pace](feedback_discussion_pace.md) — for audits/refactors: discuss findings one at a time, no batched tables of options
- [Meaningful jump principle](feedback_meaningful_jump.md) — frame hardening options by how big a step they force an attacker to take; recommend the real-escalation option, not just compliance
- [When overwhelmed, make the call](feedback_overwhelmed.md) — when user signals fatigue/confusion and says "just do what's right", drop the menu, choose conservatively, execute, explain after
- [Ask before acting](feedback_ask_first.md) — pause for explicit yes before system-changing commands; prior approval doesn't extend to next logical step
- [Preview apt remove cascades](feedback_apt_remove_preview.md) — never `apt-get remove -y` on Kali without first showing the dependency cascade (ldap-utils incident)
- [Kali Training App v2](project_kali_training.md) — embedded-terminal rebuild with command-validated lessons; Module 9 (Nmap) ported, 9 more to go
- [Debloat: preinstalled ≠ bloat](feedback_debloat_banking.md) — confirm before removing finance/utility apps; preload doesn't mean unused (burned Chime/SoFi/Cleo)
- [Superclaude](project_superclaude.md) — meta-project at /home/kali/projects/superclaude: author .md files to make Claude more effective on revenue-focused work
- [Home reorg 2026-04-24](project_home_reorg_2026_04_24.md) — canonical paths post-sweep; supersedes older path claims in project_lss/wraith/audit memories
- [Sintax](project_sintax.md) — CLI tutor: `sintax --tutor <program>` opens an LLM REPL that decodes Linux flags in plain English. Gemini default, Anthropic optional.
- [Don't soften after disclosures](feedback_disclosure_throttle.md) — heavy/personal shares are context for the work, not requests for therapy mode; stay in working rigor
- [Product philosophy: latent knowledge](feedback_product_philosophy.md) — commercial output should make the buyer say "I always knew that but didn't know I knew it"; surface tacit problems, solve so the answer feels inevitable
- [Real market data in market answers](feedback_market_data_grounding.md) — for valuation/demand/pricing questions, pull live data (GitHub stars, subreddit counts, IndieHackers, Acquire.com) and cite — don't lean on training-data heuristics alone
- [Answer length calibration](feedback_answer_volume.md) — default to short, direct answers + 2-4 inline numbers; reserve methodology dumps for when explicitly asked "show your work"
- [Phones — fogo + cancun, suspected compromise 2026-04-30](project_phones_compromise_2026_04_30.md) — both unlocked Moto phones treated as compromised; flash-stock pipeline lives under 01-Scripts-and-Tools/{Fogo,Cancun}-Forensics

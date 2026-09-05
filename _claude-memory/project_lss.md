---
name: The Linux Security Suite (LSS)
description: Commercial product — CIS-aligned Linux hardening tool with audit, remediation, rollback, signed reports. Sold one-shot at premium pricing.
type: project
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

**Product:** The Linux Security Suite — one-command audit + harden + rollback + printable report for Debian/Ubuntu/Kali servers (RHEL/Rocky in v1.1). Aligned to CIS Benchmark.

**Parent brand:** undecided. User considered "Nexus Digital Solutions" (`.com` taken since 2005), "THINK!DIGITAL" (punctuation problem, `.com` taken), "Nexxus" (collides with the major hair-care brand — recommended against). Decision deferred — product can ship without parent brand resolved.

**Domain:** `linuxsecuritysuite.com` confirmed available as of 2026-04-13. Not yet registered.

**Pricing ladder (premium positioning, user-approved direction):**
- Solo: $149 — single host, 12mo updates
- Pro: $499 — up to 25 hosts, lifetime updates  ← featured tier
- Enterprise: $1,499 — unlimited hosts, source-available, 1hr audit-day call
- Optional white-glove add-on: +$3,500

**Why this product:** User has 80% of it built already — `audit.sh` (8.9 KB), `audit-output.txt` (36 KB report), and live CIS hardening already applied to his own box (pwquality minlen=14, login.defs hardened, sysctl 99-lockdown.conf, PAM stack modified, /etc/shadow.bak from same hardening run). Productionizing existing work, not building from scratch.

**Why:** User wants fastest path to revenue at high quality, with confirmed market need. Linux hardening for VPS/indie-hacker/small-agency ops is a validated wedge — buyers exist on r/selfhosted, r/homelab, r/devops, IndieHackers, Lobsters. Free GitHub CIS scripts have no rollback/report/updates → that's the differentiator.

**How to apply:** When user returns to this project, default actions are: (1) productionize `audit.sh` into proper CLI with subcommands (audit/harden/rollback/report), (2) build the rollback journal layer (the killer feature), (3) HTML/PDF report generator, (4) signed-release pipeline (cosign), (5) Gumroad listing + license-key check. Landing page already exists at `/home/kali/lss-landing/index.html` and is approved by user — don't redesign without reason.

**Landing page design decisions (locked in, research-backed — don't relitigate):**
- Palette: deep navy (#070b14) + electric blue accent (#5b9eff). Mint reserved for semantic "PASS" only, never brand.
- Hero copy: problem-led ("Your server is one default away from a breach"), not feature-led.
- Feature blocks: each headline names a pain, body resolves it (Evil Martians 100-page study finding).
- No fake testimonials. Founder/credibility block stands in until real buyers exist.
- Final CTA: "make it big and loud" + risk-reversal microcopy.

**Do NOT yet add:** customer logos, testimonials, star counts, download metrics — slots reserved for real data after first buyers.

**Status as of 2026-04-13:** Landing page v1 complete and approved at `/home/kali/lss-landing/index.html`.

**Status as of 2026-04-21 (verified on disk):** Python package built at `/home/kali/lss/lss/`. CLI v0.1.0 runs. All 204 CIS controls registered across 19 modules in `lss/controls/` (filesystem, filesystem_perms, file_perms, mounts, kernel, network, firewall, services, ssh, auth, pam, logging, audit_rules, cron, banners, boot, gdm, users, misc, extras). Subcommands wired: `audit`, `harden`, `rollback`, `report`, `list`, `help-all`. Rollback journal, registry, distro detection, colored/JSON output, HTML report all present.

**Why:** Productionization of original `audit.sh` (still at `/home/kali/audit.sh`, 8.9 KB) is complete on the code side.

**How to apply:** Don't rebuild controls — they're done. Next gaps for shipping (in order): (1) `pyproject.toml` with entry point so `pip install .` produces an `lss` command, (2) `README.md` + `LICENSE`, (3) license-key check wired to Gumroad webhook, (4) cosign-signed release pipeline, (5) smoke tests, (6) Gumroad listing. Code is done, shipping wrapper isn't.

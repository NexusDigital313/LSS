<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

# Linux Security Suite (LSS) — landing page design brief

You're designing the marketing page(s) for **LSS**. Job #1: show **exactly what LSS does** — clearly, honestly, beautifully. Don't add capabilities it doesn't have, and don't dress it up as more than it is.

---

## What LSS does (this is the whole product — represent this, nothing more)
LSS is a command-line tool that **audits, hardens, and rolls back a Linux server against ~206 CIS-aligned security controls — from one command, with a printable report.**

- **Audit** — scan the box, score it, list every control as pass / fail / manual.
- **Harden** — apply the fixes. **167 of the ~206 controls auto-fix (~81%);** the rest are audit-only with exact remediation steps (the high-risk, site-specific ones it deliberately won't change for you).
- **Roll back** — every change is backed up and journaled, so any fix (or a whole run) can be undone instantly. *This is the part free scripts don't have.*
- **Report** — a clean, signed HTML report: verdict scorecard, fix-these-first list, before/after delta. A real deliverable you can keep or hand to a client.
- **Safe by default** — dry-run preview, per-control interactive approval, backup-before-modify; lockout-prone fixes (firewall / SSH) are flag-only so it can't strand you.
- **Platforms** — Debian / Ubuntu / Kali today; RHEL / Rocky next.
- **One-time purchase** — Personal **$149** · Commercial **$399** · optional **+$49/yr** for updates.

## The one line it should land
> **Lock down your server without locking yourself out.**

Fear → control: *your box is exposed* → *one command hardens it* → *and every change is reversible.*

## The bar: match the field's best — and make the operator proud
**The reference set is modern developer-infrastructure & security tooling, not enterprise-security vendors.** Aim for the craft level of the brands this audience already respects — **Tailscale, Fly.io, HashiCorp, 1Password, Vanta, Sentry, Grafana, Sysdig/Falco, Wiz**: confident dark UIs, real product screenshots, restrained palettes, precise type, obvious engineering care. Avoid **both** ditches — the Gartner-deck enterprise look (stock photos of people pointing at dashboards, shields, "synergy") *and* the script-kiddie hacker look (matrix, hoodies). The sweet spot is **"elite craft tool, built by someone who clearly does this too."**

This is the emotional target that matters most here: **the people who harden Linux for a living are the invisible ones holding the line — the page should make them proud.** It should read as a mark of competence, never a crutch. Concretely:
- **Treat the operator as the expert, not a noob being rescued.** Copy respects their skill — the tool *amplifies a pro*; it never "makes security easy for dummies." Don't condescend, ever.
- **Craft in the tool = pride for the user.** The terminal output and the report must look genuinely *excellent* — something they'd screenshot, post, or hand a client and feel proud represents *their* work. The report is a deliverable they put their name behind; design it like one.
- **The screenshot test:** if a senior engineer wouldn't want this on their screen in front of a client, it's wrong. Make it something they'd be proud to be *seen* running.
- Navy + electric-blue (below) lives in this family (Linear / Vercel / Tailscale dark territory) — execute it at *that* level of polish: generous space, crisp monospace, subtle motion, zero stock imagery.

## Audience & tone
- **Who:** VPS operators, indie hackers, self-hosters / homelabbers, small agencies, devops / sysadmins running their own Linux boxes. Technical, budget-aware, burned before.
- **Tone:** calm, competent, trustworthy. This is *infrastructure* security — the buyer is trusting it not to break production. Convey **reliability and rigor**, not flash. Quiet authority — sound like a senior sysadmin who's done this 500 times, not a startup.
- **Feeling to evoke:** *"I always knew my server was exposed — I just didn't know I knew it."* Surface the latent danger, then make the fix feel inevitable. Frame each hardening by **how big a step it forces an attacker to take**, not by compliance-checkbox language.

## Make rollback the hero (the differentiator)
Anyone can run a CIS audit. The reasons people *pay*, in order:
1. **Rollback journal** — every fix backed up and reversible (`rollback --last`, by run, or per-control). The safety net free scripts don't have. **Feature it.**
2. **Safe by default** — dry-run, interactive approval, backup-before-modify, flag-only on lockout-prone fixes.
3. **Auditor-grade report** — the signed HTML deliverable.
4. **Maintained** — controls track the CIS benchmark; optional updates.

## Be precise (this audience checks)
~206 controls, **167 auto-fixable**, the rest audit-only with exact remediation. **Don't overclaim** — no "fixes everything in one click," no "100% secure / unhackable." Hardening raises the attacker's cost; say *that*, honestly. Precision is what earns this crowd.

## Page structure (one strong landing; extra pages optional)
1. **Hero** — problem-led headline (e.g. *"Your server is one default away from a breach."*), the one-command promise, primary CTA, paired with **real product output** as the visual.
2. **The stakes** — the exposure, concretely: default SSH, no firewall, weak PAM, unaudited sudo.
3. **How it works** — the loop: **audit → harden → rollback → report**, with rollback's safety net at the center.
4. **Why not a free script** — honest comparison: rollback, safe-by-default, report, maintenance.
5. **See the report** — preview the auditor-grade HTML report (scorecard, fix-these-first, before/after delta) with real, deterministic sample data.
6. **Pricing** — Personal $149 / Commercial $399 / +$49/yr, one-time.
7. **Final CTA** — big and loud, with risk-reversal microcopy.

## Visual direction
- **Modern dark developer-infrastructure aesthetic** (the field's best, above). Recommended palette: deep **navy `#070b14`** + **electric-blue accent `#5b9eff`**; **green reserved for the semantic PASS** state only; amber / red for WARN / FAIL in report visuals.
- **Show the real product output.** The redesigned terminal scan + verdict scorecard and the HTML report are the strongest possible assets — feature authentic-looking product output over abstract illustration. Rendered samples live in `~/Projects/LSS/_design/` (scan / before / after / sample-report).
- **Type:** clean technical sans for copy; **monospace for terminal output, control IDs (`5.3.2`), and the score** — it should read as a real tool.
- **Restraint:** dark space, one clear focal point per section, calm hierarchy. Trustworthy beats exciting.

## Avoid
- **Cyber clichés:** matrix rain, hoodie hacker, padlock-as-logo, glowing skulls, binary wallpaper, threat-map globes, stock "people pointing at dashboards."
- **Fabricated proof:** no fake testimonials, customer logos, star counts, or download numbers — this audience smells it instantly and it kills trust.
- **Overclaiming / "unhackable."**

## Fixed facts
- **Product name:** Linux Security Suite / **LSS**.
- **Platforms:** Debian / Ubuntu / Kali now; RHEL / Rocky in v1.1.

## Headline / copy bank (problem-led, flat, confident — adapt)
- "Your server is one default away from a breach."
- "Hardening you can undo."
- "Lock down your box without locking yourself out."
- "CIS hardening, with a rollback for when you need it."
- "Audit. Harden. Roll back. One command, one report."
- "Free scripts harden your server. They don't un-harden it when something breaks."

**Default to restraint.** A calm, dark, precise page that *shows the real tool* will out-convert anything glossy with this crowd.

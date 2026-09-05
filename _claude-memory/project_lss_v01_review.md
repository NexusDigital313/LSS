---
name: LSS v0.1 Review and Hardening Plan
description: 2026-04-21 brutal review of LSS v0.1 found critical security and correctness flaws. Tracks the work to bring it to genuine production quality.
type: project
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

**Decision (2026-04-21):** Raise LSS to the quality standard the product *should* meet, not the standard our marketing claims. Landing page edited later to match the real product. No corner-cutting on the engineering pass.

**Critical findings from review (must-fix in v0.1.1):**
1. XSS in `lss/report.py:49-54` — hostname + detail strings interpolated into HTML with no escaping. A security tool that produces XSS-vulnerable reports is unsellable.
2. Shell injection in `lss/rollback.py:66` and `lss/controls/audit_rules.py` — `shell=True` with f-string interpolated values. Undo strings stored across all fix functions need to be refactored from shell strings to `[argv]` lists.
3. iptables rules in `lss/controls/firewall.py` not persisted via `iptables-save` — vanish on reboot.
4. Audit rules in `lss/controls/audit_rules.py:66-180` only register `arch=b64`. CIS Debian 12 requires `arch=b32` variants too on mixed systems.
5. ~30 control IDs use 4-level nesting (`1.1.1.1`) where official CIS Debian 12 v1.0.0 uses 3-level (`1.1.1`). Some `extras.py` controls are mislabeled as CIS but are custom — must move to `LSS-xxx` namespace.

**High-severity findings:**
6. Mount remount in `mounts.py:77-89` strips existing options — must merge instead of replace.
7. Journal writes in `lib/journal.py:19-31` not atomic — partial write + symlink swap risk.
8. Rollback in `rollback.py:53-56` overwrites manual edits silently — needs mtime check.
9. Harden with no-op produces phantom `run_id` printed but no journal written — confusing UX, breaks `rollback --last`.
10. No `--dry-run`. Service disables (dovecot/postfix/apache) silently break customer production.

**Quantitative reality verified:**
- 204 unique control IDs, 0 dupes, 0 controls without a check function — the structure is sound.
- **79 of 204 controls (39%) are audit-only** — no fix function. Landing page "fix it in twelve minutes" claim is overstated; many controls can only be flagged.
- 102 subprocess calls; multiple `except: pass` blocks across kernel/network/filesystem/pam/logging/audit_rules.
- Zero tests.

**Plan / phases (executing in this order):**
- Phase 1: Security of the tool itself — XSS fix, shell-injection refactor (undo as argv list). ✅ DONE 2026-04-22
- Phase 2: CIS correctness — firewall persistence, b32 audit rules, ID reconciliation. ✅ MOSTLY DONE (firewall + b32 done; ID reconciliation deferred — most IDs are actually CIS-correct, ~6 in extras.py are custom and need LSS-xxx namespace later).
- Phase 3: Safety — mount merge, atomic journal, rollback mtime check, `--dry-run`, harden no-op fix, destructive-fix warnings. ✅ DONE 2026-04-22
- Phase 4: Quality — distro-aware skip, sshd `Match` block awareness, syslog audit log, exception handling cleanup, `--json` console suppression. ⏳ DEFERRED (medium-priority, not blocking sales).
- Phase 5: Smoke tests. ✅ 7 smoke tests pass (registry/journal/rollback/report/CLI/dry-run + a regression test that proves rollback refuses to execute legacy shell-string undos).
- Phase 6: Bump version to v0.2.0 ✅; landing page reconciliation ⏳ (user wants to do separately).

**Completion summary 2026-04-22 (v0.2.0 → v0.3.0):**
- 0 shell-string undos remain across the entire codebase (all 50 sites converted to argv lists)
- 0 `shell=True` calls in controls/ or rollback.py
- All 204 controls still register, no duplicates, every control has a check function
- New shared libs: `lss/lib/sysctl.py`, `lss/lib/sshd.py`, `lss/lib/syslog.py`
- New backup mechanism: `journal.backup_file(path)` — uses module-level current-run context set by `harden.py`
- Rollback engine refuses legacy shell-string undos and warns the operator (regression-tested)

**v0.3.0 additions (2026-04-22 second pass):**
- CIS ID reconciliation: `5.4.1.5` → `5.4.1.4` (correct CIS Debian 12 v1.0.0 numbering); custom controls renamed to `LSS-xxx` namespace (LSS-001 crypto-policy, LSS-002 securetty, LSS-003 dotfile PATH check)
- Registry sort key handles non-numeric IDs without raising
- New `skip` status path: counted separately, doesn't affect score, rendered with grey `-` symbol; LSS-001 uses it when no crypto-policy file exists
- `lss audit --json` now suppresses all rich console output → clean parseable JSON on stdout (decorative output goes to stderr only)
- Atomic latest-symlink swap in `_save_results` (same fix as journal had)
- `lss/lib/syslog.py` — best-effort `LOG_AUTHPRIV` logger; harden + rollback now emit `harden start/fix/complete` and `rollback start/complete` events for forensic trail
- `lss/lib/sshd.py:setting_in_global_scope(key)` — distinguishes global vs Match-scoped sshd settings; PermitRootLogin now warns when value is correct only via Match block
- `distro.detect()` now caches; `is_debian_family()` / `is_rhel_family()` shorthand helpers
- 14 smoke tests (was 7), all passing — added: CIS ID corrections, LSS namespace, sort key, skip rendering, JSON mode, sshd Match scope, syslog no-raise
- `pyproject.toml` now has `[dev]` optional deps (`pip install lss[dev]` → pytest + build)
- `.github/workflows/release.yml` — keyless cosign signing on `v*.*.*` tag push; SHA256SUMS; auto-publish to GitHub Releases

**Known gaps not yet fixed (deferred — none block v0.3.0 ship):**
- Per-control unit tests (engine has 14 smoke tests; ~204 per-control tests would need test scaffolding)
- sshd Match-scope warning currently only on PermitRootLogin (helper exists for the rest)
- License-key gate (Gumroad webhook) — blocked on Gumroad listing
- Landing page Buy CTAs are `href="#"` — blocked on Gumroad URLs
- LICENSE is a defensible placeholder, not attorney-drafted EULA — fine for v0.3 beta, advisable to upgrade before high-tier sale

**How to apply:** Engine is solid v0.3.0. Wheel + sdist at `/home/kali/lss/dist/lss-0.3.0-{whl,tar.gz}`. Cosign workflow ready — push a `v0.3.0` tag to a GitHub repo to trigger signed release. Next priorities: (1) you create 3 Gumroad products → I wire URLs + license-key gate, (2) per-control tests during v0.3.x as time permits.

**v0.4.0 additions (2026-04-22 third pass — "do everything I can without your two items"):**
- License-key gate stub at `lss/lib/license.py`. Currently `BOOTSTRAP_MODE = True` (permissive with one-time eval notice). To enforce: replace the three `REPLACE-WITH-*-SLUG` strings in `GUMROAD_PRODUCT_IDS` with real Gumroad product permalink slugs and flip `BOOTSTRAP_MODE = False`. Calls Gumroad's license verify API (`https://api.gumroad.com/v2/licenses/verify`). Supports `--license-key`, `LSS_LICENSE_KEY` env var, `/etc/lss/license.key` fallback.
- `launch/wire-gumroad-urls.sh` — once you have the 3 Gumroad URLs, run this script with the URLs as args and it does the find/replace on `lss-landing/index.html` (with `.bak` backup).
- Bash + zsh shell completions in `completions/`.
- SECURITY.md (private disclosure + cosign verification), CONTRIBUTING.md (no `shell=True`, backup-before-modify rules), SUPPORT.md (community vs commercial tiers).
- GitHub issue templates (bug, feature, security redirect), PR template, Dependabot config.
- `.github/workflows/ci.yml` — pytest on Python 3.10–3.13 + Bandit static analysis + wheel install smoke test.
- `examples/sample-audit-report.html` — 47KB synthetic-data report (deterministic seed, 116 pass / 33 warn / 44 fail / 11 skip, score 60%) for buyer preview.
- `tests/test_per_control.py` — auto-generated parameterized tests (5 tests × ~204 controls = ~1020 cases). **Total: 1012 passing, 22 skipped.**
- Build: `lss-0.4.0-py3-none-any.whl` + `lss-0.4.0.tar.gz` in `/home/kali/lss/dist/`.

**Git status:** `/home/kali/lss/` is a git repo with 3 commits, author "Linux Security Suite <blckgrndntional313proton.me@proton.me>". Ready to push to GitHub.

**User's two unblocked items (NOT done — they need to do these):**
1. `sudo apt install gh -y && gh auth login` — then me: `gh repo create + git push + git tag v0.4.0`
2. Create 3 Gumroad products (Solo/Pro/Enterprise) + send me the URLs — then me: run `launch/wire-gumroad-urls.sh`, replace `GUMROAD_PRODUCT_IDS` slugs in `lss/lib/license.py`, flip `BOOTSTRAP_MODE = False`, ship v0.4.1.

**Email/identity decisions:**
- Project email: `blckgrndntional313proton.me@proton.me` (Proton). Never `nightshade55858@gmail.com` (the Claude env metadata Gmail).
- Git commit author: "Linux Security Suite" (project name, not personal name).
- LICENSE copyright still names "J. Parmenter" because the user explicitly carved out the legal-ownership case.

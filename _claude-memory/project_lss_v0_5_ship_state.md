---
name: LSS v0.5.0 ship state (2026-04-28)
description: Current shippable state of the Linux Security Suite — committed, tagged, artifacts built, awaiting external steps (gh push, domain, Gumroad, smoke test) before launch
type: project
originSessionId: 8d32d660-ddb0-44eb-9842-bede868e8f90
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

**As of 2026-04-28**, LSS v0.5.0 is committed, tagged, and packaged. Working tree is clean. The release is in a ship-ready state pending external steps (none of which are technical work — they're things the user must do themselves or with my drafting).

## Repository state
- Path: `/home/kali/00-Active-Products/LSS/Source/lss/`
- Branch: `main`, working tree clean
- HEAD = v0.5.0 tag = commit `6adc374` ("Pre-ship QA pass 2: close 4 more cosmetic-pass class bugs + ship test plan")
- 6 commits added since v0.4.0:
  - `3d028a6` Release v0.5.0 — 85% auto-fix coverage, interactive harden, report delta
  - `84ed2a0` docs: update README to reflect v0.5.0 final coverage
  - `179c64e` docs: add sample before/after delta report for buyer preview
  - `dc5f2b4` Pre-ship QA: tighten 5.3.2, harden interactive flow, fix delta-report edge cases
  - `84a72fe` docs/launch: fix wire-gumroad-urls.sh stale path, correct README section count
  - `6adc374` Pre-ship QA pass 2: close 4 more cosmetic-pass class bugs + ship test plan
- No remote configured. `gh repo create` + `git push --tags` is the launch step that fires the cosign signing workflow.

## Coverage
- **206 controls** total (was 204) across 11 sections, 20 Python files
- **172 auto-fix** (83.5%)
- **34 audit-only** (16.5%, intentionally — partition layout, GRUB edits, AppArmor enforce, account-state decisions, evidence-destruction risks, site-specific policies, big-hammer actions, PAM stack edits, and forensic recommendations)
- New LSS-extra controls in this release: **LSS-004** (AppArmor service condition-skip on Debian/Kali Live+persistence — unique-to-LSS detection), **LSS-005** (forensic-grade user execve auditing beyond CIS 4.1.13)

## New CLI features
- `lss harden --interactive` (`-i`) — per-control y/N approval gate; default N (skip); TTY check (stdin AND stdout); EOF aborts the run with exit 1; Ctrl-C journals partial state and exits 130; `--interactive` and `--dry-run` are mutually exclusive (errors with exit 2 if both passed).
- `lss report --baseline <path>` — before/after delta. Adds Before/After/Change columns and a delta-summary block (Fixed / Improved / Regressed / Still failing / Unchanged). Schema validation, KeyError-safe on malformed JSON, cross-host warning.

## Tests
- 1023 passing, 21 skipped — same on every QA pass
- Per-control parameterized tests + smoke + regression test for legacy shell-string undo refusal

## Bugs caught and fixed during pre-ship QA (all cosmetic-pass class)
A pattern emerged: fixes that **write config X but the system reads config Y or never reloads**, leaving LSS reporting `pass` while the policy isn't actually enforced. This is the most dangerous bug class in the product because it ships looking correct. Six instances were caught and closed:
1. **5.3.3 (password reuse)** — wrote `remember=5` to pwquality.conf; pam_pwquality doesn't process that option. Reverted to audit-only with precise remediation note.
2. **5.3.2 (faillock)** — accepted faillock.conf content alone as `pass` even when pam_faillock wasn't in the auth stack. Tightened check to require uncommented module in stack.
3. **GDM `_dconf_write`** — ignored return code of `dconf update`. On hosts without dconf-cli, keyfile got written but compiled db was never regenerated → all 1.8.x GDM controls cosmetically passed. Now raises if dconf binary missing or update fails.
4. **4.1.1.3 (auditd log size)** — wrote `/etc/audit/auditd.conf` but never reloaded auditd. File change had no effect on running daemon. Now invokes `service auditd reload` after the write.
5. **4.1.1.2 (auditd running) partial-failure** — silently returned partial rollback set if `enable` succeeded but `start` failed. Now raises explicitly. Falls back to `service auditd start` on RHEL.
6. **pkg.py NEEDRESTART_MODE missing** — `_NONINTERACTIVE_ENV` replaced the entire process environment. On Ubuntu 22.04+, `apt install` hangs on out-of-band needrestart prompt until 5-minute timeout. Now inherits `os.environ` and adds `NEEDRESTART_MODE=a`, `APT_LISTCHANGES_FRONTEND=none`, `LC_ALL=C.UTF-8`.

## Build artifacts (verified)
- `/home/kali/00-Active-Products/LSS/Build/lss-0.5.0-py3-none-any.whl` (96K)
- `/home/kali/00-Active-Products/LSS/Build/lss-0.5.0.tar.gz` (88K)
- `/home/kali/00-Active-Products/LSS/Build/SHA256SUMS` (regenerated and `sha256sum -c` clean)
- v0.4.0 artifacts kept alongside

## Documents added this cycle
- `PRE_LAUNCH_TEST_PLAN.md` — concrete 5-min smoke checklist for a fresh Debian 12 host, including targeted regression checks for every BLOCKER-class bug we just fixed
- `examples/sample-audit-report-with-delta.html` — synthetic 17-control before/after preview for buyers (24% → 76% score; 10 fixed, 1 regressed, 6 unchanged)
- `collaboration-principles.md` at `/home/kali/03-Meta/Superclaude/` — distilled working principles for future sessions
- Memory pointers: this file, `feedback_cosmetic_pass_pattern.md`, `feedback_disclosure_throttle.md`, `feedback_product_philosophy.md`

## Test USB (ephemeral, may not survive reboot)
- `/dev/sdc` (SanDisk 3.2Gen1, 57.3 GB) flashed with `debian-live-12.13.0-amd64-standard.iso`
- Three partitions: `sdc1` (1.5G iso9660 boot) + `sdc2` (4.7M EFI) + `sdc3` labeled `LSS-FILES` (55.8G vfat)
- `sdc3` contains: `lss-0.5.0-py3-none-any.whl`, `lss-0.5.0.tar.gz`, `SHA256SUMS`, `PRE_LAUNCH_TEST_PLAN.md` — all SHA-verified
- The 57G drive's prior contents were rsync'd to `/run/media/kali/android/from-USB-57G-2026-04-28/` on the 1 TB drive (5.1 GB / 27,174 files, byte-exact MATCH) before wipe

## What's left (entirely external/operational, no engineering blocking)
1. **Smoke test** on the Debian 12 USB — boot it, run `PRE_LAUNCH_TEST_PLAN.md`. ~30 min.
2. **`sudo apt install gh && gh auth login`** on Kali, then I run `gh repo create` + `git push` + `git push --tags`. The cosign-signing workflow (`.github/workflows/release.yml`) auto-fires on the v* tag push.
3. **Register `linuxsecuritysuite.com`** (~$12). Was confirmed available 2026-04-13 per old memory; verify before paying.
4. **Deploy landing page** to Cloudflare Pages or Netlify (free static hosting). Source: `/home/kali/00-Active-Products/LSS/Landing-Page/lss-landing/index.html`.
5. **Create 3 Gumroad products** (Solo $149 / Pro $499 / Enterprise $1499). User must do this; send me the URLs.
6. **Wire URLs + flip license gate** — I run `launch/wire-gumroad-urls.sh <SOLO> <PRO> <ENT>` (now path-resolves correctly post-reorg), replace `REPLACE-WITH-*-SLUG` strings in `lss/lib/license.py`, flip `BOOTSTRAP_MODE = False`, build and push v0.5.1 tag.
7. **First launch** — one post on r/selfhosted (drafted by me, posted by user under their handle, comments replied to by user).

## Known caveats / deferred work
- **Launch posts in `launch/`** are v0.3-era story drafts (reference 204 controls, 79 audit-only, "fixed in v0.3.0"). Coherent as a brutal-review story, stale as v0.5 launch material. Need rewrite for the new pitch.
- **Original `examples/sample-audit-report.html`** is from v0.4 era; doesn't include LSS-004/005. The `-with-delta.html` variant is the v0.5 buyer preview.
- **LICENSE** is a defensible placeholder, not attorney-drafted EULA. Per prior memory, advisable to upgrade before high-tier sales (Pro/Enterprise).
- **Per-control transitive dependency rollback** (apt) — install rollback removes the named package but not autoremove dependencies. Snapshot-and-diff dpkg approach planned for v0.5.1.
- **Full PAM stack auto-fix for 5.3.3** — deferred to v0.5.1 as its own subsystem (pam-auth-update profile + authselect feature management + cross-distro safety).
- **6.1.10/6.1.11/6.1.13 SUID/world-writable/unowned scans** still time out in some environments (per old audit memory) — not addressed in v0.5.

## Working pattern reminders for future sessions
- LSS uses `RollbackEntry(action, undo: list[list[str]], path, backup)` exclusively. Zero `shell=True` in fix code; regression test enforces it.
- Backup-then-modify discipline: every file edit must call `journal.backup_file(path)` before writing.
- The cosmetic-pass class bug is the highest-risk hidden defect type — see `feedback_cosmetic_pass_pattern.md`.

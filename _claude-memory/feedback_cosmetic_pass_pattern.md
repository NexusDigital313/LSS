---
name: Hunt the cosmetic-pass bug class in any LSS-shaped tool
description: When reviewing LSS (or similar config-management/hardening) fixes, actively hunt for the "writes config X but the system reads/uses Y" pattern — it's the highest-risk hidden defect class
type: feedback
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

**Rule:** When reviewing or writing LSS auto-fix functions (or any similar tool that audits + remediates system configuration), actively hunt for the *cosmetic-pass* bug class. Six instances were caught in v0.5.0 pre-ship review, suggesting it's a population-level pattern, not isolated.

## The pattern

A fix function:
1. Writes a config file or sets a value somewhere.
2. The corresponding `check` function reads the file or value back, finds it, and returns `pass`.
3. **But the system component (daemon, kernel, PAM stack, dconf db, ...) that should *enforce* the policy doesn't actually read that file/value, or doesn't reload to pick up the change.**
4. LSS reports compliance success. The customer believes their machine is hardened. Nothing is enforced.

This is the most dangerous bug class because it ships looking correct. A failing fix is loud (red, traceback, customer reports it). A cosmetic-pass fix is silent (green, customer believes it's working, finds out only during an actual incident).

## Specific subpatterns observed in v0.5

- **Wrong file:** writes `remember=5` to pwquality.conf, but `pam_pwquality.so` doesn't process that option (pam_pwhistory does). Fix: either write to the right file, or document audit-only.
- **Right file but module not loaded:** writes faillock.conf with `deny=5`, but `pam_faillock.so` isn't in the PAM auth stack. Fix: check the consuming module is active before declaring pass.
- **Daemon reload missing:** writes `/etc/audit/auditd.conf` with `max_log_file=32`, but auditd reads its config only at startup. Running daemon ignores the change. Fix: trigger reload (`service auditd reload`) and verify success.
- **Compiled cache not rebuilt:** writes a dconf keyfile, but the binary db at `/etc/dconf/db/<name>` isn't regenerated because `dconf update` returned nonzero (or dconf-cli wasn't installed). GDM reads the db, not the keyfile. Fix: run `dconf update` and check return code.
- **Partial-failure silent return:** `enable` succeeds, `start` fails, fix returns the entries it managed to record and the caller treats it as success. Fix: raise on partial failure so the harden engine surfaces it.
- **Environment stripped:** subprocess env replaces (rather than inherits) `os.environ`. Missing `NEEDRESTART_MODE` causes Ubuntu 22.04+ apt to hang on out-of-band needrestart prompt. Fix: always inherit `os.environ` and layer overrides.

## How to apply this in review

For every auto-fix function under `lss/controls/`, ask in order:
1. **What config file or system state does this write to?**
2. **What component is supposed to enforce the policy?** (daemon, kernel module, library, PAM stack module, compiled cache, etc.)
3. **Does that component actually read the thing we wrote?** Verify against the man page, binary symbols (`strings ... | grep`), or vendor docs — never against assumption.
4. **Does the change require a reload/recompile/service restart to take effect?** If yes, does the fix do that and check it succeeded?
5. **Is the consuming component present and active on the host?** (Module installed? Service running? In the right config stack?) If not, writing the file is cosmetic.
6. **What does the corresponding `check` function look at?** If it reads the file we wrote and the system reads something else, the check will lie.

If any answer is "no" or "unverified", the fix has a high probability of being cosmetic-pass class.

## Why this matters

A security tool that says "you're hardened" when you aren't is worse than no tool at all — the customer makes operational decisions based on the false report. This is the single biggest threat to the LSS commercial value proposition. Every cosmetic-pass bug shipped is a future "your tool said we passed but we got pwned" support ticket.

## Reference

Bugs caught and closed via this lens, all in `project_lss_v0_5_ship_state.md`:
5.3.3, 5.3.2, GDM dconf reload, auditd config reload, auditd partial-failure, pkg.py NEEDRESTART_MODE.

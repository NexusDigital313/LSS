---
name: Security Audit In Progress (2026-04-22)
description: Active comprehensive security audit on Kali Live system; tracks LSS findings already addressed and what's still queued for one-at-a-time discussion
type: project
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

Started comprehensive security audit + lockdown on user's Kali Live system 2026-04-22. Working through findings one at a time per user pacing preference.

**LSS audit complete:** 83% (170/204 controls passing), 7 fails, 27 warnings.
- LSS source: `/home/kali/LSS - Source Code and Git Repo (for development work)/lss/`
- The `lss` shell alias is broken (points to nonexistent `/home/kali/lss`); use the long path or fix the alias.
- Audit JSON saved at: `/var/log/lss/audit-20260423T011240Z.json`
- Session working dir: `/home/kali/audit-2026-04-22/`

**Already addressed this session:**
- ✅ 1.9 — Package upgrades (377 pkgs upgraded; kernel held back; Google Chrome purged + apt sources removed)
- ✅ 4.2.3 — World-readable logs stripped. Implementation: `/usr/local/sbin/log-perms-harden` (find /var/log -type f -perm /o+rwx, exempts exact filenames `wtmp`/`btmp`/`lastlog` only — NOT `wtmp.*` glob, which incorrectly matched `wtmp.db`). Driven by `log-perms-harden.service` (oneshot) + `log-perms-harden.timer` (OnBootSec=2min, OnUnitActiveSec=1h, Persistent=true). Persists via encrypted overlay (sda3). Result: 21→2 world-readable files (wtmp + lastlog, both utmp-group convention). User chose to strip `wtmp.db` (systemd userdb cache) — non-root `last` now requires sudo.
- ✅ 3.5.2.2 — FALSE POSITIVE. UFW provides loopback ACCEPT in `ufw-before-input` rule 1 AND `ufw-user-input` rule 1, plus spoofed-127/8 DROP in `ufw-user-input` rule 2. LSS scanner only checks literal INPUT chain and doesn't recurse into ufw-* sub-chains. Functionally verified with `ping 127.0.0.1`. **Bonus finding:** IPv6 fully disabled at kernel (all three `disable_ipv6` sysctls = 1) — any future IPv6-specific CIS checks are N/A.
- ✅ 2.1.1 — Was technically a false positive (systemd-timesyncd was running) but user opted to UPGRADE for threat model: replaced timesyncd with `chrony 4.8` configured for NTS (RFC 8915). Sources: `time.cloudflare.com` + `nts.netnod.se` (two independent operators, both authenticated). Config at `/etc/chrony/chrony.conf` (default backed up to `chrony.conf.dist`); `noclientlog` + `ntsdumpdir /var/lib/chrony` + `makestep 1.0 3` + `rtcsync`. Verified: `chronyc -N authdata` shows NTS Mode active, NAK=0, cookies cached. systemd-timesyncd auto-removed by apt conflict.
- ✅ 5.4.5 — TMOUT set to 900s (readonly) via `/etc/profile.d/tmout.sh` (2026-04-28). Readonly prevents in-shell unset.
- ✅ 3.3.x log_martians — Both `net.ipv4.conf.{all,default}.log_martians = 1` via `/etc/sysctl.d/60-cis-log-martians.conf` (2026-04-28). Applied live with `sysctl --system`.
- ✅ 1.6.3 — Real finding (not false positive). Debian's `apparmor.service` ships with `ConditionPathExists=!/run/live/overlay/work` which made it skip on Live boots — including this Live+encrypted-persistence setup. **Fix:** systemd drop-in at `/etc/systemd/system/apparmor.service.d/override.conf` with empty `ConditionPathExists=` to wipe the inherited skip. **Bonus cleanup:** purged `isc-dhcp-server` (was in `rc` state with broken `<dhcpd.d>` include in its profile). **Result:** 1 → 49 profiles in enforce mode (promoted 38 safe complain→enforce: traceroute/ping/transmission/avahi/dnsmasq/samba/syslog/sbuild/etc.). **Kept in complain (would risk lockout/desktop break):** Xorg, unprivileged_userns, unix-chkpwd, plasmashell, plasmashell//QtWebEngineProcess. **76 still unconfined by Debian's design** — those are name-only stubs for browsers/Electron apps (firefox, brave, chrome, vscode, code, Discord, slack, signal-desktop, 1password, etc.) — Debian deliberately ships permissive `flags=(unconfined)` profiles assuming app-internal sandboxing is enough. AA cannot give the meaningful jump for these without custom profiles or a wrapper sandbox.

**LSS scanner improvements to log (post-audit):**
- Recurse into UFW/iptables sub-chains when checking for required rules (3.5.2.2 missed the rule because it lives in a sub-chain)
- Recognize `systemd-timesyncd` as a valid time-sync service (2.1.1 only checked for `chrony`/`ntp`)
- Detect Debian Live+persistence systems and warn that `apparmor.service` is condition-skipped (1.6.3 root cause)

**New findings discovered DURING this audit (queue for discussion):**
1. **Browser & Electron sandboxing** — natural follow-on to 1.6.3. Firefox, Brave, Chrome, VSCode, Discord, Slack, Signal, 1password are all unconfined. Real options: Firejail wrapper (easiest), Bubblewrap (manual but flexible), or switch to Flatpak versions (built-in sandbox via bwrap). For user's threat model (real C2 targeting, password manager exposure), this is the highest-value remaining hardening lever.

**Remaining critical findings (queue order for discussion):**
- (none from LSS — all critical findings addressed)

**Remaining high findings:**
- 6.1.9 / 6.1.10 / 6.1.11 / 6.1.13 — SUID/SGID/world-writable/unowned scans timed out in LSS, need manual rerun
- 1.5.7 — unprivileged userns enabled (tradeoff: disabling breaks Chrome/Firefox sandbox, podman rootless, bubblewrap, flatpak, snap — needs user input)
- 5.3.3 — password reuse not limited (PAM `remember` parameter)
- 3.5.4 — iptables rules not persistent across reboot
- LSS-003 — `kali:.profile` flagged for unsafe PATH entries
- 1.3.2 — AIDE not periodically scheduled

**Acceptable / N/A given Live system:**
- Most "not separate partition" warnings (1.1.3–1.1.14) — Live uses squashfs+overlay
- 1.4.2 / 1.4.3 (grub.cfg not found) — Live boot doesn't use GRUB
- 2.3.5 (ldap-utils installed) — legitimate pen-test tool
- 4.2.2.1 (no rsyslog) — using journald, fine
- 6.2.9 (`nobody` home `/nonexistent`) — that's correct for `nobody`

**Decisions deferred:**
- Kernel update (6.16.8 → 6.19.11): apt held it back. Won't apply on Live boot without USB remaster — separate decision after audit.
- Manual audit phase (network state, processes, persistence mechanisms, recent file modifications, indicators of compromise) — NOT YET STARTED. Will run after LSS findings are worked through.
- Lockdown plan (firewall, USB lockdown, SSH config, kernel hardening beyond current state) — after audit complete.
- Physical security plan for the Chromebook (firmware, recovery mode, debug interfaces) — after lockdown plan.

**Cleared as benign during this audit:** `/home/kali/cobalt_beacon.bin` is a Wraith detection test fixture — ASCII strings (`GET /pixel.gif`, `Host: c2.evil.com` placeholder, `\\.\pipe\MSSE-1234-server`, CS Malleable C2 keywords) plus 5 trailing bytes of pseudo-shellcode. No real C2 address, no working shellcode. Safe to leave in place; could be renamed to something like `tests/fixtures/cs_strings_sample.bin` for clarity (per user's naming feedback, do NOT prefix `wraith_`).

**How to apply:** When user returns to resume the audit, the next finding is **4.2.3 (world-readable logs)**. Read this whole file before assuming the queue order — they may have addressed items between sessions.

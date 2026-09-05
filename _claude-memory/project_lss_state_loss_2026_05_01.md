---
name: LSS state-loss bug — .git missing from active source, landing page never tracked
description: 2026-05-01 — diagnosed why LSS work keeps "vanishing" between sessions. Persistence works; .git directories are getting stripped. Concrete recovery plan inside.
type: project
originSessionId: 06a7e308-6840-4d0f-afb8-25ada4057619
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

**Diagnosis (2026-05-01):** User reports work disappears between sessions ("finished 10 times", "files don't save", "landing page got destroyed"). It is NOT user error and NOT persistence failure. Persistence is healthy — files saved during a session are present at the next read. The bug: **`.git` directories are being stripped from active project trees**, so commit history becomes unreachable even though working-tree files remain.

**Concrete state at time of diagnosis:**
- Persistence: `/dev/mapper/sda3` ext4, mounted at `/run/live/persistence/sda3/`, healthy. Overlay `/` writes land here.
- `/home/kali/00-Active-Products/LSS/Source/lss/` — working tree present (with my 2026-05-01 edits) — **NO `.git`**. Per memory `project_lss_v0_5_ship_state.md` this dir had HEAD at `6adc374` / tag `v0.5.0` with 6 commits past v0.4.0 on 2026-04-28. That history is no longer reachable from this dir.
- `/home/kali/00-Active-Products/LSS/Source/lss.v050-backup/` — has `.git`. The historical backup. Probably the only place v0.5.0 commit graph still lives.
- `/home/kali/00-Active-Products/LSS/Landing-Page/lss-landing/` — **never `git init`'d**. No history exists for any of the landing-page changes the user is upset about. No way to revert without an external backup.
- `/home/kali/00-Active-Products/Sintax/` — has `.git`. Reference point that something in workflow CAN preserve `.git`.

**Suspected cause (unproven):** something in workflow does `cp -r` / `rsync` / sweep that drops dotfiles. The 2026-04-24 home-reorg sweep is a candidate. Has happened more than once.

**Why this matters:** "Why won't anyone pay for this" frustration is partly downstream of this bug — the user has been re-finishing the same product because they can't trust state. Fix this and the "10 times finished" feeling resolves with it.

**Recovery plan progress:**
1. ~~Read-only diff `Source/lss/` vs `Source/lss.v050-backup/`~~ — ✅ resolved by step 2.
2. ~~Reattach git history~~ — ✅ done in a prior session 2026-05-01. `Source/lss/.git` present, HEAD = `c6a50d7` = tag `v1.0.0`, working tree clean.
3. ~~`git init` the landing page~~ — ✅ done 2026-05-01 17:12. Initial commit `c0e6bd6` covers the approved `index.html`. Author: Proton address per `feedback_no_google.md`. Pre-existing change history is unrecoverable; current file matches the 2026-04-24 approved HTML.
4. **`gh repo create` + `git push --tags`** — ⚠️ STILL PENDING. Requires `sudo apt install gh && gh auth login` (interactive). Until this lands, all LSS state lives only on the Kali Live USB. **This is the durable fix; everything else is mitigation.**
5. **Recurring backup** — ⚠️ NOT YET. Until step 4 lands, manual off-device backups (e.g., self-emailed tarballs of the bundle) are the stopgap. A bundle exists at `/tmp/lss-v1.0.0-bundle-2026-05-01.tar.gz` (787K, SHA256 `a391073e...`) and was prepped for self-email on 2026-05-01.

**Until step 4 lands, treat all LSS work as ephemeral.** Don't claim "finished" before push-to-remote. The user has gotten burned by this multiple times — be especially careful not to imply that landing-page or other unpushed work is "safe" or "saved" when it isn't.

**Supersedes:** `project_lss_v0_5_ship_state.md` claim of v0.5.0 as HEAD. Current HEAD is v1.0.0 on Source/lss.

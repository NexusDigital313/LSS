---
name: /home/kali canonical structure (post full sweep 2026-04-24)
description: Final organized directory layout. 92 → 29 root items. Supersedes all prior path claims in other project memories.
type: project
originSessionId: 86dc5f66-6e64-42eb-9e7e-4c0fed00e41f
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

Full professional reorganization completed 2026-04-24. Root went 92 → 61 → 40 → **29 items**.

## Top-level layout (numbered categories)

```
/home/kali/
├── 00-Active-Products/          (mode 700)
│   ├── LSS/
│   │   ├── Source/              (git repo, v0.4.0)
│   │   ├── Build/               (wheel + sdist ready for Gumroad)
│   │   ├── Landing-Page/        (approved HTML for linuxsecuritysuite.com)
│   │   └── Launch-Kit/          (empty — preserved per user)
│   ├── Wraith/
│   │   ├── Source/              → symlink to protected dir at root
│   │   └── Other-Files/         (all non-protected wraith consolidated here)
│   ├── Kali-Academy/            (Kali Training v2 — see project_kali_training.md for current module count)
│   └── Nexus/                   (Vite+Node app, possibly LSS dashboard — untouched)
│
├── 01-Scripts-and-Tools/
│   ├── Shell-Scripts/           (hardening, privacy, monitoring)
│   └── Fogo-Forensics/          (device flash/wipe/forensics)
│
├── 02-Research-and-Compliance/
│   ├── Compliance-Scripts/      (was COMPLIANCE SCRIPTS, 1.7G — untouched)
│   └── Fedora-Workflows/        (reorged: Proton/, PCAP/, Scripts/, System/, Google/, Claude Sessions/, _Archive/, Gumroad/, offline-ops/, forge-backup/, LICENSE)
│
├── 03-Meta/
│   └── Superclaude/             (decision framework .md files for revenue work)
│
├── 04-Archive/                  (categorized)
│   ├── Android-Data/            (Android, Android (1), Android Debug Bridge, Android system Dump april 5)
│   ├── Claude-Skills-Stale/     (heif .skill files)
│   ├── Device-Logs/             (bugreport, motorola-debloat-logs)
│   ├── LSS-Artifacts/           (audit-2026-04-22)
│   ├── LSS-Predecessors/        (LSS - Old Audit Scripts)
│   ├── Misc/                    (ce, _to-sort, Documents-and-Reference, stray python __init__/__pycache__)
│   ├── Old-Device-Data/         (Files, FS)
│   └── Old-Projects/            (Kali-Training-v1-Electron, cluade-stuff, Calduesession, January-Zips)
│
├── 05-Secure-Backup/
│   └── active-products-backup-2026-04-24.7z   (5.0G, AES-256, filename-encrypted, mode 600)
│
├── Wraith - Source Code and Main Codebase (Python package)/    [PROTECTED — DO NOT MOVE OR EDIT]
│
├── [Linux user dirs]            Desktop, Documents, Documents (1), Downloads, Download, Download (1),
│                                Music, Pictures, Public, Templates, Videos, Audiobooks×3, Alarms×2,
│                                DCIM×2, Notifications, Android Phone Backup, Encrypted Keys
│
└── qterminal_bookmarks.xml      (config, left at root — qterminal may use this path)
```

## Security posture applied

- All category dirs (00–05): mode 700 (owner only), files 600
- Protected Wraith source: mode 700
- 5.0G encrypted backup: `/home/kali/05-Secure-Backup/active-products-backup-2026-04-24.7z`
  - Archive contains: 00-Active-Products, 01-Scripts-and-Tools, 03-Meta, protected Wraith source
  - Cipher: AES-256 with encrypted headers (-mhe=on)
  - Password **not stored on disk** — user must preserve separately
  - Integrity verified: 14,260 files / 2,215 folders, CRC OK

## Caveats / known gaps

- **3 `__pycache__` dirs under `00-Active-Products/LSS/Source/lss/`** are root-owned from prior `sudo`-run LSS executions. User `kali` can't chmod them without sudo. 7z skipped them (bytecode only — regenerates on first import). Consider: `sudo chown -R kali:kali /home/kali/00-Active-Products/LSS/Source/` when convenient.
- **`04-Archive/LSS-Predecessors/restore_1775760930.log`** also root-owned — same issue.
- Personal-media dirs with duplicate names (`Audiobooks (1)`, `DCIM (1)`, etc.) left untouched per user's "skip personal" rule.

## Deleted in the course of reorg

- Empty dirs: iso's, CHROMEOS, Wraith (empty scaffold, not source), Wraith Zips 2, files (1), files(1), files (2), Fedora (empty top-level), Installers and Distro ISOs, _Archive/media
- Personal data exports: Your Follows.csv, Your Liked Content.csv, Your local followed places.csv, watch-history (1).html
- Root-owned suspicious files: `: News` (user trashed), `mint-xfce.iso` (0 bytes, deleted via sudo)

## How to apply

- **This memory supersedes** any path claims in `project_lss.md`, `project_lss_v01_review.md`, `project_wraith.md`, `project_audit_2026_04_22.md`. Those memories have stale paths.
- Canonical code: `/home/kali/00-Active-Products/LSS/Source/lss/` (the wheel is at `.../LSS/Build/`)
- Canonical Wraith codebase: still at `/home/kali/Wraith - Source Code and Main Codebase (Python package)/` (protected). Accessible via symlink at `/home/kali/00-Active-Products/Wraith/Source`.
- Root-level item count is now the discipline target — keep ≤29; if it drifts up, retriage into `04-Archive/`.

---
name: Kali Training App (v2 rebuild)
description: Embedded-terminal training app with command-validated lessons. Replaces the 2024 static-text artifact.
type: project
originSessionId: 3d151677-f820-44ed-bf6b-9c6786b2f551
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

**What it is:** Electron app at `/home/kali/Kali Training v2 (embedded terminal, lesson validation)/kali-training-v2/`. Split-pane UI: lesson text on the left, real PTY (bash via node-pty) on the right. Lessons validate by matching the typed command against a regex AND optionally the PTY output against a second pattern, then auto-advance. Not a sandbox — user is on their real Kali host, lab dir is `/tmp/kali-training/module-<id>/`.

**Why this architecture:** User specifically wanted embedded terminal; tried before, hit the technical wall. Chose this over quiz-only (Path A) and full-VM-per-module (Path C). Everyone-already-has-the-tools-on-Kali is the simplifying assumption.

**Canonical path (post-reorg):** `/home/kali/00-Active-Products/Kali-Academy/kali-training-v2/`

**What's built (v0.2.0, 2026-04-24):**
- Secure Electron main (contextIsolation: true, sandbox: false, preload via contextBridge; strict CSP)
- `node-pty` PTY manager in main process, one PTY per webContents
- `xterm.js` Terminal component with FitAddon, uses callback refs so long-lived PTY sees current lesson's handleCommand (caught the stale-closure bug before it shipped)
- Lesson DSL in `src/lessons/schema.js`: `{ id, title, brief, goal, expected (RegExp|fn), outputMatch, hint, success }`
- `scripts/test-regexes.mjs` — 140 positive/negative cases across 55 lessons, all passing
- **5 modules ported, 55 lessons total:**
  - Module 3 (Linux Fundamentals, 16 lessons): pwd/ls/cd/cat/grep/chmod/ps/pipes/wc
  - Module 4 (File System Navigation, 11 lessons): find/locate/which/du/df/proc
  - Module 5 (Package Management, 10 lessons): apt update/list/search/show, apt-cache policy, apt-get install -s (simulated — never mutates real system), dpkg -l/-L/-S
  - Module 6 (Info Gathering, 10 lessons): whois/dig/host/nslookup/traceroute/curl against example.com and scanme.nmap.org
  - Module 9 (Nmap Mastery, 8 lessons): scanme.nmap.org scans from -sn through -oA

**Safety convention for system-state modules:** app runs on user's real host, so install/remove/upgrade lessons use `-s`/`--simulate` only. Established in Module 5 — apply same rule if Module 7/10 ever need package installs.

**What's NOT built:**
- Modules 1 (Intro), 2 (Install), 7 (Metasploit), 8 (Burp), 10 (Exploitation) — placeholder disabled rows in sidebar.
- Module 7 will need DVWA/Metasploitable target infrastructure — separate engineering work.
- Module 8 (Burp) is GUI-driven; may need different validation (screenshots? outcome-based?).
- Module 1/2 are conceptual; may need multiple-choice support in the DSL (currently only command-regex).
- Landing page / packaging / signing — not yet relevant.

**How to run:** `npm start` from the project dir (builds webpack + launches electron). Requires a display.

**How to apply:**
- When porting other modules: copy `module9-nmap.js`, swap target + commands + regex. `SUDO_OPT` helper in that file makes `sudo` optional on non-root commands.
- When adding a module, also add it to the MODULES array in `src/App.jsx` and remove its placeholder row from the disabled list.
- When the user wants to revive Module 7 (Metasploit), plan to ship docker-compose for DVWA/vulhub as a separate optional step.

**Stale artifact:** the 2024 static-text version was moved to `/home/kali/04-Archive/Old-Projects/Kali-Training-v1-Electron/` during the 2026-04-24 reorg. Do not treat it as a reference — the Electron config there is insecure (`nodeIntegration: true, contextIsolation: false`) and the "mark complete" UX is self-attestation only.

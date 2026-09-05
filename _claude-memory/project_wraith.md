---
name: Wraith C2 Detection Framework
description: J. Parmenter's manifold-based C2 detection framework — fully implemented at /home/kali/wraith/, all 8 phases complete, 77 tests passing
type: project
originSessionId: 28a40676-dc20-41c3-ba90-78352e47352e
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

Wraith Cloak is J. Parmenter's (contact@ironbred.io) C2 detection framework, described in an academic paper (wraith_paper.pdf at /home/kali/wraith_paper.pdf). The core innovation is using OS-level telemetry manifold distance to detect C2 implants regardless of evasion techniques.

**Why:** No vendor offers the full detect -> deceive -> neutralize -> collect evidence loop. The deception technology market is ~$2.5B (2025) growing to ~$5.5B by 2030. The paper proposes a falsifiable experiment using blind dual-layer validation (Cohen's kappa + permutation testing).

**How to apply:** This is the user's original research and IP. Project lives at `/home/kali/wraith/` (11,099 lines, 55 Python files, 77/77 tests passing). All 8 phases complete:
- Phase 0: Restructure + unified types
- Phase 1: Layer 1 (FFT beacon, JA3/JARM, YARA, DNS/DGA, PCAP, process monitor)
- Phase 2: Layer 2 (eBPF telemetry + autoencoder + EVT thresholding)
- Phase 3: Blind dual-layer validation (Cohen's kappa + permutation tests)
- Phase 4-6: Deception (honeytokens/decoys/breadcrumbs), Neutralization (memory forensics + DNS sinkhole), Evidence (CASE/UCO + chain of custody)
- Phase 7-8: FastAPI dashboard + full CLI integration

**CLI:** `python3 -m wraith.wraith {scan,dir-scan,pcap,baseline,train,deception,monitor,dashboard,validate,interactive,test}`. Full snapshot at `/home/kali/WRAITH_SNAPSHOT.md`. Tarball backup at `/home/kali/wraith-2.0.0.tar.gz`.

**Dependencies installed for Wraith:** scikit-learn, joblib (everything else was on Kali by default).

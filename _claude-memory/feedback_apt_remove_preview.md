---
name: Preview apt remove cascades on Kali before executing
description: Never run `apt remove -y` on Kali without first showing the dependency cascade — removing one package can pull out pentest tools via meta-packages
type: feedback
originSessionId: f789893c-a430-4adf-979c-d4b4f0d2ebb9
---

<!--
  Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
  Proprietary and Confidential.

  Unauthorized reproduction, copying, modification, distribution,
  redistribution, publication, reverse engineering, decompilation, or
  disassembly of this file, in whole or in part, via any medium, is
  strictly prohibited without explicit prior written authorization.
-->

On Kali, never run `apt-get remove -y <pkg>` on a first pass. Always run without `-y` (or `apt-get -s remove` for simulate) to show the cascade, then get explicit approval before proceeding.

**Why:** 2026-04-24 — during an LSS audit cleanup I ran `apt-get -y remove ldap-utils` to fix CIS 2.3.5. That cascaded into removing `enum4linux`, `legion`, `patator`, `kali-linux-default`, and `kali-linux-headless` because ldap-utils is a hard Depends of multiple pentest tools and the meta-packages chain from there. The user didn't authorize any of those removals.

**How to apply:** For any package removal on a Kali system — especially anything touching tools, libraries, or common pentest dependencies — first run the command without `-y`, capture the "The following packages will be REMOVED:" list, show it to the user, and wait for confirmation. This overrides convenience flags for speed. The `kali-linux-default` meta-package in particular pulls down huge swaths of tooling.

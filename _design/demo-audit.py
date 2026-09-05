# Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
# Proprietary and Confidential.
#
# Unauthorized reproduction, copying, modification, distribution,
# redistribution, publication, reverse engineering, decompilation, or
# disassembly of this file, in whole or in part, via any medium, is
# strictly prohibited without explicit prior written authorization.

"""Live demo of the LSS streaming audit UX over the REAL 206-control set.

Pulls every registered control from the registry and streams it with
representative (synthesized) results. The real checks probe Linux internals and
can't run on macOS, but this is the exact banner_fade + stream_scan UI that
`sudo lss audit` shows on a Debian box — at full 206-control scale.
"""
import time

import lss.audit  # noqa: F401 — importing registers all 206 control modules
from lss.lib.registry import get_controls
import lss.lib.output as o

CONTROLS = [c for c in get_controls() if c.check is not None]


def synth(ctrl):
    """Deterministic, realistic-looking status for a control (no real probing)."""
    h = sum(ord(ch) for ch in ctrl.id) % 100
    if ctrl.fix is None:                       # audit-only controls
        return ("manual", "needs manual review") if h % 3 == 0 else ("pass", "")
    if h < 72:
        return ("pass", "")
    if h < 84:
        return ("fail", "not configured")
    if h < 93:
        return ("warn", "weak / non-compliant setting")
    return ("manual", "review before applying")


def main():
    o.banner_fade(subtitle=f"Scanning {len(CONTROLS)} controls · read-only")
    counts = {"pass": 0, "warn": 0, "fail": 0, "manual": 0, "skip": 0}

    def check(ctrl):
        time.sleep(0.012)                      # visible streaming without dragging 206 out
        s, d = synth(ctrl)
        counts[s] += 1
        return s, d

    o.stream_scan(CONTROLS, check)
    o.print_summary(counts["pass"], counts["warn"], counts["fail"],
                    skips=0, manuals=counts["manual"],
                    host_label="CIS Debian 12 Server", hostname="deb-prod-01")
    o.print_section_breakdown([{"section": c.section, "status": synth(c)[0]} for c in CONTROLS])
    o.print_next_steps(counts["fail"], counts["manual"],
                       report_uri="file:///root/lss-audit-deb-prod-01.html")


if __name__ == "__main__":
    main()

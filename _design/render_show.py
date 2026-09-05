# Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
# Proprietary and Confidential.
#
# Unauthorized reproduction, copying, modification, distribution,
# redistribution, publication, reverse engineering, decompilation, or
# disassembly of this file, in whole or in part, via any medium, is
# strictly prohibited without explicit prior written authorization.

"""Showcase render: real output.py functions, authentic control names,
realistic synthesized statuses (a believable Debian-box posture)."""
import os, itertools
import lss.list_controls  # noqa
from lss.lib.registry import get_controls
import lss.lib.output as out
from rich.console import Console
from rich.terminal_theme import MONOKAI

rec = Console(record=True, force_terminal=True, color_system="truecolor", width=96)
out.console = rec

DEFANGED = {"3.5.2.1", "LSS-002", "5.6", "1.1.15", "4.1.16"}
MANUAL_DETAIL = {
    "3.5.2.1": "set default-deny by hand AFTER allowing SSH (lockout risk)",
    "LSS-002": "trim /etc/securetty by hand, keep your serial consoles",
    "5.6":     "add pam_wheel with your real admin group (sudo/wheel)",
    "1.1.15":  "blacklist usb-storage by hand — not on USB-booted hosts",
    "4.1.16":  "add `-e 2` last, then reboot (irreversible until then)",
}
WORSE = {"network", "logging", "ssh", "kernel"}
FAILD = itertools.cycle([
    "not configured", "disabled — should be on", "permissions too open",
    "value below CIS minimum", "rule not present", "module not blacklisted",
])
good = itertools.cycle(["pass", "pass", "pass", "pass", "pass", "warn", "fail", "pass", "pass", "pass"])
bad = itertools.cycle(["fail", "pass", "fail", "warn", "pass", "fail", "pass", "warn", "fail", "pass"])

results, counts = [], {"pass": 0, "warn": 0, "fail": 0, "manual": 0, "skip": 0}
for c in get_controls():
    if c.check is None:
        continue
    if c.id in DEFANGED:
        st, d = "manual", MANUAL_DETAIL[c.id]
    else:
        st = next(bad) if c.section in WORSE else next(good)
        d = next(FAILD) if st == "fail" else ("advisory — review" if st == "warn"
             else "requires operator review" if st == "manual" else "")
    results.append({"id": c.id, "title": c.title, "section": c.section,
                    "level": c.level, "status": st, "detail": d})
    counts[st] += 1

p, w, f, m, s = counts["pass"], counts["warn"], counts["fail"], counts["manual"], counts["skip"]
out.print_banner_art()
out.print_summary(p, w, f, s, manuals=m, host_label="Debian 12", hostname="prod-web-01")
out.print_section_breakdown(results)
out.print_fails_table(results)
out.print_manuals_table(results)
out.print_next_steps(f, m, report_uri="file:///home/op/.local/share/lss/reports/report-20260603.html")

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "after_show.svg")
rec.save_svg(path, title="lss audit", theme=MONOKAI)
print(f"counts: pass={p} warn={w} fail={f} manual={m} skip={s}")
print(f"wrote {path}")

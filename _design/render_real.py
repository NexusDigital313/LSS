# Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
# Proprietary and Confidential.
#
# Unauthorized reproduction, copying, modification, distribution,
# redistribution, publication, reverse engineering, decompilation, or
# disassembly of this file, in whole or in part, via any medium, is
# strictly prohibited without explicit prior written authorization.

"""Render the REAL new audit output (runs actual checks) to an SVG screenshot."""
import os
import lss.list_controls  # noqa: register all controls
from lss.lib.registry import get_controls, CheckResult
import lss.lib.output as out
from rich.console import Console
from rich.terminal_theme import MONOKAI

rec = Console(record=True, force_terminal=True, color_system="truecolor", width=96)
out.console = rec  # redirect module console to recorder

results = []
counts = {"pass": 0, "warn": 0, "fail": 0, "manual": 0, "skip": 0}
for c in get_controls():
    if c.check is None:
        continue
    try:
        r = c.check()
    except Exception as e:
        r = CheckResult("fail", f"check error: {e}")
    results.append({"id": c.id, "title": c.title, "section": c.section,
                    "level": c.level, "status": r.status, "detail": r.detail})
    counts[r.status if r.status in counts else "fail"] += 1

p, w, f = counts["pass"], counts["warn"], counts["fail"]
m, s = counts["manual"], counts["skip"]

out.print_banner_art()
out.print_summary(p, w, f, s, manuals=m, host_label="Debian 12", hostname="prod-web-01")
out.print_section_breakdown(results)
out.print_fails_table(results)
out.print_manuals_table(results)
out.print_next_steps(f, m, report_uri="file:///home/op/.local/share/lss/reports/report-20260603.html")

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "after_real.svg")
rec.save_svg(path, title="lss audit", theme=MONOKAI)
print(f"counts: pass={p} warn={w} fail={f} manual={m} skip={s}")
print(f"wrote {path}")

# Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
# Proprietary and Confidential.
#
# Unauthorized reproduction, copying, modification, distribution,
# redistribution, publication, reverse engineering, decompilation, or
# disassembly of this file, in whole or in part, via any medium, is
# strictly prohibited without explicit prior written authorization.

"""Generate a sample HTML report from realistic mock data using the real report.py."""
import os, itertools
import lss.list_controls  # noqa
from lss.lib.registry import get_controls
from lss.report import write_html_report
from pathlib import Path

DEFANGED = {"3.5.2.1", "LSS-002", "5.6", "1.1.15", "4.1.16"}
MD = {
    "3.5.2.1": "set default-deny by hand AFTER allowing SSH (remote-lockout risk)",
    "LSS-002": "trim /etc/securetty by hand; keep your serial consoles",
    "5.6": "add pam_wheel with your real admin group (sudo on Debian, wheel on RHEL)",
    "1.1.15": "blacklist usb-storage by hand — never on a USB-booted host",
    "4.1.16": "add `-e 2` last, then reboot (irreversible until reboot)",
}
WORSE = {"network", "logging", "ssh", "kernel"}
FAILD = itertools.cycle(["not configured", "disabled — should be enabled",
    "permissions too permissive", "value below CIS minimum", "rule not present"])
good = itertools.cycle(["pass", "pass", "pass", "pass", "pass", "warn", "fail", "pass", "pass", "pass"])
bad = itertools.cycle(["fail", "pass", "fail", "warn", "pass", "fail", "pass", "warn", "fail", "pass"])

controls, counts = [], {"pass": 0, "warn": 0, "fail": 0, "manual": 0, "skip": 0}
for c in get_controls():
    if c.check is None:
        continue
    if c.id in DEFANGED:
        st, d = "manual", MD[c.id]
    else:
        st = next(bad) if c.section in WORSE else next(good)
        d = next(FAILD) if st == "fail" else ("advisory — review" if st == "warn" else "")
    controls.append({"id": c.id, "title": c.title, "section": c.section,
                     "level": c.level, "status": st, "detail": d})
    counts[st] += 1

p, w, f, m, s = (counts[k] for k in ("pass", "warn", "fail", "manual", "skip"))
total = p + w + f + m + s
data = {
    "timestamp": "20260603T143200Z",
    "host": {"name": "Debian 12", "id": "debian", "family": "debian", "version": "12", "kernel": "6.8.0-45-generic"},
    "summary": {"pass": p, "warn": w, "fail": f, "manual": m, "skip": s, "total": total,
                "score": round(p / (p + w + f) * 100) if (p + w + f) else 0,
                "compliance_score": round(p / (p + w + f + m) * 100) if (p + w + f + m) else 0},
    "controls": controls,
}
out = Path(os.path.dirname(os.path.abspath(__file__))) / "sample-report.html"
write_html_report(data, output_path=out)
print(f"score={data['summary']['score']} pass={p} warn={w} fail={f} manual={m} skip={s}")
print(f"wrote {out}")

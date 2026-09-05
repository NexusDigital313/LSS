# Copyright (c) 2026 Jacob Douglas Parmenter. All Rights Reserved.
# Proprietary and Confidential.
#
# Unauthorized reproduction, copying, modification, distribution,
# redistribution, publication, reverse engineering, decompilation, or
# disassembly of this file, in whole or in part, via any medium, is
# strictly prohibited without explicit prior written authorization.

"""Render before/after mockups of `lss audit` output to SVG terminal screenshots.

Run: ~/.lss-venv/bin/python ~/Projects/LSS/_design/preview.py
Outputs: _design/before.svg, _design/scan.svg, _design/after.svg
"""
from __future__ import annotations
import os
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text
from rich.align import Align
from rich.rule import Rule
from rich import box
from rich.terminal_theme import MONOKAI

W = 94
OUT = os.path.dirname(os.path.abspath(__file__))

# ---- realistic mock audit data ------------------------------------------------
PASS, WARN, FAIL, MANUAL, SKIP = 128, 8, 40, 24, 6
TOTAL = PASS + WARN + FAIL + MANUAL + SKIP            # 206
HARDENED = round(PASS / (PASS + WARN + FAIL) * 100)   # 73

SECTIONS = [  # (label, passed, total)
    ("Filesystem",            18, 20),
    ("Kernel hardening",      12, 15),
    ("Network & firewall",     3, 12),
    ("Services",              10, 12),
    ("SSH server",             8, 11),
    ("Auth & password",       14, 19),
    ("Logging & audit",        9, 18),
    ("Users & groups",        12, 14),
    ("Cron",                   6,  7),
    ("Warning banners",        4,  4),
    ("Boot",                   5,  6),
]
TOP = [  # (status, id, title, action)
    ("fail",   "3.5.1",   "Firewall (nftables) not enabled",        "harden"),
    ("fail",   "5.2.4",   "SSH MaxAuthTries not set",               "harden"),
    ("fail",   "4.1.3",   "auditd not logging sudo usage",          "harden"),
    ("fail",   "1.1.2.1", "/tmp not a separate partition",          "harden"),
    ("fail",   "5.4.1.1", "Password expiration > 365 days",         "harden"),
    ("manual", "3.5.2.1", "iptables default-deny policy",           "manual · remote-lockout risk"),
    ("manual", "5.6",     "Restrict su to admin group",             "manual · su-lockout risk"),
]

# palette — ONE accent (cyan), status colors, grey for the rest
ACCENT = "bright_cyan"
C = {"pass": "spring_green3", "warn": "gold1", "fail": "red1", "manual": "orange1", "skip": "grey50"}
SYM = {"pass": "✔", "warn": "▲", "fail": "✘", "manual": "◐", "skip": "·"}


def hbar(frac: float, width: int, style: str) -> Text:
    f = max(0, min(width, round(frac * width)))
    t = Text()
    t.append("█" * f, style=style)
    t.append("░" * (width - f), style="grey35")
    return t


# ============================== AFTER: result screen ===========================
def render_after(rec: Console):
    # slim header
    head = Table.grid(expand=True)
    head.add_column(justify="left")
    head.add_column(justify="right")
    left = Text()
    left.append(" lss ", style=f"bold black on {ACCENT}")
    left.append("  Linux Security Suite", style="bold grey85")
    head.add_row(left, Text("v1.0.0", style="grey50"))
    rec.print(head)
    rec.print(Rule(style="grey30"))
    rec.print()

    # hero scorecard
    verdict = ("HARDENED", C["pass"]) if HARDENED >= 90 else \
              ("NEEDS WORK", C["warn"]) if HARDENED >= 70 else ("AT RISK", C["fail"])
    title = Table.grid(expand=True)
    title.add_column(justify="left"); title.add_column(justify="right")
    title.add_row(Text("SECURITY POSTURE", style="bold grey70"),
                  Text("prod-web-01 · Debian 12.5", style="grey50"))
    rec.print(title)
    rec.print()

    score = Text()
    score.append(f"  {HARDENED}%  ", style=f"bold {verdict[1]}")
    score.append_text(hbar(HARDENED / 100, 34, verdict[1]))
    score.append(f"   {verdict[0]}", style=f"bold {verdict[1]}")
    rec.print(score)
    rec.print(Text("  hardened score", style="grey50"))
    rec.print()

    tiles = Text("   ")
    for k, n in (("pass", PASS), ("warn", WARN), ("fail", FAIL), ("manual", MANUAL), ("skip", SKIP)):
        tiles.append(f"{SYM[k]} ", style=C[k])
        tiles.append(f"{n} ", style=f"bold {C[k]}")
        tiles.append(f"{k}    ", style="grey54")
    rec.print(tiles)
    rec.print()

    # by section
    rec.print(Text("  BY SECTION", style="bold grey70"))
    sec = Table.grid(padding=(0, 2)); sec.add_column(justify="left", style="grey70", min_width=20)
    sec.add_column(); sec.add_column(justify="right", style="grey58")
    for label, p, t in SECTIONS:
        frac = p / t
        style = C["pass"] if frac >= 0.9 else C["warn"] if frac >= 0.6 else C["fail"]
        sec.add_row(f"  {label}", hbar(frac, 18, style), f"{p}/{t}")
    rec.print(sec)
    rec.print()

    # top fixes
    rec.print(Text(f"  TOP FIXES", style="bold grey70"), Text(f" · {FAIL} auto-fixable", style="grey50"))
    fx = Table.grid(padding=(0, 2))
    fx.add_column(width=2); fx.add_column(style="bold grey82", min_width=9)
    fx.add_column(style="grey70", min_width=34); fx.add_column(justify="left")
    for st, cid, ttl, act in TOP:
        action = Text(f"→ {act}", style=ACCENT) if act == "harden" else Text(act, style="grey54")
        fx.add_row(Text(SYM[st], style=C[st]), cid, ttl, action)
    rec.print(fx)
    rec.print()

    # next block — the payoff
    nxt = Table.grid(padding=(0, 2))
    nxt.add_column(style=f"{ACCENT}", min_width=30); nxt.add_column(style="grey54")
    nxt.add_row(Text(" sudo lss harden --confirm", style=f"bold {ACCENT}"), "apply 40 fixes · every change reversible")
    nxt.add_row(Text(" sudo lss harden --dry-run", style=ACCENT), "preview the plan, change nothing")
    nxt.add_row(Text(" sudo lss rollback --last", style=ACCENT), "undo the last run instantly")
    rec.print(Panel(nxt, title="[bold grey85]NEXT[/]", title_align="left",
                    border_style="grey30", box=box.ROUNDED, padding=(1, 2)))
    rec.print(Text("  report → ~/.local/share/lss/reports/report-20260603.html", style="grey50"))


# ============================== SCAN: live frame ===============================
def render_scan(rec: Console):
    head = Table.grid(expand=True); head.add_column(justify="left"); head.add_column(justify="right")
    left = Text(); left.append(" lss ", style=f"bold black on {ACCENT}")
    left.append("  Linux Security Suite", style="bold grey85")
    head.add_row(left, Text("v1.0.0", style="grey50"))
    rec.print(head); rec.print(Rule(style="grey30")); rec.print()
    line = Text("  ")
    line.append("⠹", style=f"bold {ACCENT}")
    line.append("  Auditing  ", style="grey85")
    line.append_text(hbar(0.78, 30, ACCENT))
    line.append("  78%", style=f"bold {ACCENT}")
    rec.print(line); rec.print()
    rec.print(Text("     160/206 controls   ·   now: 5.2.4  SSH MaxAuthTries", style="grey54"))
    rec.print()
    live = Text("     ")
    for k, n in (("pass", 118), ("fail", 31), ("manual", 9)):
        live.append(f"{SYM[k]} {n} {k}    ", style=C[k])
    rec.print(live)


# ============================== BEFORE: current code ===========================
def render_before(rec: Console):
    import lss.lib.output as out
    out.console = rec  # redirect the module's console to our recorder
    out._section_idx = 0
    out.print_banner_art()
    out.print_host_info("Server", "prod-web-01", "6.8.0-45-generic", "14d 3h", 206)
    out.section_header("ssh")
    out.print_result("5.2.1", "Permissions on /etc/ssh/sshd_config", "pass")
    out.print_result("5.2.4", "SSH MaxAuthTries is set to 4 or less", "fail", "MaxAuthTries not set")
    out.print_result("5.2.5", "SSH IgnoreRhosts is enabled", "pass")
    out.print_result("5.2.11", "SSH root login is disabled", "warn", "PermitRootLogin prohibit-password")
    out.section_header("network")
    out.print_result("3.5.1", "A firewall package is installed", "fail", "no nftables/ufw")
    out.print_result("3.5.2.1", "iptables default deny policy", "manual", "remote-lockout risk — apply by hand")
    out.print_summary(PASS, WARN, FAIL, SKIP, MANUAL)
    results = [{"id": c, "title": t, "status": "fail", "detail": d} for (s, c, t, d) in
               [("", "3.5.1", "A firewall package is installed", "no nftables/ufw installed"),
                ("", "5.2.4", "SSH MaxAuthTries is set to 4 or less", "MaxAuthTries not configured"),
                ("", "4.1.3", "auditd logs sudo usage", "no -w /var/log/sudo rule present")]]
    out.print_fails_table(results)


def main():
    for name, fn in (("before", render_before), ("scan", render_scan), ("after", render_after)):
        rec = Console(record=True, force_terminal=True, color_system="truecolor", width=W)
        fn(rec)
        path = os.path.join(OUT, f"{name}.svg")
        rec.save_svg(path, title=f"lss audit  —  {name}", theme=MONOKAI)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()

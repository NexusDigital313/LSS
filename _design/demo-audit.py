"""Live demo of the LSS streaming audit UX — fade-in banner + streamed scan.

Uses representative Debian results (the real `sudo lss audit` runs the same
banner_fade + stream_scan code against live checks). Run via demo-audit.sh.
"""
import time
from dataclasses import dataclass
import lss.lib.output as o


@dataclass
class Ctl:
    id: str; title: str; section: str


DATA = [
    ("filesystem", "1.1.1.1", "Disable cramfs filesystem", "pass", ""),
    ("filesystem", "1.1.2.1", "Ensure /tmp is a separate partition", "pass", ""),
    ("filesystem", "1.1.8",   "Add noexec option to /dev/shm", "fail", "mounted without noexec"),
    ("filesystem", "1.1.9",   "Add noexec option to /tmp", "fail", "mounted without noexec"),
    ("filesystem", "1.4.1",   "Ensure bootloader password is set", "pass", ""),
    ("kernel", "1.5.1", "Ensure ASLR is enabled", "pass", ""),
    ("kernel", "1.5.3", "Restrict ptrace_scope", "pass", ""),
    ("kernel", "1.5.7", "Restrict unprivileged user namespaces", "manual", "breaks browser/rootless sandboxes — review per host"),
    ("services", "2.1.1",  "Ensure time synchronization is in use", "pass", ""),
    ("services", "2.2.2",  "Ensure Avahi server is not enabled", "pass", ""),
    ("services", "2.2.15", "Configure Postfix for local-only mail", "fail", "listening on all interfaces"),
    ("network", "3.1.1",   "Disable IP forwarding", "fail", "net.ipv4.ip_forward = 1"),
    ("network", "3.2.1",   "Disable send_redirects", "pass", ""),
    ("network", "3.3.1",   "Disable source-routed packet acceptance", "pass", ""),
    ("network", "3.5.2.1", "iptables default deny firewall policy", "manual", "set by hand AFTER allowing loopback + ESTABLISHED + SSH"),
    ("network", "3.5.3.1", "ip6tables default deny firewall policy", "manual", "set by hand AFTER allowing loopback + ESTABLISHED + SSH over IPv6"),
    ("logging", "4.1.1.1", "Ensure auditd is installed", "pass", ""),
    ("logging", "4.1.16",  "Make auditd configuration immutable", "manual", "requires reboot — enable deliberately"),
    ("logging", "4.2.1.1", "Ensure rsyslog is installed", "pass", ""),
    ("logging", "4.2.3",   "Ensure logfile permissions are configured", "warn", "/var/log/syslog is 0644"),
    ("ssh", "5.2.4",  "Set SSH LogLevel to VERBOSE", "pass", ""),
    ("ssh", "5.2.5",  "Set SSH MaxAuthTries to 4 or less", "pass", ""),
    ("ssh", "5.2.11", "Disable SSH root login", "fail", "PermitRootLogin is 'yes'"),
    ("ssh", "5.2.13", "Limit SSH to strong ciphers", "warn", "weak cipher available: aes128-cbc"),
    ("ssh", "5.2.20", "Set SSH idle timeout", "fail", "no ClientAliveInterval set"),
    ("auth", "5.3.2", "Configure pam_faillock lockout", "manual", "ships profile; enable with pam-auth-update"),
    ("auth", "5.4.1", "Set password expiry <= 365 days", "fail", "PASS_MAX_DAYS = 99999"),
    ("auth", "5.4.2", "Set minimum password age", "pass", ""),
    ("users", "6.2.1", "Ensure all passwords are shadowed", "pass", ""),
    ("users", "6.2.4", "Ensure root is the only UID 0 account", "pass", ""),
    ("users", "6.1.9", "Audit ungrouped files and directories", "warn", "3 ungrouped files in /opt"),
]

CTLS = [Ctl(d[1], d[2], d[0]) for d in DATA]
LUT = {d[1]: (d[3], d[4]) for d in DATA}


def slow_check(ctrl):
    # Simulate a real check's latency so the stream paces naturally.
    time.sleep(0.05)
    return LUT[ctrl.id]


def main():
    o.banner_fade(subtitle=f"Scanning {len(CTLS)} controls · read-only")
    counts = {"pass": 0, "warn": 0, "fail": 0, "manual": 0, "skip": 0}

    def check(ctrl):
        s, d = slow_check(ctrl)
        counts[s if s in counts else "fail"] += 1
        return s, d

    o.stream_scan(CTLS, check)
    o.print_summary(counts["pass"], counts["warn"], counts["fail"],
                    skips=counts["skip"], manuals=counts["manual"],
                    host_label="CIS Debian 12 Server", hostname="deb-prod-01")
    o.print_next_steps(counts["fail"], counts["manual"],
                       report_uri="file:///root/lss-audit-deb-prod-01.html")


if __name__ == "__main__":
    main()

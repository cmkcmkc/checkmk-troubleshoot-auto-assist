Topic cmk-agents. Use when: Agent communication and registration problems: "Check_MK service CRIT", empty agent output, timeouts, "cannot connect", "agent not responding", registration failed, TLS, cmk-agent-ctl, Windows/Linux/FreeBSD agents, agent updater/bakery deployment. Use for agent-based host connectivity and agent-output issues.

# Agent issues

Signals: "Check_MK service CRIT", "empty agent output", "timeout", "cannot connect",
"agent not responding", "registration failed", "TLS".

Priority data:
- Agent output: `cmk -d <hostname>` (site user) or GUI: Monitor > host > Check_MK service
  hamburger > Download agent output.
- Agent controller status: `cmk-agent-ctl status` (on the monitored host).
- Connection test screenshot: Setup > Hosts > Edit host > Save & run Connection Tests.
- Version >= 2.1: `cmk-agent-ctl dump` on the monitored host.
- Raw agent: Linux `sudo cmk-agent-ctl dump` (or legacy `check_mk_agent`);
  Windows `"C:\Program Files (x86)\checkmk\service\check_mk_agent.exe" test`.
- Agent log (plugin/updater issues): Linux `/var/lib/cmk-agent/log/cmk-agent-ctl.log`;
  Windows `C:\ProgramData\checkmk\agent\log\cmk-agent-ctl.log`, or the zipped `log`
  directory (`AGENT-WIN-LOGS`); never the whole agent directory, which holds the
  registration's keys.

How to instruct (Linux, >= 2.1):
  On the Checkmk server, as site user:
    cmk --debug -vvn <hostname>
  On the monitored host, as root:
    cmk-agent-ctl status
    cmk-agent-ctl dump

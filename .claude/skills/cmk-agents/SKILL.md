---
name: cmk-agents
description: >-
  Agent communication and registration problems: "Check_MK service CRIT", empty agent
  output, timeouts, "cannot connect", "agent not responding", registration failed, TLS,
  cmk-agent-ctl, Windows/Linux/FreeBSD agents, agent updater/bakery deployment. Use for
  agent-based host connectivity and agent-output issues. category = agent.
---

# Agent issues

Signals: "Check_MK service CRIT", "empty agent output", "timeout", "cannot connect",
"agent not responding", "registration failed", "TLS".

Priority data (pick the most relevant, max 2 + dump):
- Agent output: `cmk -d <hostname>` (site user) or GUI: Monitor > host > Check_MK service
  hamburger > Download agent output.
- Agent controller status: `cmk-agent-ctl status` (on the monitored host).
- Connection test screenshot: Setup > Hosts > Edit host > Save & run Connection Tests.
- Version >= 2.1: `cmk-agent-ctl dump` on the monitored host.
- Raw agent: Linux `sudo cmk-agent-ctl dump` (or legacy `check_mk_agent`);
  Windows `"C:\Program Files (x86)\checkmk\service\check_mk_agent.exe" test`.
- Agent log (plugin/updater issues): Linux `/var/lib/cmk-agent/log/cmk-agent-ctl.log`;
  Windows `C:\ProgramData\checkmk\agent\log\cmk-agent-ctl.log` — or compress the agent dir.

How to instruct (Linux, >= 2.1):
  On the Checkmk server, as site user:
    cmk --debug -vvn <hostname>
  On the monitored host, as root:
    cmk-agent-ctl status
    cmk-agent-ctl dump

Common KB (via cmk-references): Checks & Agents, Windows, Agent Bakery, Agent Updater,
TLS agent updater Windows 2.3, Agent systemd failing CentOS 7.


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/wato_monitoringagents.html
- https://docs.checkmk.com/2.3.0/en/agent_linux.html
- https://docs.checkmk.com/2.3.0/en/agent_windows.html
- https://docs.checkmk.com/2.3.0/en/agent_deployment.html

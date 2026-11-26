---
name: cmk-special-agents
description: >-
  Special-agent / datasource-program and piggyback problems for cloud and virtualization
  integrations: VMware vSphere/vCenter, AWS, Azure, GCP, Kubernetes, OpenShift, Docker,
  Podman, Proxmox, Prometheus, "timeout fetcher". Use for API-based monitoring sources.
  category = special_agent.
---

# Special agent issues

Signals: "special agent", "datasource program", "piggyback", "vcenter", "aws", "azure",
"kubernetes"/"k8s", "prometheus", "timeout fetcher".

Priority data:
- Special-agent command: `cmk -D <hostname> | head -20` (shows "Type of agent: Program:").
- Debug output: run that program command manually with `--debug` where applicable.
- VCR trace (>= 2.2): run the agent command with `--vcrtrace` if supported.
- Rule config screenshot: Setup > Agents > VM, cloud, container > [relevant rule].

How to instruct:
  On the Checkmk server, as site user:
    cmk -D <hostname> | head -20
  Copy the full command under "Type of agent: Program:" and run it manually to see errors.
  If it shows "Program stdin:", pipe it in:
    echo '<stdin content>' | <program command>

Common KB (via cmk-references): Special Agents, K8s memory_working_set.
Piggyback background: https://docs.checkmk.com/2.3.0/en/piggyback.html


## Relevant docs (use the customer's version path)
- https://docs.checkmk.com/2.3.0/en/special_agents.html
- https://docs.checkmk.com/2.3.0/en/datasource_programs.html
- https://docs.checkmk.com/2.3.0/en/monitoring_vmware.html
- https://docs.checkmk.com/2.3.0/en/monitoring_aws.html
- https://docs.checkmk.com/2.3.0/en/monitoring_azure.html
- https://docs.checkmk.com/2.3.0/en/monitoring_kubernetes.html

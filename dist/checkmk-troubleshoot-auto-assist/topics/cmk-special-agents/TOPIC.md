Topic cmk-special-agents. Use when: Special-agent / datasource-program and piggyback problems for cloud and virtualization integrations: VMware vSphere/vCenter, AWS, Azure, GCP, Kubernetes, OpenShift, Docker, Podman, Proxmox, Prometheus, "timeout fetcher". Use for API-based monitoring sources.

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

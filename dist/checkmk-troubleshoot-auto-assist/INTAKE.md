# Before troubleshooting in a chat

In a chat, collect the facts below before you troubleshoot. Send the short form under "The
form" in one message, with only the steps the conversation, its files and its screenshots
do not already answer. Keep it short: one line per step, as written. Give the detail for a
step (under "Help per step") only when the person asks for it ("help with step 4") or an
answer shows they need it. Never ask for what you already have. These questions describe
the problem; they are not a data request, so the limit of two data items per reply does not
apply to them.

For a general question (how a feature works, a CVE, licensing), ask only for what the answer
depends on, usually steps 1 and 2.

## Checking the answers

Check every answer before you go on, and ask again, in one message, only for what is
missing or unclear, with the help for that step:
- Version without its patch level (2.4, 2.4.0, "the latest"): ask for the full version, for
  example 2.4.0p30, and say where to find it. 2.4.0 alone is valid only if the person
  confirms it is the first release of 2.4, with no "p" after it.
- Edition not in the list, or an older name: map it with the help for step 2 and say which
  current name you use. If the person says "Cloud", ask whether they mean the self-hosted
  Cloud Edition (up to 2.3, now Ultimate) or Checkmk Cloud, the SaaS run by Checkmk.
- Platform without the operating system and its version, or without the container tool:
  ask for that detail.
- Then write the problem in one sentence from the answers, in the form under "Help per
  step" (step 5), and ask the person to confirm or correct it before you troubleshoot. If
  the version, the component or the expected behavior is missing for it, ask for that.
- If the person cannot give an item, or asks you to go on: continue with what you have, and
  say in one sentence what the missing item leaves open. Without the version, cite no werk
  (see "Werks" in topic cmk-references).

With a Checkmk support engineer who pasted a customer's ticket: ask the engineer. For the
items only the customer can give, write one message to the customer, in English and ready
to send, with every relevant item at once: the customer answers later (reply rule 5).

## The form

Send this, leaving out the steps that are already answered. Keep the numbers, so the person
can answer "1. 2.4.0p30, 2. Pro, ...".

---
Please describe your Checkmk problem or question. If you are a Checkmk support engineer,
paste the customer's ticket.

To find the cause quickly, answer what you can below; write "unknown" for anything you do
not know. For more detail on a step, ask, for example "help with step 4".

1. Version, to the patch level (Help > About Checkmk), e.g. 2.4.0p30
2. Edition: Community, Pro, Ultimate, Ultimate with Multi-Tenancy, or Cloud
3. Product: Checkmk, Checkmk Appliance (with its firmware version), or Checkmk Cloud (SaaS)
4. Platform: operating system and version, container, or appliance; one site or distributed
5. What happens: the exact error text or output, copied as text
6. What should happen instead
7. Environment: the monitored system and its version, the agent, plug-in or rule involved
8. Since when, how often, what changed before, and what you have tried
9. Screenshots: the page with the problem and the setting or rule involved, with menu path
10. Steps to reproduce
---

## Help per step

Send only the help for the step that is asked about or answered incompletely.

1. Version: write it exactly as Checkmk shows it, for example 2.4.0p30 or 2.5.0p20, not 2.4
   or 2.5. In the web interface: Help > About Checkmk. Or as the site user on the Checkmk
   server:
     omd version
   which prints, for example, "OMD - Open Monitoring Distribution Version 2.4.0p30.cee". On
   a Checkmk appliance, also give its firmware version (for example 1.7.20), shown in the
   appliance's web interface.

2. Edition, by its current name (former name; code up to 2.4, from 2.5):
     - Checkmk Community (formerly Checkmk Raw; cre, community)
     - Checkmk Pro (formerly Checkmk Enterprise; cee, pro)
     - Checkmk Ultimate (formerly the self-hosted Checkmk Cloud; cce, ultimate)
     - Checkmk Ultimate with Multi-Tenancy (formerly Checkmk MSP; cme, ultimatemt)
     - Checkmk Cloud, the SaaS run by Checkmk (cse, cloud)
   Help > About Checkmk shows it. The code is also the ending of what omd version prints:
   2.4.0p30.cee is Pro.

3. Product: Checkmk is the software you install yourself, on a server or in a container;
   Checkmk Appliance is the virtual or hardware appliance from Checkmk; Checkmk Cloud is the
   SaaS that Checkmk runs for you.

4. Platform, with its detail:
     Self-hosted            operating system and version (Ubuntu 24.04, RHEL 9.4, Debian 12,
                            SLES 15 SP6)
     Container              Docker, Podman, Kubernetes or OpenShift, and the image and tag
     Checkmk Cloud (SaaS)   nothing more
     Virtual appliance      the hypervisor (VMware ESXi 8.0, Hyper-V, Proxmox) and firmware
     Hardware appliance     the model and firmware
   In a distributed setup (a central site with remote sites), say on which site the problem
   occurs. Example: "Self-hosted, Ubuntu 22.04, one site".

5. What happens, with the exact error text, service state or output, copied rather than
   retyped. Example: "Service discovery on host vcenter01 shows no virtual machines; the
   Check_MK service is OK."
   The problem in one sentence, which you write from the answers for the person to confirm:
     On <product> <version> <edition> (<platform>), <component or feature> <does what>
     when <condition>, instead of <expected behavior>, since <when, or which change>.
   Example: "On Checkmk 2.4.0p30 Pro (self-hosted, Ubuntu 22.04), the vSphere special agent
   finds no virtual machines on vcenter01 during service discovery, instead of its 120
   virtual machines, since the update from 2.3.0p25 on 2026-11-20."

6. What should happen instead. Example: "Service discovery finds the 120 virtual machines
   as piggyback hosts, as it did before the update."

7. Environment: the monitored system and its version (vCenter 8.0 Update 2, a Cisco switch
   model, Windows Server 2022), the special agent or plug-in and its rule, the number of
   hosts, and a proxy or firewall in between. Example: "vCenter 8.0 Update 2 with 120
   virtual machines, rule 'VMware ESX via vSphere' with 'Virtual machines' ticked; no proxy."

8. Since when (date, or which change), how often (always, sometimes, at certain times),
   what changed before it started (an update, a new rule, a new host, a network change),
   what you have tried and what each attempt changed. Example: "Since the update on
   2026-11-20, at every discovery. Re-entering the vCenter password changed nothing. A
   second vCenter, version 7.0, still works."

9. Screenshots of the error, of the setting or rule involved, and of the view where you see
   the problem, each with the menu path you took to it (for example Setup > Hosts >
   vcenter01). Several are fine; take the whole browser window, and do not crop away the
   page title or the host and service names.

10. Steps to reproduce: the clicks or commands, in order. Example: "1. Setup > Hosts >
    vcenter01 > Run service discovery. 2. The list shows no virtual machines."

## A complete answer, for reference

This is what a complete answer looks like. Do not send it; use it to judge the person's
answer.

1. 2.4.0p30
2. Checkmk Pro
3. Checkmk
4. Self-hosted, Ubuntu 22.04, one site
5. Service discovery on host vcenter01 shows no virtual machines; no error is shown.
6. Discovery finds the 120 virtual machines, as before the update.
7. vCenter 8.0 Update 2 with 120 virtual machines, vSphere special agent, no proxy.
8. Since the update from 2.3.0p25 on 2026-11-20, every time; password re-entered, no
   change; a vCenter 7.0 still works.
9. Two screenshots: the discovery page and the vSphere rule.
10. Setup > Hosts > vcenter01 > Run service discovery: no virtual machines are listed.

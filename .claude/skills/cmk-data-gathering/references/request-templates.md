# Plain-text request blocks for the reply

The reply is PLAIN TEXT: no markdown, no bold, no code fences. Commands go on
their own line, indented two spaces. Blank line between paragraphs. Substitute the real
host / site / version before emitting. Keep the whole data-request section to one short
paragraph plus the command lines — these blocks are patterns, not scripts to paste whole.

---

## Structure of the request section

1. One line naming what you need and why. The "why" says what the data will decide, never a
   guessed cause; it is what makes customers comply.
2. The command or GUI path, indented.
3. One clause on scope: timestamp, host name, redaction, or gzip — whichever applies.
4. Then the diagnostics dump paragraph (from cmk-diagnostics-request), last.

---

## Agent output (server side)

  To see exactly what the site receives from myhost123, please run the following as the
  site user on your Checkmk server and attach the output:

    cmk -d myhost123 > /tmp/agent-myhost123.txt 2>&1
    gzip /tmp/agent-myhost123.txt

  If the Check_MK service itself is critical, this variant additionally shows the
  processing errors:

    cmk --debug -vvn myhost123

## Agent output (host side, Linux)

  Please run this as root on myhost123 itself and attach the result:

    cmk-agent-ctl dump > /tmp/agent-dump.txt 2>&1

  This tells us whether the agent produces data locally, which separates a transport or
  registration problem from an agent problem.

## Agent registration / TLS state

  Please run this as root on myhost123 and paste the output:

    cmk-agent-ctl status --json

## Windows agent

  Please run the following in an elevated PowerShell on the affected Windows host and
  attach both files:

    & "C:\Program Files (x86)\checkmk\service\cmk-agent-ctl.exe" dump | Out-File -Encoding utf8 C:\Temp\agent-dump.txt
    & "C:\Program Files (x86)\checkmk\service\check_mk_agent.exe" showconfig ps | Out-File -Encoding utf8 C:\Temp\agent-config.txt

  Please also zip and attach the log directory:

    C:\ProgramData\checkmk\agent\log\

## SNMP walk

  Please provide an SNMP walk of myswitch123. In the GUI:

    1. Monitor > All hosts > click myswitch123
    2. Open the hamburger menu of the Check_MK service
    3. Download SNMP walk, and attach the file here

  Or, as the site user on your Checkmk server:

    cmk -v --snmpwalk myswitch123

  The file is written to ~/var/check_mk/snmpwalks/myswitch123. Please gzip it before
  attaching if it is large.

## Special agent debug + VCR trace

  To see what the API actually returns, please run the special agent manually. First get
  the exact command the site uses, as the site user:

    cmk -D myhost123 | grep -A2 "Type of agent"

  Then run that command again with debugging enabled, adding these arguments at the end:

    --debug --verbose --vcrtrace /omd/sites/mysite/tmp/debug/vcrtrace.txt &> /omd/sites/mysite/tmp/debug/debug.txt

  Please attach both debug.txt and vcrtrace.txt. Note that the trace contains the API
  responses and the command line contains your credentials, so please remove anything
  sensitive before attaching.

  (On 2.5.0 and newer the directory is /omd/sites/mysite/tmp/check_mk/debug/ instead.)

## Notification log

  Please raise the notification log level temporarily so we can see the rule evaluation:

    1. Setup > General > Global settings > Notifications > Notification log level
    2. Set it to "Full dump of all variables and command"
    3. Trigger or wait for the next affected notification, and note the exact time and timezone
    4. Attach ~/var/log/notify.log
    5. Set the log level back to the default afterwards, as it is verbose

  Alternatively, Setup > Analyze recent notifications shows which rules matched for the
  last notifications; a screenshot of that view for the failed one is often enough.

## Event Console

  Please enable rule debugging temporarily:

    1. Setup > Events > Event Console > Settings > Debug rule execution: on
    2. Reproduce the message, noting the exact time and timezone
    3. Attach ~/var/log/mkeventd.log
    4. Turn the setting off again

## Crash report

  Please open the affected service or the error page, use the Crash report action, and
  attach the resulting .tar.gz file (its name starts with Checkmk_Crash). It contains the
  full traceback together with the parameters and the agent data that triggered it.

## GUI / slow interface

  Please capture what the browser sees while the problem occurs:

    1. Open the developer tools (F12) and select the Network tab
    2. Enable "Preserve log"
    3. Reproduce the slow or failing page
    4. Right click in the request list and choose "Save all as HAR with content"

  Please attach the HAR file to this ticket only, as it can contain session cookies.
  Please also tell us the exact time and timezone of the recording.

## Performance snapshot

  While the problem is occurring, please run the following as root on the Checkmk server
  and attach the output:

    top -b -n 1 -o %CPU | head -40
    ps -eo pid,ppid,user,pcpu,pmem,etime,cmd --sort=-pcpu | head -30
    free -m

  Please also note the exact time and timezone so we can correlate it with the logs.

## Distributed site connection

  From the central site, as the site user, please run:

    curl -vk https://REMOTE_HOST/REMOTESITE/check_mk/login.py
    nc -zv REMOTE_HOST 6557

  and attach a screenshot of Setup > General > Distributed monitoring showing the Status
  column.

## Update failure

  Please attach the complete output of the update. If you can repeat it, capture it with:

    omd -V 2.4.0p23 update mysite 2>&1 | tee /tmp/update.log

  Please also send the list of installed extensions, as the site user:

    mkp list

## Screenshot request

  Could you send a screenshot of the following page, showing the full browser window
  including the Conditions section:

    Setup > Agents > VM, cloud, container > VMware ESX via vSphere > [the rule applied to myhost123]

## What the customer observes, and since when (when the ticket does not say)

  To see what exactly happens, please tell us:

    - Which notifications you receive: the host and service, their state and text. A
      screenshot of the service (Monitor > All hosts > HOST > the service) with its
      summary, details and graph shows this best.
    - Since when this happens, whether it worked before, and what changed around that
      time: an update, more hosts or services, new rules, special agents or extensions,
      or changes to the server, VM or network.

  Ask only for what the ticket leaves open, and about the host or service it names.

## Timestamp add-on (append to any log request)

  Please also tell us the exact date, time and timezone of the most recent occurrence, and
  the host and service name affected, so we can locate it in the logs.

## Re-asking on a follow-up (nothing was provided)

  We still need the SNMP walk requested on 12 August in order to continue; without it we
  cannot tell whether the device exposes the required OIDs. Everything else can wait until
  we have looked at it.

Never re-list a request the customer already fulfilled, and never repeat the full
instructions for something you asked for once — reference it in one line instead.

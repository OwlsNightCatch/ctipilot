---
title: Data Center mitigations for CVE-2026-114938 (Java4Shell)
author: James Ponting
url: https://community.atlassian.com/forums/discussion/3317765/data-center-mitigations-for-cve-2026-114938-java4shell
hostname: atlassian.com
description: "Wednesday November 25, 2026 update Data Center Our teams are working quickly to create fixed versions of our products. Noting the critical rating, we are releasing these as they become available. The following versions have been released: * Bamboo Data Center: 10.2.27, 12.1.14, 13.0.2 * Bitbucket Data Center: 9.4.28,…"
sitename: Atlassian
date: "2026-11-18"
fingerprint: "2c1639564cb24b47"
language: en
pagetype: discussionforumposting
filedate: "2026-11-29"
---
Our teams are working quickly to create fixed versions of our products. Noting the critical rating, we are releasing these as they become available. The following versions have been released:

- [Bamboo Data Center:](https://www.atlassian.com/software/bamboo/download-archives) 10.2.27, 12.1.14, 13.0.2
- [Bitbucket Data Center:](https://www.atlassian.com/software/bitbucket/download-archives) 9.4.28, 10.2.10, 10.5.3
- [Confluence Data Center:](https://www.atlassian.com/software/confluence/download-archives) 9.2.30, 10.2.22. *Please note: Confluence 11.1.0 to follow next week.*
- [Crowd Docker Images.](https://hub.docker.com/r/atlassian/crowd) *Please note: Crowd installers do not bundle OpenJDK.*
- [Jira Data Center:](https://www.atlassian.com/software/jira/download-archives) 10.3.28, 11.3.14
- [Jira Service Management Data Center:](https://www.atlassian.com/software/jira/service-management/download-archives) 10.3.28, 11.3.14

As planned, we will be releasing a critical security advisory on Tuesday December 1, 2026 by end of day PT. You can [sign up to tech alerts](https://support.atlassian.com/atlassian-knowledge-base/kb/how-to-receive-email-notifications-for-atlassian-security-vulnerabilities/) to be notified when it’s released.

Atlassian recommends removing the applied mitigation once fixed versions of the JDK have been deployed.

Atlassian has remediated our Cloud products affected by CVE-2026-114938. Our investigation did not find evidence of exploitation, and no Cloud customer action is required.

To provide further context about our use, many of Atlassian’s products and services are written in the Java programming language and use OpenJDK to run.

We will continue to monitor for new developments out of an abundance of caution, and will notify you of any impact to your data in line with our contractual obligations.

— — —
Atlassian has remediated Cloud products affected by CVE-2026-114938. No Cloud customer action is required.

Hello,

Atlassian is aware of CVE-2026-114938, a vulnerability in a third-party library, OpenJDK. OpenJDK have classified this vulnerability as CVSS 8.1, which is high severity.

Atlassian has investigated our use of this platform in our Data Center products, and classified this as CVSS 9.2, which reflects the critical risk that this vulnerability represents to customer data. **Third-party Temurin releases containing a fix have now been made available, and Data Center products with these bundled fixed versions will be released in coming days.**

In the interim, we’ve provided a mitigation at the conclusion of this post that is applicable to the latest versions of the following affected Data Center products in standard installation environments:

- Bamboo Data Center
- Bitbucket Data Center
- Confluence Data Center
- Crowd Data Center
- Jira Data Center
- Jira Service Management Data Center

If you have a non-standard installation, we recommend consulting your security team to determine whether these mitigations are appropriate for your installation.

Thank you,

Atlassian Support

To mitigate this issue, please add the following JVM arguments to your environment and restart services.

`-XX:UseAVX=2 -XX:+IgnoreUnrecognizedVMOptions`

**Docker and Kubernetes based deployments:**

1\. Edit `<bamboo-agent-home>/conf/wrapper.conf`

2\. Append the following, replacing `x` with the **next unused numeric index** and `x+1` with the following numeric index.

wrapper.java.additional.x=-XX:+IgnoreUnrecognizedVMOptions
wrapper.java.additional.x+1=-XX:UseAVX=2

3\. Restart the remote agent

Add this before the image name in your existing docker run command:

`docker run -e JAVA_TOOL_OPTIONS='-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2' <rest of command>`

In your existing `values.yaml`, add:

```less
agent:
  additionalEnvironmentVariables:
    - name: JAVA_TOOL_OPTIONS
      value: "-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"
```
These steps assume the stock startup sequence on supported Atlassian supplied Ubuntu elastic agent images. If you use a customised image that modifies the agent startup method, ensure JAVA\_TOOL\_OPTIONS is set in the environment that starts the agent JVM.

1\. Open **Bamboo administration → Elastic Bamboo → Image configurations**.

2\. Edit each applicable image configuration.

3\. Append this block to the existing **Instance startup script**:

```bash
cat > /etc/profile.d/bamboo-agent-jvm-workaround.sh <<'EOF'
export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:+${JAVA_TOOL_OPTIONS} }-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"
EOF
chmod 0644 /etc/profile.d/bamboo-agent-jvm-workaround.sh
```
4\. Save the configuration.

**Windows**

1\. Open **Bamboo administration → Elastic Bamboo → Image configurations** and edit each applicable Windows image configuration.

2\. Append the following **Windows batch script** to its existing **Instance startup script**.

```less
@echo off
setlocal DisableDelayedExpansion
set "LAUNCHER=C:\opt\bamboo-elastic-agent\bin\bamboo-elastic-agent.bat"
if not exist "%LAUNCHER%" (
    echo ERROR: Elastic agent launcher not found: %LAUNCHER% >&2
    exit /b 1
)
findstr /L /C:"BAMBOO_JVM_WORKAROUND_JAVA_TOOL_OPTIONS" "%LAUNCHER%" >nul
if errorlevel 2 exit /b 1
if not errorlevel 1 exit /b 0
if not exist "%LAUNCHER%.pre-jvm-workaround" (
    copy /y "%LAUNCHER%" "%LAUNCHER%.pre-jvm-workaround" >nul
    if errorlevel 1 exit /b 1
)
(
    echo @rem BAMBOO_JVM_WORKAROUND_JAVA_TOOL_OPTIONS
    echo @set "JAVA_TOOL_OPTIONS=%%JAVA_TOOL_OPTIONS%% -XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"
    type "%LAUNCHER%"
) > "%LAUNCHER%.jvm-workaround.tmp"
if errorlevel 1 exit /b 1
move /y "%LAUNCHER%.jvm-workaround.tmp" "%LAUNCHER%" >nul
if errorlevel 1 exit /b 1
```
3\. Save the configuration.

1\. Open **Bamboo administration → Ephemeral agents → Templates**.

2\. Edit each applicable pod template.

3\. Add this entry to the **agent container’s existing env list**:

4\. Save and validate the template.


The following sections detail how to do this for each part of a Bitbucket DC system.

All Bitbucket DC customers should apply the following fixes to the main Bitbucket DC webapp. If you have a multi-node cluster, apply these fixes to each node in the cluster. After applying the fixes, each node must be restarted.

First, patch the main Java VM using one of the two following options:

Option 1: Set the `JVM_SUPPORT_RECOMMENDED_ARGS` environment variable on your system

- `JVM_SUPPORT_RECOMMENDED_ARGS="-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"`
- If you already have this environment variable defined, you may append the two options above, ensuring there is a space between the new options and any existing options.

Option 2: Edit the `bin/_start-webapp.sh` file in the Bitbucket install directory

- Find the line `#JVM_SUPPORT_RECOMMENDED_ARGS=` and change it to:
`JVM_SUPPORT_RECOMMENDED_ARGS="-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"`
- If this variable already has other options defined, you may append the two options above, ensuring there is a space between the new options and any existing options.
- If you upgrade Bitbucket, remember to re-apply the patch to the new installation.

Then, patch the Java VM used by the Mesh sidecar. Edit the file `<BITBUCKET_HOME>/shared/bitbucket.properties`. If this file doesn’t exist, create it.

Add the following lines to the end of the file:

plugin.bitbucket-git.mesh.sidecar.jvm-args\[0\]=-XX:+IgnoreUnrecognizedVMOptions
plugin.bitbucket-git.mesh.sidecar.jvm-args\[1\]=-XX:UseAVX=2

After applying the above fixes to a node, restart the node.

Each Bitbucket mirror and each node in a Bitbucket mirror farm should be patched as per the instructions in “Bitbucket DC webapp”.

If your Bitbucket DC system uses seperate, remote Mesh nodes, apply the following fixes to each Mesh node. After applying the fixes, each node must be restarted.

Patch Mesh’s Java VM using one of the two following options:

Option 2: Edit the `bin/_start-mesh.sh` file in the Bitbucket install directory

- Find the line `JVM_REQUIRED_ARGS="$JVM_MEMORY_ARGS $JVM_FILE_ENCODING_ARGS $JVM_JAVA_ARGS"` and change it to `JVM_REQUIRED_ARGS="$JVM_MEMORY_ARGS $JVM_FILE_ENCODING_ARGS $JVM_JAVA_ARGS -XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"`
- If you upgrade Bitbucket Mesh, remember to re-apply the patch to the new installation.

After applying one of the above fixes to a node, restart the node.

The following steps will fix the Java VM used when running Bitbucket’s bundled Open Search server. If you run an external Open Search server, contact your vendor for patch instructions.

These steps only apply if:

- You are running Bitbucket 9.x or before (Open Search is not bundled with Bitbucket 10 and above)
- You are running a single-node Bitbucket system (the bundled Open Search server cannot be used with clustered systems)
- You are using the Open Search server bundled with Bitbucket (not an external Open Search instance)

Edit the `bin/_start-search.sh` file in the Bitbucket install directory.

Near the bottom of the file is the block of code that starts Open Search:

\# Start OpenSearch (which requires passing the config path and tmp directory path). Note that OpenSearch is always
# started in the background, even in "run" mode.
# Filter stderr via the filter\_warn function, take stdout from the function and print that to stderr
OPENSEARCH\_PATH\_CONF="$OPENSEARCH\_CONFIG\_PATH" OPENSEARCH\_TMPDIR="$OPENSEARCH\_TMPDIR" "$OPENSEARCH\_DIR/bin/opensearch" -d -p "$OPENSEARCH\_PID" 2> >(filter\_warn >&2)

Edit the line starting with `OPENSEARCH_PATH_CONF` as below (prepending the `OPENSEARCH_JAVA_OPTS` value):

OPENSEARCH\_JAVA\_OPTS="-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2 $OPENSEARCH\_JAVA\_OPTS" OPENSEARCH\_PATH\_CONF="$OPENSEARCH\_CONFIG\_PATH" OPENSEARCH\_TMPDIR="$OPENSEARCH\_TMPDIR" "$OPENSEARCH\_DIR/bin/opensearch" -d -p "$OPENSEARCH\_PID" 2> >(filter\_warn >&2)

After applying the above, restart the Open Search server.

If you use the [official Bitbucket DC Docker image](https://hub.docker.com/r/atlassian/bitbucket), can set the `JVM_SUPPORT_RECOMMENDED_ARGS` environment variable with the `-e` option:

`docker run -e 'JVM_SUPPORT_RECOMMENDED_ARGS="-XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2"' <rest of command>`

Fix the container’s Mesh sidecar by editing the container’s `/var/atlassian/application-data/bitbucket/shared/bitbucket.properties` file. If this file doesn’t exist, create it.

Restart the container.


**For standard deployments**:

1\. Pass the following JVM flags to the application at startup:

For Linux `<confluence-install>/bin/setenv.sh`:

`CATALINA_OPTS="-XX:UseAVX=2 -Dconversion.sandbox.java.options=\"-XX:+IgnoreUnrecognizedVMOptions,-XX:UseAVX=2\" ${CATALINA_OPTS}"`

For Windows Service (add as a new line) in the Java Options box:

-XX:UseAVX=2
-Dconversion.sandbox.java.options=-XX:UseAVX=2,-XX:+IgnoreUnrecognizedVMOptions

See [Configuring System Properties | Confluence Data Center 11.0 | Atlassian Documentation](https://confluence.atlassian.com/doc/configuring-system-properties-168002854.html)

2\. Update `<confluence-home>/synchrony-args.properties` and/or `<confluence-shared-home>/synchrony-args.properties` (if the file is present) with these two new lines:

synchrony.jvm.arg.jdk1=-XX:+IgnoreUnrecognizedVMOptions
synchrony.jvm.arg.jdk2=-XX:UseAVX=2

3\. Restart Confluence

**For Kubernetes**:

Redeploy Confluence with these Helm Chart values:

```markdown
confluence:
  additionalJvmArgs:
    - -XX:UseAVX=2
    - -Dconversion.sandbox.java.options=-XX:+IgnoreUnrecognizedVMOptions,-XX:UseAVX=2
synchrony:
  additionalJvmArgs:
    - -XX:+IgnoreUnrecognizedVMOptions
    - -XX:UseAVX=2
```
**For Docker**:

Redeploy the Confluence Docker container with the `-XX:UseAVX=2` appended into `JVM_SUPPORT_RECOMMENDED_ARGS`.

docker run -e JVM\_SUPPORT\_RECOMMENDED\_ARGS="-XX:UseAVX=2 -Dconversion.sandbox.java.options=-XX:+IgnoreUnrecognizedVMOptions,-XX:UseAVX=2" \<rest of command>

You must also follow the synchrony steps in the standard deployment instructions above, and then restart Synchrony through the Confluence administration interface to apply the changes.

Further details can be found here:

- [Configuring system properties | Crowd Data Center 7.2 | Atlassian Documentation](https://confluence.atlassian.com/crowd/configuring-system-properties-1612678328.html)
- [Crowd - Atlassian DC Helm Charts](https://atlassian.github.io/data-center-helm-charts/containers/CROWD/#jvm-configuration)


Further details can be found here: [Setting properties and options on startup | Administering Jira applications Data Center 11.3 | Atlassian Documentation](https://confluence.atlassian.com/adminjiraserver/setting-properties-and-options-on-startup-938847831.html)


Thanks for the mitigation steps. One point that might be worth adding to the post: according to other advisories, CVE-2026-114938 is only exploitable on x86-64 CPUs that support AVX-512 VBMI (Intel Ice Lake or newer, AMD Zen 4 or newer). ARM64 systems and older x86-64 CPUs are not known to be affected.

Red Hat (RHSB-2026-018) suggests this quick check:

grep -o avx512vbmi /proc/cpuinfo | head -1

If there is no output, the CPU does not support AVX-512 VBMI and is not known to be affected.

The Cyber Kendra write-up quotes a stricter check from the researchers (Calif), where all four flags must be present:

grep -m1 '^flags' /proc/cpuinfo | tr ' ' '\n' | grep -E '^(avx512f|avx512bw|avx512vbmi|bmi2)$'

This also explains why -XX:UseAVX=2 works as a mitigation: it disables AVX-512 and with it the vulnerable Base64 intrinsic. Calif also mentions -XX:-UseBASE64Intrinsics as a more targeted alternative.

Could you add a note on the affected CPU architectures? It would help admins prioritize their hosts.

Sources:



Thanks for sharing this critical advisory and mitigation guidance!

We’re currently preparing the mitigation rollout plan across our customers' Jira and Confluence Data Center environments at DGProlink. While defining and testing our operational runbook, three key practical considerations came up that might help fellow admins planning their maintenance windows:

1. **Hardware Pre-Check First:**
Before scheduling downtime across clusters, check the underlying CPU instructions, since CVE-2026-114938 specifically targets the AVX-512 VBMI accelerated path, running a quick check (e.g.`grep -E -m1 -o 'avx512vbmi' /proc/cpuinfo` on Linux) will tell you immediately if the node is hardware-immune.
2. **Beware the "OS Java Update" Trap:**
Ensure junior admins or infrastructure teams don't assume running`apt upgrade` or `yum update` on the host protects Jira/Confluence, Atlassian Data Center uses its private bundled JRE, so host-level package updates won't remediate the instance setting `-XX:-UseBASE64Intrinsics` in `setenv.sh` (or `tomcat9w.exe` on Windows) is strictly necessary until official patched bundles drop.
3. **Verify at Runtime with** **jcmd**
**:**
After applying`JVM_SUPPORT_RECOMMENDED_ARGS="-XX:-UseBASE64Intrinsics ..."` and restarting, don't just rely on log inspection, you can confirm the JVM flag directly in memory:
`jcmd $(pgrep -f atlassian) VM.flags -all | grep UseBASE64Intrinsics`
Output must show:`bool UseBASE64Intrinsics = false`.

Thanks to [@Lorenzo Petrarulo](https://community.atlassian.com/forums/profile/5238530/Lorenzo%20Petrarulo) for this findings! We hope this help anyone currently structuring their deployment and verification checklists!

where is the status of the cloud products in this CVE context?

i only found this info here in the headline:

Atlassian is working quickly to remediate our Cloud products affected by CVE-2026-114938. Protecting our customers’ data is our top priority, and we will communicate with customers directly if we determine there is any impact to their data. No Cloud customer action is required.

Is the cloud instance affected? and where can I find information / the status?

I don't think that the workaround for Bamboo Datacenter Elastic Agents on Linux is complete.  You still need to source that `/etc/profile.d/bamboo-agent-jvm-workaround.sh` file as the bamboo agent process starts up, which I don't think happens *by default*, at least not with the way the bamboo agent starts up on elastic agents.  Though when I log in to the elastic agent (as the `bamboo` user), and execute the `jcmd` command, it does pick up the updated option, but it's not when the host starts up:

```apache
bamboo@ip-x.x.x.x:~$ jcmd $(pgrep -f atlassian) VM.flags -all | grep UseBASE64
Picked up JAVA_TOOL_OPTIONS: -XX:+IgnoreUnrecognizedVMOptions -XX:UseAVX=2
     bool UseBASE64Intrinsics                      = true                                      {product} {default}
```
Note - I'm running Bamboo 12.1.13 LTS on both a *base* Atlassian-supplied Bambo Ubuntu AMI (for testing only), and *updated* Atlassian-supplied Bamboo Ubuntu AMI (the base AMI is *very* out of date at this point).

Also, which Bamboo installations include a bundled Java runtime?  Linux's doesn't appear to.  (EDIT:  The Atlassian AMI *does* however.  Sigh.  It installs something in `/opt/jdk-21` that's an older OpenJDK 21 installation, so it's still vulnerable)

(EDIT:  It turns out that we're using older m6a generation instance types that aren't affected by this vulnerability, so we're "fine" at least until we start using newer generation instance types, *or* the jvm is updated)

It is also a little disconcerting that the only way we Atlassian Cloud admins learned about this is by going to the support portal. There should have been a broader communication about this.

[@Scott Derderian](https://community.atlassian.com/forums/profile/1048344/Scott%20Derderian) agreed!  This was flagged by our cybersecurity team, and I was unaware of it until I visited the support portal for further details.  Perhaps something like making it visible in site health, with a proactive notification to organization admins, is something Atlassian should consider.

Could Atlassian please provide a **dedicated status update for Cloud customers** affected by CVE-2026-114938? The only public guidance we’ve found is a short paragraph in a post titled “Data Center mitigations.” For Cloud administrators, that’s easy to miss and leaves us unable to give our security teams a clear status report.

Could you please clarify:

- Which Cloud products are affected, specifically Jira Cloud, Confluence Cloud, and Jira Service Management Cloud?
- Is remediation complete for each affected product? If work is ongoing, when can customers expect the next update?
- Has Atlassian identified any evidence of exploitation or impact on customer data?

We understand that no action is required from Cloud customers. We’re asking for a dated, product-specific update and an official link where we can track progress through resolution.

It’s honestly pretty frustrating how this vulnerability has been communicated, especially for cloud users. There’s basically no real info on it just four lines at the top of this notice that don’t explain anything at all.There was no alert, no security advisory to give us a heads-up, just the support portal. If it weren’t for my internal security team, I wouldn’t even know about this, and I wouldn’t be surprised if there are cloud users out there who still have no idea.

I reached out to support for details and they just stopped replying to tickets. I also reached out to some folks on the Atlassian team and they told me "there’s no cloud impact," even though this notice and support are saying the exact opposite. It feels like Atlassian isn’t even on the same page internally when stuff like this happens. They aren’t clear, they don’t respond, they don’t follow up, and they don’t push out updates.

As cloud customers, we’re urgently asking for an update on:

1. Which products were affected?
2. Has a fix already been rolled out, or is the vulnerability still actively impacting things?
3. Was any data compromised?

It’s been over 48 hours and we still don’t have a clear picture of what happened.

https://access.redhat.com/security/vulnerabilities/RHSB-2026-018

https://www.cyberkendra.com/2026/11/cve-2026-114938-pre-auth-rce-flaw-in-java-17-puts-servers-at-risk.html

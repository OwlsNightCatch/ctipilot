---
title: Support Content Notification - Support Portal
url: https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39639
hostname: broadcom.com
sitename: Support Portal
date: "2012-04-02"
fingerprint: "72c019570d39665f"
language: en
pagetype: website
filedate: "2026-11-29"
---
# Tanzu Advisory for CVE-2026-114938 (OpenJDK Base64 decoder memory corruption)

39639

28 November 2026

18 November 2026

OPEN

HIGH

8.1

CVE-2026-114938

| **Advisory ID:** | **TNZ-2026-1107**  | 
| **Severity:** | High | 
| **CVSSv3 NVD:** | 8.1 [CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H](https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?version=3.1&vector=AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H) | 
| **CVSSv3 Tanzu:** | 8.1 [CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H](https://nvd.nist.gov/vuln-metrics/cvss/v3-calculator?version=3.1&vector=AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:H) *(unchanged from the CVE record for now; Tanzu has not yet applied environmental adjustments, see Tanzu Details)* | 
| **Issue Date:** | 2026-11-18 | 
| **Updated on:** | 2026-11-27 | 
| **CVE(s):** | CVE-2026-114938 | 
| **Synopsis:** | A memory corruption flaw in the OpenJDK HotSpot Java runtime, in the hardware-accelerated Base64 decoder behind java.util.Base64, lets an unauthenticated remote attacker who can supply crafted Base64 input to an application corrupt memory. This can crash the application (denial of service) and, per the CVE record, can result in takeover of the affected Java process. It affects Java 17 (17.0.6 and later), 21, 25 and 27, and only when the application runs on an x86-64 CPU that supports AVX-512 VBMI. Several Tanzu products include affected Java runtimes. **This advisory will be updated as additional fixed versions are released.** | 

**Advisory links:**

- [https://www.cve.org/CVERecord?id=CVE-2026-114938](https://www.cve.org/CVERecord?id=CVE-2026-114938)
- [https://openjdk.org/groups/vulnerability/advisories/2026-11-17](https://openjdk.org/groups/vulnerability/advisories/2026-11-17)
- Java4Shell Security Advisory - [https://nvd.nist.gov/vuln/detail/CVE-2026-114938](https://nvd.nist.gov/vuln/detail/CVE-2026-114938)
- [Symantec Protection Bulletin](https://www.broadcom.com/support/security-center/protection-bulletin/java4shell-cve-2026-114938-heap-overflow-in-openjdk-base64-decoder-allows-pre-authentication-remote-code-execution)

**Workaround:** Until a fixed Java runtime is available for your product, start affected JVMs with one of the following options, then restart them:

- -XX:-UseBASE64Intrinsics (preferred): disables only the hardware-accelerated Base64 implementation.
- -XX:UseAVX=2: disables AVX-512 instructions entirely. Use it **only on x86-64 hosts**: JVMs on ARM64 do not recognize it and fail to start. It can also slow cryptographic and other vectorized code.

**Option: Temporary Mitigation for apps on Tanzu Platform(Tanzu Platform-Wide Environment Variable)**

If you cannot immediately deploy the patched buildpack, disable the vulnerable Base64 intrinsic across your foundation using the JDK\_JAVA\_OPTIONS environment variable.

**1. Inspect the current running environment variable group** (setting a new group overwrites existing keys):

  - cf running-environment-variable-group

**2. Add JDK\_JAVA\_OPTIONS to the group**, preserving all existing variables returned in Step 1:

  - cf set-running-environment-variable-group '{...existing keys..., "JDK\_JAVA\_OPTIONS":"-XX:-UseBASE64Intrinsics"}'

**3. Apply per-app overrides (if applicable):** Check whether individual applications explicitly define their own JDK\_JAVA\_OPTIONS (cf env \<app>), as app-level variables override the running environment variable group. For those apps, append the flag directly:

  - cf set-env \<app> JDK\_JAVA\_OPTIONS "\<existing-value> -XX:-UseBASE64Intrinsics"

**4. Perform a rolling restart** of affected Java applications (a restage is **not** required):

  - cf restart \<app> --strategy rolling

Hosts that are not exposed to the flaw do not need the workaround (see Conditions below). Treat the options as interim measures and remove them once the fixed runtime is deployed.

**Additional Information**

- **Why JDK\_JAVA\_OPTIONS instead of JAVA\_TOOL\_OPTIONS or JAVA\_OPTS?**
- **Java 8 Compatibility:** JDK\_JAVA\_OPTIONS was introduced in Java 9, meaning Java 8 JVMs silently ignore it. Passing -XX:-UseBASE64Intrinsics via JAVA\_TOOL\_OPTIONS (even with -XX:+IgnoreUnrecognizedVMOptions) can cause Java 8 runtimes to fail on startup.
- **Fewer App Collisions:** Many applications already define JAVA\_OPTS in their manifests, which would override a group-level JAVA\_OPTS setting.
- **No Restage Required:** Environment variable groups are injected when application containers start, so a simple restart (cf restart) is sufficient to activate the mitigation.
- **Virtualization Note:** In vSphere environments, guest VMs running on older VM hardware versions or legacy EVC baselines may not expose AVX-512 instructions to the guest OS, which limits exploitability even on AVX-512-capable physical CPUs.

**Tanzu Details**

**Status.** The OpenJDK project has published fixed builds (17.0.21.1, 21.0.13.1 and 25.0.5.1). The Tanzu products with a fixed version are listed under Tanzu products.

**Why the Tanzu CVSS score equals the CVE record for now.** The CVE record scores the issue 8.1 with attack complexity High, which reflects that exploitation depends on the CPU feature and on the decoder being compiled to its accelerated form. Tanzu has not yet identified a product-specific reason to change any metric, so the table above repeats the CVE record. This section will be updated if the assessment of a product changes the score.

**Conditions.** A deployment is exposed only if all of these are true:

1. It runs an affected Java version: 17.0.6 up to 17.0.21.0.3, 21 up to 21.0.13.0.3, 25 up to 25.0.5.0.3, or 27.0.1.0.3 and earlier. Builds that look older, such as 17.0.20.1 or 25.0.4.1, are affected.
2. It runs on an x86-64 CPU with AVX-512 VBMI (Intel Ice Lake and newer server processors, AMD Zen 4 and newer). ARM64 and older x86-64 processors do not use the affected code.
3. The JVM was not started with -XX:UseAVX=2 (or lower) or -XX:-UseBASE64Intrinsics.
4. An attacker can send input that the application Base64-decodes with java.util.Base64 (the basic or URL decoder, not the MIME decoder), for example HTTP Basic credentials, tokens or certificates.

Not affected: Java 11 and Java 17.0.5 and earlier do not contain the affected code.

**Impact.** Remote code execution and denial of service in the Java process that decodes the crafted input (confidentiality, integrity and availability all High), within the trust boundary of the affected component. What an attacker gains depends on the component: whether it decodes untrusted input before authentication, and whether the decoder is reachable from outside the platform.

**Mitigation**

- Upgrade to the fixed product versions listed under Tanzu products.
- Use the interim options under **Workaround**, starting with the products and applications that are reachable from untrusted networks, especially authentication services.
- Hosts without AVX-512 VBMI (ARM64, Intel Cascade Lake and older, AMD before Zen 4) are not exposed. Choosing such hosts is a valid compensating control, but verify it with the detection steps above.
- Applications that you run on Tanzu Platform with the Java buildpack use the runtime inside the buildpack. Apply the workaround to them, and update the buildpack when a fixed version is released.
- Customer-built Java applications and container images that bundle their own Java runtime are not covered by this advisory. Check them against the affected range above.

**Tanzu products**

| **Tanzu product** | **Affected versions** | **Fixed version** | **What the fixed release contains** | 
| Java Buildpack (offline and offline-performance packages) | Before 5.5.0 (the packaged Java 17, 21 and 25 runtimes are in the affected range: 5.4.0 carries 17.0.21.0.3, 21.0.13.0.3 and 25.0.5.0.3; 4.100.0 carries 17.0.20.1 and 21.0.12.1) | 5.5.0 (5.5.1 for the offline-performance package) | Java 17.0.21.1, 21.0.13.1 and 25.0.5.1 | 
| Ruby Buildpack (offline packages, all stacks) | 1.10.103 (Java 21.0.13.0.3) | 1.10.104 | Java 21.0.13.1 | 
| VMware Tanzu Distribution of OpenJDK, Java 17 | 17.0.6 up to 17.0.21.0.3 | 17.0.21.1+5 | OpenJDK 17.0.21.1+5 | 
| VMware Tanzu Distribution of OpenJDK, Java 21 | Up to 21.0.13.0.3 | 21.0.13.1+5 | OpenJDK 21.0.13.1+5 | 
| VMware Tanzu Distribution of OpenJDK, Java 25 | Up to 25.0.5.0.3 | 25.0.5.1+5 | OpenJDK 25.0.5.1+5 | 
| VMware Tanzu Distribution of OpenJDK, Java 11 | Not affected (Java 11 does not contain the affected code) | Not applicable | Release 11.0.33.1+5 is published with the same update | 
| Foundation Core for VMware Tanzu Platform (Ops Manager) | Before 3.1.19 and 3.3.11, and all 11.0 releases to date (UAA and CredHub with Java 25.0.4.1 or 25.0.5.0.3; tp-observability with Java 21.0.12.1 or 25.0.4.1) | 3.1.19, 3.1.20, 3.3.11 | UAA and CredHub with OpenJDK 25.0.5.1+5; tp-observability with OpenJDK 21.0.13.1 (3.3 line) | 
| Extended App Support for Tanzu Platform | Before 1.2.14 (Java 21.0.12 to 21.0.13.0.3) | 1.2.14 | Java 21.0.13.1 | 
| Tanzu Cloud Cache (p-cloudcache-tile) | 11.0.x before 11.0.2 | 11.0.2 | OpenJDK 21.0.13.1+5 | 
| API Gateway for VMware Tanzu Platform (Spring Cloud Gateway) | Before 2.4.12 (Java runtime in the affected range) | 2.4.12 | OpenJDK 17.0.21.1+5 | 
| Application Services for VMware Tanzu Platform | Before 3.3.24, 3.4.11 and 3.5.3 (Java runtime in the affected range) | 3.3.24, 3.4.11, 3.5.3 | OpenJDK 17.0.21.1+5 | 
| VMware Tanzu Data Flow (tile and Kubernetes) | Before 2.1.9 and 2.2.2 (Java runtime in the affected range) | 2.1.9, 2.2.2 | OpenJDK 17.0.21.1+5 | 
| Greenplum on Kubernetes | Before 1.2.2 (Java 21.0.13.0.3) | 1.2.2 | OpenJDK 21.0.13.1+5 | 
| GPText on Kubernetes | Before 1.0.2 (Java 21.0.13.0.3) | 1.0.2 | OpenJDK 21.0.13.1+5 | 
| VMware Tanzu Greenplum Platform Extension Framework (PXF) on Kubernetes | Before 1.0.2 (Java 17 runtime in the affected range) | 1.0.2 | Java 17.0.21.1 | 
| VMware Tanzu GemFire Operator for VMware Tanzu Platform (gemfire-operator-tile) | Before 11.0.2 (Java runtime in the affected range) | 11.0.2 | OpenJDK 17.0.21.1+5 | 
| GenAI tile | Before 10.4.8 and 11.0.2 | 10.4.8, 11.0.2 | Liberica 25.0.5.1+5 (genai 0.428.167 in 10.4.8, genai 0.547.32 in 11.0.2) | 

Java 11 runtimes are not affected. UAA, CredHub and tp-observability are components inside the Foundation Core releases. A fixed Foundation Core 11.0 release is not available yet.

**Unaffected from these releases:**

- Java Buildpack 5.5.0 (5.5.1 for the offline-performance package)
- Ruby Buildpack 1.10.104
- VMware Tanzu Distribution of OpenJDK, Java 17 17.0.21.1+5
- VMware Tanzu Distribution of OpenJDK, Java 21 21.0.13.1+5
- VMware Tanzu Distribution of OpenJDK, Java 25 25.0.5.1+5
- VMware Tanzu Distribution of OpenJDK, Java 11 (not affected: Java 11 does not contain the affected code)
- Foundation Core for VMware Tanzu Platform 3.1.19, 3.1.20, 3.3.11
- Extended App Support for Tanzu Platform 1.2.14
- Tanzu Cloud Cache 11.0.2
- API Gateway for VMware Tanzu Platform 2.4.12
- Application Services for VMware Tanzu Platform 3.3.24, 3.4.11, 3.5.3
- VMware Tanzu Data Flow 2.1.9, 2.2.2
- Greenplum on Kubernetes 1.2.2
- GPText on Kubernetes 1.0.2
- VMware Tanzu Greenplum Platform Extension Framework (PXF) on Kubernetes 1.0.2
- VMware Tanzu GemFire Operator for VMware Tanzu Platform 11.0.2
- GenAI tile 10.4.8, 11.0.2

This advisory will be updated as additional fixed versions are released.

**History**

2026-11-18: Initial vulnerability report published.

2026-11-18: Fixed versions released for Java Buildpack (5.5.0), Ruby Buildpack (1.10.104) and VMware Tanzu Distribution of OpenJDK (17.0.21.1+5, 21.0.13.1+5, 25.0.5.1+5).

2026-11-18: Updated with Tanzu Platform specific mitigation commands.

2026-11-19: Fixed versions released for Foundation Core for VMware Tanzu Platform (3.1.19, 3.3.10, 11.0.3), RabbitMQ PerfTest (2.26.0), RabbitMQ Stream PerfTest (1.9.0) and Java Buildpack (5.5.1).

2026-11-19: Fixed versions released for Extended App Support for Tanzu Platform (1.2.14) and Cloud Native Buildpacks for VMware Tanzu Platform (0.6.17, Java buildpack 12.4.1).

2026-11-23: Fixed versions released since 2026-11-19: Java Azure Buildpack (13.4.0), Tanzu Cloud Cache (11.0.2), API Gateway for VMware Tanzu Platform (2.4.12), Application Services for VMware Tanzu Platform (3.3.24, 3.4.11, 3.5.3), VMware Tanzu Data Flow (2.1.9, 2.2.2), Greenplum on Kubernetes (1.2.2), GPText on Kubernetes (1.0.2), VMware Tanzu GemFire Operator (11.0.2), GenAI tile (10.4.8, 11.0.2) and Tanzu Application Catalog services (tac-daedalus 0.144.2, tac-main-catalog-service 0.23.0, tac-catalog-manager-service 0.37.0, tac-heimdall 0.62.4, tac-parent-pom 4.1.1).

2026-11-24: Fixed versions released for VMware Tanzu Greenplum Platform Extension Framework (PXF) on Kubernetes (1.0.2).

2026-11-27: Fixed versions released for Foundation Core for VMware Tanzu Platform (3.1.20, 3.3.11).

**Contact**

**E-mail:** [\[email protected\]](https://support.broadcom.com/cdn-cgi/l/email-protection#c2b6a3acb8b7ecb2b1abb0b682a0b0ada3a6a1adafeca1adaf)

**VMware Tanzu Security Advisories** [https://tanzu.vmware.com/security](https://tanzu.vmware.com/security)

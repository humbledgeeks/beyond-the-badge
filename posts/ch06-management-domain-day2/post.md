---
title: "Beyond the Badge: A Knight's Journey | Chapter 6: VCF 9.1.2 Day 2, From Deployment to Operational Readiness"
slug: beyond-the-badge-chapter-6-vcf-9-1-2-day-2-operational-readiness
series: "Beyond the Badge: A Knight's Journey"
chapter: 6
author: Allen Johnson
publish_date: 2026-12-26
description: "Day 2 on a new VCF 9.1.2 management domain: health checks, NSX, backups, Active Directory sign-on with VCF SSO, certificates and licensing."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - VMware Cloud Foundation
  - VCF
  - VCF Operations
  - NSX
  - Active Directory
  - Backup
  - Home Lab
hero: hero/btb-ch06-hero.png
wp_id: 2927
---

*From Deployment to Operational Readiness*

In [Chapter 5](https://humbledgeeks.com/beyond-the-badge-chapter-5-deploying-vcf-9-1-2/), I completed a fresh deployment of VMware Cloud Foundation 9.1.2 in my HumbledGeeks Solutions lab. After applying several lessons learned from previous deployments, the installation completed successfully, including the deployment of a highly available, three-node NSX Manager cluster.

However, successfully deploying VCF is only the beginning. A completed installation wizard does not necessarily mean the environment is ready to support production workloads. There are still important Day 2 activities involving infrastructure validation, networking, security, identity management, backups and operational visibility.

Having deployed VVF and VCF in both my lab and customer environments, I want to approach this next phase much like I would approach a customer implementation. My objective is to establish a reliable foundation before introducing the VI workload domain, advanced NSX capabilities and eventually VMware vSphere Kubernetes Service.

As part of my Beyond the Badge journey, these activities will also provide hands-on experience that I can apply toward my upcoming VCAP certifications. Rather than simply studying the technology, I am building, configuring, validating and operating it.

## The Installation Is Only the Beginning

The order of the work matters as much as the work itself, so I planned it before touching anything:

1. **Licensing first.** In VCF 9.1, VCF Single Sign-On needs a VCF license on the management vCenter, so identity can't come before licensing.
2. **A baseline next.** I want a record of what the installer left me. Otherwise there's no way to tell later whether an alert is new.
3. **Backups before changes.** Connecting Active Directory changes how people sign in to vCenter and NSX. I want a good backup in place before that.
4. **Identity, then a look at security and operations.**

## Establishing the Baseline

[![An armored engineer reviews infrastructure health in an enterprise operations center.](images/btb-ch06-art-01-foundation-comes-to-life.png "Establishing the baseline. Concept illustration.")](images/btb-ch06-art-01-foundation-comes-to-life.png)

VCF Operations is the first place I looked. A baseline is only useful if it matches what you think you built, so I compared the inventory with Chapter 5: one VCF domain, one vCenter, one cluster, four hosts, 17 virtual machines and six datastores.

In the screenshot below, the counts across the top are what to check against your own design. The status on the right should show the vCenter collecting. If a count is off or the vCenter isn't collecting, sort that out before you trust anything else VCF Operations tells you.

[![The VCF Operations inventory page showing one VCF account, one vCenter, one cluster, four hosts, 17 virtual machines and six datastores, with the vCenter collecting.](images/btb-ch06-01-vcf-operations-inventory.png "The management domain as VCF Operations sees it. The object counts match the Chapter 5 build, and the vCenter is collecting.")](images/btb-ch06-01-vcf-operations-inventory.png)

The one finding on the hosts was a best practice rule for remote syslog on all four of them. There's no log target in the lab yet, so that waits for log management, which I cover below.

## Validating VCF Management Services

VCF 9.1 runs a set of services for itself: the identity broker, the software depot, fleet lifecycle, Salt and more. Licensing, backups and single sign-on all depend on them, so they get checked before anything else.

On this page, look at the version column. Every component should be on the same release as the rest of the stack, and here all ten are on 9.1.2. SDDC Manager also reports that it's on the latest version.

[![The VCF Management components list for hg-vcf-flexpod in VCF Operations, showing VCF Operations, VCF Automation, VCF services runtime, fleet lifecycle, identity broker, Salt, software depot, SDDC lifecycle and telemetry, all on version 9.1.2.](images/btb-ch06-02-vcf-management-components.png "The services VCF 9.1 runs for itself. Check that every component is on the same release, 9.1.2 here.")](images/btb-ch06-02-vcf-management-components.png)

## Validating the Management Domain

Next came vSphere itself:

- **vCenter.** Every health item in the appliance management interface is Good, on 9.1.2.0100, and vCenter takes its time from both domain controllers.
- **Hosts.** All four run ESXi 9.1.2.0.25946735 with NTP and DNS pointing at the domain controllers. The image compliance check came back with every host compliant.
- **vSphere HA.** On, with admission control reserving 25% of CPU and 25% of memory, which is one host's worth in a four-host cluster.
- **DRS.** Fully automated, with a cluster score of 100% and no recommendations waiting.

I also looked at capacity, because the workload domain's vCenter will live in this cluster. About 359 GB of the 1.5 TB of memory is in use. Even with one host down, there's plenty of room for it.

Storage stays on the Fibre Channel VMFS datastores from Chapter 5. Supplemental NFS v3 storage will be presented as part of a later configuration.

## Revisiting Our Network Design

A wrong MTU somewhere in the path can stay hidden until vMotion or the overlay gets busy, so this is worth checking on day one.

Each host has the two distributed switches from Chapter 5, each with two uplinks:

- **humbledgeeks-cl01-vds01** carries management on VLAN 16 and vMotion on VLAN 17.
- **humbledgeeks-cl01-vds02** is the NSX switch, carrying the host overlay.

Both switches are at MTU 9000. The VMkernel layout is the same on every host: management, vMotion on its own TCP/IP stack and two overlay tunnel endpoints. Large pings that weren't allowed to fragment passed on vMotion and on the overlay, and vMotion moved VMs between hosts without trouble.

In the screenshot, check that each switch has both uplinks connected and that the port groups sit on the VLANs you planned.

[![The Virtual switches page of a management host in the vSphere Client, showing the NSX switch humbledgeeks-cl01-vds02 and the distributed switch humbledgeeks-cl01-vds01, each with two uplinks, and the management port group on VLAN 16.](images/btb-ch06-04-host-virtual-switches.png "One host's view of the two switches. Both have two uplinks, and management is on VLAN 16.")](images/btb-ch06-04-host-virtual-switches.png)

## Validating the Three-Node NSX Manager Cluster

[![Three illuminated infrastructure nodes symbolize a single highly available NSX Manager cluster.](images/btb-ch06-art-02-three-guardians.png "Three managers, one cluster. Concept illustration.")](images/btb-ch06-art-02-three-guardians.png)

In my previous lab deployments, I used the Simple model, which gives you a single NSX Manager. With one appliance, vSphere HA can restart it after a host failure, but NSX Manager is unavailable until it's back. For this build, I selected High Availability in the installer, which deploys three NSX Managers as one cluster. I explained that choice in [Chapter 5](https://humbledgeeks.com/beyond-the-badge-chapter-5-deploying-vcf-9-1-2/). It matters even more now, because the workload domain will join this same NSX Manager cluster.

A three-node cluster only helps if the nodes don't share a host. VCF created a system rule that keeps the three NSX Managers on separate ESXi hosts. In the screenshot, look for the rule type, Separate Virtual Machines, all three managers listed as members and zero conflicts.

[![The VM/Host Rules page of the management cluster in the vSphere Client, showing the system rule humbledgeeks-anti-affinity-rule-nsxt of type Separate Virtual Machines, enabled with zero conflicts, containing the three NSX Manager VMs.](images/btb-ch06-03-nsx-manager-anti-affinity.png "The rule that keeps the three NSX Managers on separate hosts. It's enabled, with zero conflicts.")](images/btb-ch06-03-nsx-manager-anti-affinity.png)

Because of that rule, losing one host can only take out one manager. The cluster needs [two of its three members](https://techdocs.broadcom.com/us/en/vmware-cis/nsx/vmware-nsx/4-0/installation-guide/nsx-manager-cluster-requirements.html) to keep its quorum, so the other two keep the management plane running.

The cluster itself is Stable. All three managers run 9.1.2 with 13 services up on each, and the virtual IP is assigned to one of them. Look at the cluster status at the top, then make sure every node shows the same version and all of its services up.

[![The NSX Appliances page showing the cluster as Stable with a virtual IP, and three NSX Manager nodes on version 9.1.2.0.25929671, each with 13 services up.](images/btb-ch06-05-nsx-manager-cluster.png "A Stable cluster, a virtual IP, and three managers on the same version with all services up.")](images/btb-ch06-05-nsx-manager-cluster.png)

vCenter is registered as the compute manager, and the management cluster is prepared for NSX. All four hosts show NSX configuration Success and Up, with the Standard switch mode I selected in the installer in Chapter 5. On this page, the NSX Configuration and Status columns are the ones to check. The tunnels show Not Available, which is expected while there are no overlay segments yet.

[![The NSX Hosts page with the cluster humbledgeeks-cl01 prepared for overlay and vLCM, and four hosts each showing NSX configuration Success and status Up.](images/btb-ch06-06-nsx-host-transport-nodes.png "The management cluster prepared for NSX. All four hosts show Success and Up.")](images/btb-ch06-06-nsx-host-transport-nodes.png)

### The TEP Pool Was Already Full

Each host uses a tunnel endpoint, or TEP, for each active uplink on the NSX switch. My hosts have two, so four hosts need eight TEP addresses. In Chapter 5, I gave the installer a pool of exactly eight addresses for that reason, and noted that I'd have to extend it before adding a host.

Day 2 showed what that means in practice. With every address in use, NSX raised an IP Pool Usage Very High alarm on the pool, and VCF Operations picked it up as well. In the allocation view, look at the count next to the pool name. Eight of eight means there's nothing left to give.

[![The NSX IP Address Allocation dialog for the pool humbledgeeks-cl01-tep01, showing 8 of 8 addresses allocated.](images/btb-ch06-07-nsx-tep-pool-allocation.png "The TEP pool before I extended it. All eight addresses are allocated.")](images/btb-ch06-07-nsx-tep-pool-allocation.png)

A full pool doesn't hurt the hosts that already have their addresses. The trouble starts with the next host. Adding a host to this cluster needs two more addresses, and with none left, the task fails. Broadcom describes exactly that failure in [KB 417229](https://knowledge.broadcom.com/external/article/417229/expanding-vcf-9-cluster-fails-due-to-ip.html).

That's why I wanted it fixed before the workload domain. The workload domain will share this NSX Manager cluster, and its hosts will need TEP addresses of their own. I don't want to start that deployment with an exhausted pool and an open alarm in the NSX it depends on.

The fix is to add another range to the existing pool in NSX Manager, under Networking > IP Address Pools. NSX does warn that the pool is managed by VCF and that changes made directly in NSX can affect VCF workflows. But KB 417229 is Broadcom's guidance for this exact case in VCF 9: extend the range in NSX Manager, because VCF doesn't keep track of the pool's settings itself.

After I added the range, the alarm changed to Resolved.

[![The NSX Alarms page showing the IP Pool Usage Very High alarm for humbledgeeks-cl01-tep01 as Resolved, with two Remote Logging Not Configured alarms still open, and the user name blurred.](images/btb-ch06-08-nsx-tep-pool-alarm-resolved.png "The IP Pool Usage Very High alarm, now Resolved after the pool was extended. The two remote logging alarms wait for log management.")](images/btb-ch06-08-nsx-tep-pool-alarm-resolved.png)

The two remaining alarms are Remote Logging Not Configured. Like the host syslog finding, they wait for log management, so I suppressed them until then.

## Protecting the Private Cloud

[![A Knight safeguards an enterprise data vault, symbolizing backup and recovery.](images/btb-ch06-art-03-protecting-the-kingdom.png "Protecting the private cloud. Concept illustration.")](images/btb-ch06-art-03-protecting-the-kingdom.png)

By default, SDDC Manager and NSX keep their backups on the SDDC Manager appliance. That's the first thing to change, because a backup that lives inside the thing it protects won't help much when that thing is gone.

I pointed everything at an SFTP server that runs outside the VCF environment. Each time a component asked to trust the server, I compared its SSH host key fingerprint with the one I recorded when I built the server before accepting it.

All four backup configurations are in place. I've verified a successful first backup for two of them so far:

| Component | Schedule | Status |
|---|---|---|
| SDDC Manager | Daily at 23:55 UTC, plus a backup on every state change, keeping 7 | Configured. First backup verified successful |
| NSX | Every 4 hours, set by VCF | Configured. First backup verified successful |
| vCenter | File based, daily at 23:59, encrypted, keeping 7 | Configured. First backup started |
| VCF management services | Daily, with incremental backups every 4 hours, keeping 7 days | Configured. First backup started |

In the SDDC Manager screenshot, look at the Last Backup Status and the task list underneath. The status shows Successful, and both the backup operation and the task that configured backups for SDDC Manager and NSX completed. I took it right after that first backup and before I saved the schedule, which is why Automatic Backup still shows Disabled here.

[![The SDDC Manager Backup page showing the last backup status as Successful, with the backup and configuration tasks completed successfully in the task list.](images/btb-ch06-09-sddc-manager-first-backup.png "The first SDDC Manager backup completed successfully. The schedule was saved after this screenshot.")](images/btb-ch06-09-sddc-manager-first-backup.png)

The backup passphrase has to be between 12 and 20 characters, and it lives outside the lab, because a backup you can't decrypt isn't much of a backup.

Additional backup validation can continue in the background: confirming the vCenter and VCF management backups, watching the scheduled runs and testing a restore. VCF Operations also needs an image based backup, which I'll add alongside that work.

## Centralizing Identity and Access

[![A key and a secure access console symbolize centralized identity and authentication.](images/btb-ch06-art-04-keys-to-the-kingdom.png "Centralized identity. Concept illustration.")](images/btb-ch06-art-04-keys-to-the-kingdom.png)

I don't want to run a private cloud on shared administrator accounts. But I also don't want to lock myself out, so the local administrator accounts stayed in place the whole time.

VCF uses my existing Active Directory, with domain controllers that run outside VCF, and it connects to them over LDAPS. Before starting, I checked LDAPS on both domain controllers. Both answer over TLS 1.3 with certificates that match their names and are issued by my lab root CA. I exported the root CA certificate in PEM format, because VCF needs it to trust the domain controllers.

VCF SSO is configured in VCF Operations, under Identity & Access, in four steps:

1. **Deployment mode.** I chose Instance, the recommended mode, with its own identity broker appliance.
2. **Identity provider.** Active Directory over LDAP, with LDAPS and the root CA certificate. Instead of listing the domain controllers, I let the broker find them through DNS. I also turned on on-demand lookup, so users and groups are looked up in Active Directory when they're needed instead of all being synced ahead of time. The test login with a directory account came back successful.
3. **vCenter and NSX.** Both were enabled for SSO.
4. **VCF roles.** Assigned to directory groups.

When it's done, every step shows Completed and the progress bar reads 100%.

[![The Configure VCF SSO page in VCF Operations at 100%, with Choose Deployment Mode, Configure Identity Provider, Enable SSO for vCenter and NSX, and Assign VCF Roles all Completed.](images/btb-ch06-10-vcf-sso-setup-complete.png "The four VCF SSO steps, all Completed.")](images/btb-ch06-10-vcf-sso-setup-complete.png)

Step 3 deserves a pause. The confirmation says enabling VCF SSO disables vCenter's current authentication source. From then on, directory users only get in through VCF role assignments, which makes step 4 less optional than its label suggests. Local accounts such as administrator@vsphere.local keep working.

For roles, VCF 9.1.2 offers SDDC Viewer, SDDC Administrator, VCF Viewer and VCF Administrator. I gave my infrastructure admin group the VCF Administrator role, scoped to every component on the identity broker. Because on-demand lookup is on, the group list starts empty, and you find a group with On-Demand Search. In the screenshot, check the group's domain, the role and that it was provisioned on demand. A read-only group with VCF Viewer can come later.

[![The Assign VCF Roles page showing the group Infra_Admins from humbledgeeks.com, provisioned on demand, with the VCF Administrator role.](images/btb-ch06-11-vcf-role-assignment.png "The infrastructure admin group from Active Directory, provisioned on demand, with the VCF Administrator role.")](images/btb-ch06-11-vcf-role-assignment.png)

The VCF Management tab listed three more components that can use the broker: VCF Operations, VCF Automation and Salt RaaS. I joined all three. Each one should show as configured with the identity broker.

[![The VCF Management tab of the VCF SSO Overview, showing Automation Appliance, Operations Appliance and Salt RaaS all configured with the identity broker.](images/btb-ch06-12-vcf-management-sso-joined.png "VCF Operations, VCF Automation and Salt RaaS joined to the identity broker.")](images/btb-ch06-12-vcf-management-sso-joined.png)

Then the real proof. The NSX Manager login page now offers VCF SSO as the login method, and my directory account signed straight in.

[![The NSX Manager login page with VCF SSO selected as the login method.](images/btb-ch06-13-nsx-login-vcf-sso.png "After VCF SSO is enabled, the NSX Manager login page offers VCF SSO.")](images/btb-ch06-13-nsx-login-vcf-sso.png)

[![The NSX Manager home page after signing in with a directory account through VCF SSO, with the user name blurred.](images/btb-ch06-14-nsx-directory-login.png "Signed in to NSX with an Active Directory account through VCF SSO.")](images/btb-ch06-14-nsx-directory-login.png)

Finally, I signed in with each local administrator account again. They all still work, so I still have a way in if the directory or the broker ever has a bad day.

## Reviewing Security and Certificates

This part was a review, not a change. I don't replace certificates or rotate passwords without a reason.

VCF Operations shows the management certificates in one place: 18 of them across nine VCF management components, all Active. On this page, the expiry column is the one to watch. Most are issued by the VMware Certificate Authority, and none expire soon. The certificates for vCenter, NSX, SDDC Manager and the hosts, under VCF Instances, are fine as well. Auto-renewal is available but turned off, and that's a decision for another day.

[![The VCF Management certificates page in VCF Operations showing 18 active certificates across nine VCF components, with the certificate type and expiry of each.](images/btb-ch06-15-certificate-overview.png "Every management certificate in one view. All 18 are Active, and none expire soon.")](images/btb-ch06-15-certificate-overview.png)

In SDDC Manager's password management, all ten managed accounts are Active, with nothing expired or disconnected.

## Licensing and Lifecycle Readiness

Licensing came first in practice, because single sign-on depends on it. The VCF license covers 144 cores across the four management hosts, and the management vCenter is fully licensed with no issues.

In the screenshot, compare used, available and allocated capacity, then check the vCenter row at the bottom. Fully Licensed should read Yes. The 168 available cores are what the workload domain hosts will draw from.

[![The VCF Operations Licenses and Registration page showing 144 cores and 4 hosts licensed, the VMware Cloud Foundation license with 144 cores used and 168 available, and the management vCenter fully licensed.](images/btb-ch06-16-vcf-licensing.png "144 cores in use, 168 still available, and the management vCenter fully licensed.")](images/btb-ch06-16-vcf-licensing.png)

The software depot is connected to Broadcom. One small cleanup note: the depot had also scheduled upgrade binaries for 9.1.0 and 9.1.1. Those are older than what's running, so they're only taking up space.

## Establishing Operational Visibility

In VCF Operations, the VCF integration is collecting through the cloud proxy, and so are the management vCenter and NSX underneath it. Expand the VCF account on the Integrations page, and each instance should show Collecting.

[![The VCF Operations Integrations page with the VCF account hg-vcf-flexpod expanded, showing the management vCenter and NSX both collecting through the cloud proxy.](images/btb-ch06-17-vcf-operations-collection.png "The VCF account expanded, with the management vCenter and NSX both collecting.")](images/btb-ch06-17-vcf-operations-collection.png)

While I was there, an "Objects are not receiving data from adapter instance" alert appeared on the vCenter. Collection was running fine, so I waited, and it cleared on its own a few minutes later.

Log management will be addressed in an upcoming chapter. That's why the remote logging findings on the hosts and NSX are waiting. Once it's deployed, ESXi, NSX, vCenter and SDDC Manager can all point at the same target in one pass.

## Day 2 Readiness Results

| Area | Result | Notes |
|---|---|---|
| Licensing | Passed | 144 cores licensed, vCenter fully licensed |
| Platform baseline | Passed | Ten management components on 9.1.2 |
| vSphere | Passed | HA, DRS, image compliance |
| Networking | Passed | MTU 9000, vMotion working |
| NSX | Passed | Stable three-node cluster on separate hosts, four hosts prepared, TEP pool extended |
| Backups | Configured | All four configured. SDDC Manager and NSX first backups verified successful |
| Identity | Passed | VCF SSO with Active Directory over LDAPS, local access confirmed |
| Certificates and passwords | Passed | All active, nothing expiring soon |
| Operations | Passed | VCF, vCenter and NSX collecting |
| Log management | Upcoming chapter | Remote logging alarms suppressed until then |

## Certification Corner

Here's where this chapter's work meets the exam guides, without claiming more than I actually did.

In the [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide):

- Objective 4.35 is completing VCF Operations Day 2 operational tasks.
- Objective 4.46 is configuring VCF SSO using Identity and Access Management. That's the whole identity section of this chapter.

In the [VCAP VCF Operations exam guide](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide):

- Objective 4.1 is completing Day 2 tasks in VCF Operations.
- Objective 4.14 is fleet management activities, which includes certificates, passwords and single sign-on.
- Objective 4.15 is managing VCF licensing with VCF Operations.

The exams are written against VCF 9.0, and I'm running 9.1.2. Some screens and options may look different, so go back to the exam guide and the 9.0 documentation as well.

## Let's Learn Together

This week's study group topic is Day 2 order of operations.

What do you do first after a deployment, and why? Have you ever locked yourself out while connecting an identity source? And where do your backups actually live?

Join the conversation in the VCP-VCF-StudyGroup channel on Discord. It's informal and open to everyone. If you'd like to join, please reach out to me on LinkedIn.

## Lessons Learned

- **Check the TEP pool before you need it.** Four hosts with two tunnel endpoints used every address the installer gave me. Extending it ahead of time was quick. Finding out while adding a fifth host means a failed task first.
- **VCF SSO changes how vCenter signs people in.** Read the confirmation in step 3, have your role assignments ready, and keep the local accounts working.
- **Back up before you change anything.** Having the first backups done before connecting Active Directory meant I had a way back if something went wrong.

[![A Knight proceeds from an operational private cloud toward the next infrastructure deployment.](images/btb-ch06-art-05-operational-readiness.png "From the management domain to the workload domain. Concept illustration.")](images/btb-ch06-art-05-operational-readiness.png)

## The Road Ahead

The management domain is licensed, healthy, backed up and using Active Directory for sign-in. Now it's time to build on it.

In Chapter 7, I'll deploy the VI workload domain using the existing NSX infrastructure. Here's what's coming up:

- Deploying the VI workload domain
- Configuring the existing NSX infrastructure for the workload domain
- Presenting supplemental storage
- Configuring NSX networking using my existing VLANs
- Validating the integration between the management and workload domains
- Configuring VCF Operations and developing practical operational use cases
- Deploying VMware vSphere Kubernetes Service (VKS)
- Redeploying my DOOM application and additional Kubernetes use cases
- Beginning a deeper walkthrough of the three VCAP exam blueprints

The immediate objective is to complete the core VCF 9.1.2 infrastructure. Once that's in place, I'll move into the more advanced operational and certification-focused work.

Back to the lab!

Technology never stops evolving, and neither should we.

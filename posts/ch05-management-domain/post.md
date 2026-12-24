---
title: "Beyond the Badge: A Knight's Journey | Chapter 5: Deploying VCF 9.1.2"
slug: beyond-the-badge-chapter-5-deploying-vcf-9-1-2
series: "Beyond the Badge: A Knight's Journey"
chapter: 5
author: Allen Johnson
publish_date: 2026-12-22
description: "A fresh VCF 9.1.2 management domain installation: three NSX Managers on four hosts and the NSX settings I changed before clicking Deploy."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - VMware Cloud Foundation
  - VCF
  - VCF Installer
  - NSX
  - Cisco UCS
  - NetApp
  - Home Lab
hero: hero/btb-ch05-hero.png
wp_id: 2897
---

*A Fresh Management Domain Installation*

## Where We Left Off

In [Chapter 4](https://humbledgeeks.com/beyond-the-badge-chapter-4-tearing-down-to-build-back-up/), I tore down the old environment, reinstalled ESXi 9.1.2 on all eight blades and cleaned up everything the new deployment depends on.

Four of those hosts were waiting for the next step. It's time to give them something to do.

This is a brand new VMware Cloud Foundation 9.1.2 installation, not an upgrade. I've deployed VCF several times, both in my own lab and in customer environments, so I could have repeated what I already know. But I tore down a working environment to challenge myself and try different deployment options as part of my VCAP preparation.

I already did a screen by screen walkthrough in [my VCF 9.1 deployment article](https://humbledgeeks.com/zero-to-vcap-deploying-vmware-cloud-foundation-91-screen-by-screen/), so I'm not going to repeat every page. This time I want to focus on the decisions, why I made them and the NSX settings I changed before I clicked Deploy.

## Starting a Fresh VCF 9.1.2 Deployment

Everything starts from the VCF Installer. The depot was already connected and the 9.1.2 binaries were already downloaded.

[![The VCF Installer home page. The depot connection is active and the VMware Cloud Foundation 9.1.2.0 binaries are downloaded.](images/btb-ch05-01-installer-home.png "The depot is connected and the 9.1.2 binaries are ready to go.")](images/btb-ch05-01-installer-home.png)

I like to have that done ahead of time. If there's a problem with the depot or a download, I'd rather find out before I'm halfway through the wizard.

From there, I opened the Deployment Wizard, picked VMware Cloud Foundation and chose to deploy a new VCF fleet.

[![The Deployment Paths page with Deploy a new VCF fleet selected.](images/btb-ch05-02-deployment-paths.png "A new fleet, because I'm starting from scratch.")](images/btb-ch05-02-deployment-paths.png)

The wizard also asks if you have an existing vCenter, VCF Operations or VCF Automation you want to bring in. I left all of those unchecked. My vSphere Foundation environment is separate, and I want it to stay that way. Nothing in this deployment touches it.

## Why I Chose High Availability This Time

In my previous lab deployments, I used the Simple model, which gives you a single NSX Manager. It works, and it's easier on resources. But I've already done it.

This time I wanted hands-on experience with a three-node NSX Manager cluster, so I selected High Availability with the Small deployment size. It's the biggest difference between this installation and the ones I've done in my lab before.

[![The Size Options page with the High Availability model and the Small size selected, listing the vCPU, memory and disk for each component.](images/btb-ch05-03-size-options.png "High Availability with the Small size.")](images/btb-ch05-03-size-options.png)

With three NSX Managers, I can lose one and still have a working management and control plane. The cluster needs [two of its three members running](https://techdocs.broadcom.com/us/en/vmware-cis/nsx/vmware-nsx/4-0/installation-guide/nsx-manager-cluster-requirements.html) to keep its quorum. Lose two, and you lose the ability to make changes until the cluster is recovered.

With the Simple model, there's only one appliance. vSphere HA can restart it if a host fails, but you're without NSX Manager until it comes back. Broadcom compares both in its [NSX Manager models](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/design/vmware-cloud-foundation-concepts/vcf-networking-management-and-control-plane.html), including the anti-affinity rule that keeps the three nodes on different hosts.

Keep in mind that this protects the management side of NSX. It isn't a replacement for redundant uplinks, Edge nodes or backups.

It also gives me more to work with after the installation. Managing and troubleshooting a cluster is different from looking after a single appliance, and I'd rather learn that in my lab than in front of a customer.

### Do I Have Enough Resources?

The whole stack asks for 106 vCPUs, 335 GB of memory and about 8.5 TB of disk. My four hosts have 144 physical cores and 1,536 GB of memory between them.

Don't read that as 106 out of 144. A vCPU isn't a physical core, and raw capacity isn't the same as usable capacity. The question I ask is what happens when a host is missing. With one host down, I'd still have 108 cores and 1,152 GB of memory before any overhead. That's comfortable for my lab, but I haven't tested a host failure yet.

### The VCF Automation Exception

There's one exception, and it's easy to miss. Look at the small warning next to VCF Automation.

[![A note on the Size Options page explaining that VCF Automation does not support high availability at the Small size.](images/btb-ch05-04-vcf-automation-note.png "VCF Automation doesn't get high availability at this size.")](images/btb-ch05-04-vcf-automation-note.png)

At the Small size, VCF Automation is deployed as a single node, even when you pick High Availability. Broadcom's [VCF Automation models](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/design/vmware-cloud-foundation-concepts/vcf-automation-deployment-models.html) page is clear that a single node has no high availability at the application level. You can resize it to Medium later, and it scales out to three nodes.

[![Conceptual comparison of three NSX Manager nodes and a single VCF Automation node in Allen's High Availability Small deployment.](images/btb-ch05-art-01-high-availability-small.png "High Availability Small: three NSX Managers, with a single-node VCF Automation deployment. Concept illustration of these two components only.")](images/btb-ch05-art-01-high-availability-small.png)

For my lab, that's a tradeoff I'm fine with. In a customer design, I'd want to have that conversation before the design is signed off, not after. Selecting High Availability doesn't mean every component is highly available.

## Customizing the VCF 9.1.2 Network Configuration

The defaults here are a good starting point, but they didn't match my lab, so I chose Customize.

[![The Network Options page with shared management networks, Full Stack VPC and Centralized Connectivity selected.](images/btb-ch05-05-network-options.png "What I changed from the defaults.")](images/btb-ch05-05-network-options.png)

By default, the installer wants separate VLANs for the ESX hosts and for the management virtual machines. Mine share a single management VLAN, so I told it to use the same network for both. It keeps a small lab simple. In production, I'd look at the security and isolation requirements first.

For the VPC configuration, I stayed with Full Stack VPC, which is the recommended option. It uses the NSX overlay, and that's a big part of what I want to learn.

For VPC gateway connectivity, I chose Centralized instead of Distributed. Distributed routes north-south traffic directly from the hosts. Centralized sends it through NSX Edge nodes, and that's what I'm planning to build. Those nodes don't exist yet, and that's okay. The connectivity is [configured after the deployment](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/building-your-private-cloud-infrastructure/managing-network-connectivity-in-vcenter/managing-centralized-network-connectivity-with-edge-clusters.html), and the Edge cluster needs at least two nodes.

## Choosing Principal Storage

[![The Storage page with VMFS on Fibre Channel selected instead of vSAN or NFS v3.](images/btb-ch05-06-storage-type.png "VMFS on Fibre Channel for the management domain.")](images/btb-ch05-06-storage-type.png)

I'm using VMFS on Fibre Channel, backed by my NetApp array. This is the datastore I wiped and rebuilt in Chapter 4.

Slow down on this page. What you select here is the principal storage for the first cluster, and Broadcom's documentation says [the principal storage type for a cluster can't be changed](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/deploy-a-new-vcf-fleet-or-a-new-vcf-instance.html). You can add other clusters with a different type later. I'm also planning to add NFS v3 storage from my NetApp AFF A300 later. That will be supplemental storage, not a replacement for this.

## Where the DNS Work Pays Off

Remember the 25 DNS records from the last chapter?

The wizard can fill in every name for you. I gave it my prefix and my domain, and it generated the full list. Then I clicked Validate All.

[![The Pre-Fill Generated FQDNs window with all 16 component names validated in green.](images/btb-ch05-07-fqdns-validated.png "Sixteen names, all green.")](images/btb-ch05-07-fqdns-validated.png)

There are 16 names here instead of 25 because some of those records are for the workload domain, the Edge nodes and other things I haven't built yet.

Broadcom asks for [forward and reverse records](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/planning-and-preparation/vcf-components-fqdns-and-ip-addresses/first-vcf-instance-fqdns-and-ip-addresses.html) for the VCF components. I had already checked both against my two domain controllers, which live outside of VCF. Doing that ahead of time turned this page into one click.

The next page covers the instance name, the domain name, DNS and NTP.

[![The General Information page with the instance name, management domain name, DNS and NTP servers filled in and Autogenerate passwords selected.](images/btb-ch05-08-general-information.png "The basics, with Autogenerate passwords turned on.")](images/btb-ch05-08-general-information.png)

Every component gets its DNS and time settings from here, so they need to be the same ones the hosts already use. When the clocks don't agree, certificates and sign-ins are usually the first things to complain.

I left Autogenerate passwords turned on. The installer creates the passwords for the new appliances, and you can look them up once the deployment starts. Save them in your password manager. If your company has its own password process, use that instead.

## Preparing and Validating the Management Hosts

This is the page that tells you if you prepared your hosts properly.

[![The Hosts page with four hosts validated, their fingerprints confirmed and a green Capacity Overview message.](images/btb-ch05-09-hosts-capacity.png "Four hosts, four confirmed fingerprints and a green capacity check.")](images/btb-ch05-09-hosts-capacity.png)

All four connected by name and the capacity check came back green, without the warning I had last time.

Don't just click through the fingerprints. That's your chance to confirm you're adding the host you think you're adding, so compare them with what the hosts show.

A green check here means the installer is happy with the resources. It doesn't mean the hardware is supported or that the design can survive a failure. That part is still on you.

## The NSX Settings I Changed Before Deploying

This is the part I really wanted to share.

On previous deployments, I got through most of the installation only to run into problems when the installer prepared the hosts for NSX. I didn't want to do that again. This time, I made three changes while I was still in the wizard instead of waiting for something to fail.

### An IP Pool for the Overlay

[![The Networks page with the vMotion network on VLAN 17 and the NSX overlay network on VLAN 32 using an IP pool.](images/btb-ch05-10-vmotion-and-overlay.png "vMotion and the NSX overlay. Check the IP assignment mode.")](images/btb-ch05-10-vmotion-and-overlay.png)

NSX needs an address on the overlay network for each tunnel endpoint, or TEP. Those are what the hosts use to carry overlay traffic between each other.

The wizard sets this to DHCP by default. I don't run DHCP on that VLAN, so nothing would have answered. I changed it to IP Pool and gave it a range. NSX [supports both](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/advanced-network-management/transport-zones-and-transport-nodes/create-an-ip-pool-for-tunnel-endpoint-ip-addresses.html), so use DHCP if you have it on that network.

Broadcom's planning guide calls for one address for each active uplink on each host. I have two active uplinks on the NSX switch and four hosts, so I planned for eight addresses. My pool has exactly eight. If I add a host to this cluster, I'll have to extend the pool first.

If you're planning to grow, give yourself more room than I did.

### A Separate Switch for NSX

Next is the distributed switch. I picked the NSX Traffic Separation profile.

[![The Distributed Switch page with the NSX Traffic Separation profile highlighted.](images/btb-ch05-11-switch-profiles.png "Two switches, each with its own pair of network adapters.")](images/btb-ch05-11-switch-profiles.png)

The default profile puts everything on one distributed switch. This one creates two, each with its own physical adapters. One is dedicated to the NSX overlay, and the other carries everything else, including management and vMotion.

My blades present six network adapters to ESXi, so I have enough to keep them apart. It also means the NSX settings live on their own switch. When I change something there, I'm not touching the switch my management traffic depends on.

### MTU 9000 Has to Match End to End

The vMotion network and the NSX switch are both set to an MTU of 9000. Typing that number into the wizard only takes care of the virtual side.

The same size has to be supported along the entire path. In a lab like mine, that means the VMkernel ports, the distributed switches, the vNICs and fabric interconnects in Cisco UCS, the physical switches and any gateway the traffic has to cross. If one piece in the middle is set lower, small packets still get through, so everything looks fine until something sends a large one.

Broadcom's [MTU guidance](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/advanced-network-management/transport-zones-and-transport-nodes/mtu-guidance.html) calls for at least 1600 for NSX, recommends 1700 and suggests 9000 for the best performance, as long as the physical network supports it and is set for it.

I'd validate that from host to host with large packets that aren't allowed to fragment, on both the vMotion and the overlay networks. The installer has its own network checks, but I wouldn't count on those as proof that jumbo frames work everywhere.

### Standard Instead of the Default Mode

Then I opened the second switch and scrolled down to the NSX section. If you only remember one thing from this article, make it this one.

[![The NSX section of the second distributed switch, with the option to apply the default virtual switch mode highlighted.](images/btb-ch05-12-nsx-switch-default-mode.png "It's just a checkbox, and it's easy to scroll right past it.")](images/btb-ch05-12-nsx-switch-default-mode.png)

When that box is checked, the switch inherits the default mode from NSX Manager. In a new VCF 9 deployment, [that default is Enhanced Data Path](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-0/advanced-network-management/administration-guide/transport-zones-and-transport-nodes/enhanced-datapath-1.html).

Enhanced Data Path is built for better network performance, and it's a good option when your network adapters and drivers support it. It wasn't the right choice for the adapters in my Cisco UCS blades.

So I unchecked the box, and the installer showed me the options. I selected Standard.

[![A knight choosing Standard rather than Enhanced Data Path on a blueprint, representing a hardware compatibility decision.](images/btb-ch05-art-02-nsx-choosing-standard.png "Choose the NSX operational mode according to NIC and driver support. Standard was appropriate for my lab.")](images/btb-ch05-art-02-nsx-choosing-standard.png)

This is what it looks like in the wizard.

[![The NSX section of the second distributed switch with the default mode unchecked and Standard selected as the Operational Mode.](images/btb-ch05-13-nsx-switch-standard-mode.png "Box unchecked, Standard selected.")](images/btb-ch05-13-nsx-switch-standard-mode.png)

Broadcom describes Standard as compatible with the broadest set of hardware, without the latest performance improvements. That's exactly what I need in this lab. I wanted to work with the hardware I have, not fight with it halfway through the deployment.

Don't let the names confuse you. Standard here is the NSX operational mode on a distributed switch. It isn't the old vSphere Standard Switch. And Enhanced Datapath Standard, right below it, is still Enhanced Data Path.

I can't tell you that each of the three changes fixed something on its own, because I didn't test them one at a time. The operational mode is the one that matters for my hardware. The other two fit how my network is built.

### Check Your Own Adapters First

You don't have to find this out the hard way. Run this on the ESXi host before you deploy:

```bash
esxcfg-nics -e
```

It's a read-only command that shows whether each adapter supports Enhanced Data Path. William Lam explains it in [Is my NIC supported with Enhanced Data Path (EDP) with VCF 9.0](https://williamlam.com/2025/06/is-my-nic-supported-with-enhanced-data-path-edp-with-vcf-9-0.html), and he also shows where to find it in the Broadcom Compatibility Guide. He wrote it for 9.0, but the option is in the 9.1.2 wizard as well.

If your adapters do support it, you may want to leave the default alone. This isn't a setting to change just because I did. It's a setting to check.

## Validate, Then Deploy

The NSX Manager page is where the High Availability choice shows up again. It asks for one name for the cluster and one for each of the three appliances.

[![The NSX Manager page with the cluster name and three appliance names validated.](images/btb-ch05-14-nsx-manager.png "One cluster name and three appliances.")](images/btb-ch05-14-nsx-manager.png)

Before it builds anything, the installer runs its validation checks.

[![The Validate and Deploy page showing all 15 validations with a status of Succeeded.](images/btb-ch05-15-validation-succeeded.png "All 15 checks succeeded.")](images/btb-ch05-15-validation-succeeded.png)

All 15 succeeded. No errors and no warnings. That felt good!!

These checks confirm that the installer has what it needs. They don't replace the testing you do after the deployment.

Before you go any further, download the JSON spec. It's a record of what you entered, and it gives you a starting point if you ever need to run the same deployment again.

Treat that file as sensitive. Broadcom's documentation says it doesn't include the passwords, but it does describe your environment, including hostnames, IP addresses and VLANs. Keep it somewhere private, and review what's in it before you share it with anyone.

Then I clicked Deploy.

[![The deployment progress page with vCenter and SDDC Manager complete and the vSphere cluster nearly finished.](images/btb-ch05-16-deployment-in-progress.png "vCenter and SDDC Manager are done, and the cluster is almost there.")](images/btb-ch05-16-deployment-in-progress.png)

You can watch each stage and every task inside it. If something does stop, this is where you find out exactly which task it was. This is also where you'll find Review Passwords.

And then came the NSX stage, the one I was watching closely.

It went straight through. All 99 tasks completed in just under 40 minutes. No retries and no going back to fix something.

## VCF 9.1.2 Management Domain Deployment Results

A fresh VCF 9.1.2 management domain with three NSX Managers, on the first attempt.

[![The installer reporting that the deployment completed successfully, with the duration of each stage.](images/btb-ch05-17-deployment-completed.png "Congratulations! Your deployment completed successfully!")](images/btb-ch05-17-deployment-completed.png)

Here's how long the stages took in my lab:

| Stage | Duration |
|---|---|
| vCenter | 21 minutes |
| SDDC Manager | 23 minutes |
| NSX | 40 minutes |
| VCF Management Platform | 1 hour 29 minutes |
| Operations appliance | 1 hour 3 minutes |
| VCF Management Services | 1 hour 10 minutes |
| VCF Automation | 1 hour 43 minutes |

Those are rounded, and I didn't capture the time for the vSphere cluster stage. Some stages may overlap, so don't add them up. Your numbers will be different, but this isn't a quick one. Start it when you have plenty of time, or let it run overnight.

## What I Took Away From This

The deployment was the easy part. The work that made it easy happened before I clicked Deploy.

DNS was ready. The hosts had the right names, the right time and the right certificates. The datastore was clean. And I knew what to look for with NSX because it had stopped me before.

Those earlier installs were frustrating at the time, but they taught me what to check. This time I spent a few extra minutes in the wizard, and the NSX stage went through without a problem.

One reminder. My blades are older and aren't on the [Broadcom Compatibility Guide](https://compatibilityguide.broadcom.com/) for this release. That's okay for a learning lab, but it isn't a design to copy for production.

## Certification Corner

I didn't find an objective in any of the three exam guides that says "deploy a management domain." But the decisions in this chapter come back in the [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide):

- Objective 4.3 is deploying a workload domain cluster with supported storage other than vSAN. That's the same principal storage decision I made here.
- Objective 4.49 is configuring NSX components. Uplinks, overlay addressing and the switch mode are all part of understanding how a host is prepared.
- Objective 4.55 is deploying and managing a Virtual Private Cloud. The choice between centralized and distributed connectivity starts in this wizard.

When you study, don't just remember which option you selected. Be able to explain why, and what would make you choose the other one.

The exams are written against VCF 9.0, and I'm running 9.1.2. Some of these screens and options are newer, so go back to the exam guide and the 9.0 documentation as well.

## Let's Learn Together

This week's study group topic is deciding how much availability you really need.

If you only had four hosts, would you pick Simple or High Availability? What would change your mind? And which default setting has caught you by surprise during a deployment?

Join the conversation in the VCP-VCF-StudyGroup channel on Discord. It's informal and open to everyone. If you'd like to join, please reach out to me on LinkedIn.

## What's Next?

[![HumbledGeeks knight looking toward a completed foundation with four servers and a future expansion blueprint.](images/btb-ch05-art-03-management-domain-complete.png "The management domain is deployed. Day 2 configuration and the workload domain are next.")](images/btb-ch05-art-03-management-domain-complete.png)

The management domain is up and running, but I'm not done with it yet.

In the next chapter, I'll take care of the Day 2 items: licensing, backups, connecting Active Directory for sign-in and validating NSX and VCF Operations. I want to know this foundation is solid before I build on it.

After that, the other four hosts get their turn, and I'll deploy the workload domain.

Back to the lab!

Technology never stops evolving, and neither should we.

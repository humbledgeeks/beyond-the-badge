---
title: "Beyond the Badge: A Knight's Journey | Chapter 4: Tearing Down to Build Back Up"
slug: beyond-the-badge-chapter-4-tearing-down-to-build-back-up
series: "Beyond the Badge: A Knight's Journey"
chapter: 4
author: Allen Johnson
publish_date: 2026-12-29
description: "The old VCF lab comes down: DNS cleanup, a fresh ESXi 9.1.2 install on every blade, new host certificates and a clean datastore."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - VMware Cloud Foundation
  - VCF
  - ESXi
  - Cisco UCS
  - NetApp
  - DNS
  - Home Lab
hero: hero/btb-ch04-hero.png
wp_id: 2871
---

<!-- Revised 2026-12-18 from Allen's review. Title confirmed by the hero artwork. -->

## Where We Left Off

In [Chapter 3](https://humbledgeeks.com/beyond-the-badge-chapter-3-the-roadmap-to-three-vcaps/), I laid out the roadmap: three exams, the order I'm taking them in and the dates I'm working toward.

Now it's time to get my hands dirty.

Before I can build VMware Cloud Foundation 9.1.2, the old environment has to go. This chapter covers the teardown, the cleanup nobody likes to talk about and the first real steps of the new build: a fresh install of ESXi 9.1.2 on the blades, new certificates on the hosts and a clean datastore.

This isn't meant to be an installation guide. I'd rather show you what I did, why I did it and where I had to stop and look twice.

## What Was Running

This is one of the hosts right before I started. It was on ESXi 9.1.1, with 63 days of uptime, five virtual machines and a connection to the old vCenter.

[![Host Client summary of dc3-hst-esxi01, a Cisco UCS B200 M4, before the teardown. It shows 56 logical processors, 512 GB of memory, five virtual machines, 63 days of uptime and the ESXi 9.1.1 image profile.](images/btb-ch04-01-before-esxi-911-host.png "dc3-hst-esxi01 before the teardown, still running ESXi 9.1.1.")](images/btb-ch04-01-before-esxi-911-host.png)

There was nothing wrong with it. That's what makes tearing it down feel a little strange.

But I said in Chapter 1 that I wanted to go through the entire process again, and you can't do that by upgrading what's already there. An upgrade would have given me a newer version. It wouldn't have made me think through the names, the networks, the storage and the order everything has to happen in.

## What Had to Survive

Not everything gets torn down.

My two domain controllers run on their own ESXi hosts, outside of VCF. They stayed up the entire time, which matters more than you'd think. The new deployment depends on DNS before the first VCF component even exists.

The physical infrastructure stays as well. The Cisco UCS chassis, the fabric interconnects, the Meraki switches and the NetApp arrays didn't change. All eight blades are still right where they were.

[![Cisco UCS Manager server list for Chassis 1, showing Server 1 through Server 8 with an overall status of OK, along with cores, threads and memory. The serial numbers are covered.](images/btb-ch04-02-ucs-server-list.png "All eight blades in Cisco UCS Manager. The hardware isn't changing, only what runs on it.")](images/btb-ch04-02-ucs-server-list.png)

So this is really a software rebuild. The hardware, the cabling and the storage arrays are the same ones I covered in Chapter 2. What changes is everything that runs on top of them.

## Which Blade Is Which Host

Before reinstalling anything, I had to decide which blades go to which domain.

In [Chapter 2](https://humbledgeeks.com/beyond-the-badge-chapter-2-back-to-the-lab-building-the-foundation/), I mentioned that they don't all have the same memory, so the split matters.

UCS Manager makes this easy to check. It shows the processors, the core counts and the memory for every blade, so I didn't have to rely on my memory.

[![Cisco UCS Manager summary for Server 4, a B200 M4 with two processors, 36 cores, 72 threads and 524288 MB of memory. The serial number and unique identifiers are covered.](images/btb-ch04-03-ucs-server-4-summary.png "The summary for Server 4 in UCS Manager.")](images/btb-ch04-03-ucs-server-4-summary.png)

[![Cisco UCS Manager CPU inventory for Server 5, showing two Intel Xeon E5-2680 v4 processors with 14 cores each at 2.4 GHz.](images/btb-ch04-04-ucs-server-5-cpus.png "The CPU inventory for Server 5.")](images/btb-ch04-04-ucs-server-5-cpus.png)

I didn't assign the hosts by the order of the slots in the chassis. I wanted the four matching blades in my management domain so I would have a consistent hardware baseline. Broadcom asks for that too. The hosts in the first management cluster have to share a [uniform hardware profile](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/preparing-your-environment/preparing-esx-hosts-for-vmware-cloud-foundation-or-vmware-vsphere-foundation.html).

The other four went to the workload domain.

| ESXi host | IP address | UCS blade | Model | Cores | Memory | Domain |
|---|---|---|---|---|---|---|
| dc3-hst-esxi01 | 10.103.16.51 | Server 2 | B200 M4 | 36 | 384 GB | Management |
| dc3-hst-esxi02 | 10.103.16.52 | Server 3 | B200 M4 | 36 | 384 GB | Management |
| dc3-hst-esxi03 | 10.103.16.53 | Server 7 | B200 M4 | 36 | 384 GB | Management |
| dc3-hst-esxi04 | 10.103.16.54 | Server 8 | B200 M4 | 36 | 384 GB | Management |
| dc3-hst-esxi05 | 10.103.16.55 | Server 1 | B200 M5 | 28 | 512 GB | Workload |
| dc3-hst-esxi06 | 10.103.16.56 | Server 4 | B200 M4 | 36 | 512 GB | Workload |
| dc3-hst-esxi07 | 10.103.16.57 | Server 5 | B200 M4 | 28 | 512 GB | Workload |
| dc3-hst-esxi08 | 10.103.16.58 | Server 6 | B200 M4 | 28 | 512 GB | Workload |

[![Concept illustration of eight blades divided into two groups of four for management and workload domains.](images/btb-ch04-art-01-foundation-reforged.png "Eight blades, two domains. An illustration, not a drawing of the actual chassis.")](images/btb-ch04-art-01-foundation-reforged.png)

That gives me 144 physical cores and 1,536 GB of memory in the management domain, and 120 cores and 2,048 GB in the workload domain. Across all eight blades, it's 264 cores and 3,584 GB. Those are raw numbers, before any overhead or reservations.

You'll also notice that the host numbers don't line up with the server numbers. I picked the blades by their hardware, not by their slot.

It also means some names moved to a different blade. `dc3-hst-esxi01` used to be Server 5, and now it's Server 2. That's why the processor and memory won't match when you compare the screenshot at the top of this article with the ones further down.

If your numbers don't line up either, write the mapping down before you open the first KVM console. You don't want to reinstall the wrong server.

## Before the First Reinstall

The last thing I checked was the virtual machines. Anything I wanted to keep had to be off the blades before I touched the first one.

As for the teardown itself, I kept it simple. I didn't take VCF apart one component at a time. Once the virtual machines were off the blades, I went straight to reinstalling the hosts.

And no, I didn't back up the old VCF components first. This is my lab, and the whole point is to build it again from scratch.

In production, that's a very different conversation. You'd want backups you know you can restore, a clear picture of who depends on what, an approved change and a way back.

## Cleaning Up DNS

Here's the part that usually gets skipped.

When you tear down a VCF environment, the virtual machines go away but the DNS records don't. vCenter, SDDC Manager, the NSX managers and VCF Operations all leave their names behind.

I had a second problem on top of that. I recently [upgraded my production home lab to VMware vSphere Foundation 9.1.2](https://humbledgeeks.com/upgrading-my-production-home-lab-vsphere-8-to-vmware-vsphere-foundation-9-1-2/), and that deployment used several of the same names my old VCF environment had used.

So reusing the old names wasn't an option. I needed a new naming standard.

I kept it simple. Every component in the new deployment gets `vcf` in its name, so I can tell at a glance which environment a record belongs to. The ESXi hosts are the exception. They kept the names and addresses they already had.

Then I opened PowerShell to run a script I had ready for the cleanup.

[![PowerShell error stating that the term .\Vcf-Dns.ps1 is not recognized as the name of a cmdlet, function, script file or operable program.](images/btb-ch04-05-script-not-found.png "PowerShell couldn't find the script, because it wasn't there.")](images/btb-ch04-05-script-not-found.png)

It helps if you copy the script to the machine first!!

I ended up removing old records by hand and confirming that the block of addresses I wanted was free. Honestly, that was probably the better way to do it. Some of those names belong to my production environment now, so the name alone doesn't tell you whether a record is stale. Look at the address behind it, and know who owns it, before you delete anything.

Next, I needed to create the new records. If you're doing this from a jump box rather than a domain controller, you need the DnsServer module, which comes with the DNS tools in RSAT, and an account that's allowed to change the zone. This tells you if the module is there:

```powershell
Get-Module -ListAvailable DnsServer
```

[![PowerShell output of Get-Module -ListAvailable DnsServer, showing version 2.0.0.0 of the DnsServer module.](images/btb-ch04-06-dnsserver-module.png "The DnsServer module is there, so the records can be created from the jump box.")](images/btb-ch04-06-dnsserver-module.png)

From there, creating a record and its reverse entry is one line. This is an example with placeholder values:

```powershell
Add-DnsServerResourceRecordA -ComputerName dc01 -ZoneName example.com -Name vcf-vc01 -IPv4Address 192.0.2.10 -CreatePtr
```

The `-CreatePtr` switch creates the reverse record at the same time, but the reverse lookup zone has to exist already. Microsoft has the rest of the options in the [Add-DnsServerResourceRecordA documentation](https://learn.microsoft.com/en-us/powershell/module/dnsserver/add-dnsserverresourcerecorda?view=windowsserver2025-ps).

I created 25 records in total. That covers the VCF Installer, both vCenters, SDDC Manager, the NSX managers, VCF Operations, VCF Automation and the NSX Edge nodes, including the extra nodes I'd only need for a high availability deployment.

Creating the records is only half the job. I wanted to make sure the names resolved correctly in both directions, from both DNS servers, before moving on. The last record took about a minute to show up on the second domain controller. That was just replication, but if I had only checked one of them, I never would have noticed.

## Installing ESXi 9.1.2

With DNS out of the way, it was time for the blades.

A quick note on the name. Broadcom's documentation calls it ESX again in version 9, while the installer still says ESXi. I'm sticking with ESXi here so the text matches the screenshots.

I opened the Cisco UCS KVM console, attached the installation ISO as virtual media and booted the first blade from it. This is where that mapping table comes in. Before you go any further, make sure the console you have open belongs to the blade you meant to pick.

[![ESXi installer starting to load its first files.](images/btb-ch04-07-loading-installer.png "The installer starts loading.")](images/btb-ch04-07-loading-installer.png)

[![ESXi installer loading a long list of modules, including the NSX components.](images/btb-ch04-08-loading-modules.png "Then come the modules, and there are a lot of them.")](images/btb-ch04-08-loading-modules.png)

There isn't much to do here but wait. The installer is loading the drivers and modules it needs to find the hardware. If you look closely, you'll see a long list of NSX modules going by. They're already part of the ESXi image.

[![ESXi 9.1.2 build 25946735 starting on a Cisco UCS B200 M4 with two Xeon E5-2695 v4 processors and 383.7 GiB of memory.](images/btb-ch04-09-installer-starting.png "ESXi 9.1.2 starting up on the blade.")](images/btb-ch04-09-installer-starting.png)

This screen is worth a second look, because it's the first confirmation that you have the right version and the right blade. It shows ESXi 9.1.2, a B200 M4, two E5-2695 v4 processors and 383.7 GiB of memory, which lines up with Server 2 in the table.

From there, it's the welcome screen, the license agreement and a scan for storage.

[![Welcome to the VMware ESXi 9.1.2 Installation screen.](images/btb-ch04-10-welcome.png "The welcome screen. Press Enter to continue.")](images/btb-ch04-10-welcome.png)

[![ESXi installer End User License Agreement screen.](images/btb-ch04-11-license-agreement.png "F11 accepts the license agreement.")](images/btb-ch04-11-license-agreement.png)

[![ESXi installer scanning for available devices.](images/btb-ch04-12-device-scan.png "Scanning for storage devices.")](images/btb-ch04-12-device-scan.png)

### The Screen to Slow Down On

[![Concept illustration contrasting the 200 GB dedicated boot LUN and the 16 TB shared LUN.](images/btb-ch04-art-02-choosing-the-right-path.png "Illustrative comparison. Identify the dedicated boot LUN by device ID and storage mapping, not by size alone.")](images/btb-ch04-art-02-choosing-the-right-path.png)

This is one of the screens I pay extra attention to, because my UCS blades boot from SAN. The installer shows every disk the blade can see, local or on the NetApp, and that includes things I don't want to touch.

[![ESXi disk selection screen listing two local Samsung SSDs, a 200 GB NetApp LUN that is highlighted and a 16 TB NetApp LUN. The device identifiers are covered.](images/btb-ch04-13-select-boot-lun.png "The 200 GB LUN is the boot device. The 16 TB LUN is not.")](images/btb-ch04-13-select-boot-lun.png)

There are two local SSDs, a 200 GB NetApp LUN and a 16 TB NetApp LUN.

The 200 GB LUN is dedicated to booting this host. The 16 TB LUN is the shared VMFS datastore, and the installer will happily let you pick it.

Both are visible, which is exactly why I don't rely on the size alone. The size is a good hint, but if two boot LUNs are ever presented to the same blade, they'll look identical. I check the device identifier against my storage mapping before I touch the installation target.

**Check the device ID before you press Enter.** The shared datastore can wait until I'm ready to deal with it separately.

Since the boot LUN already had ESXi on it, the installer asks what to do with it.

[![ESXi installer prompt titled ESXi and VMFS Found, with the option Install ESXi, overwrite VMFS datastore selected.](images/btb-ch04-14-overwrite-vmfs.png "I want a clean start, so I chose to overwrite.")](images/btb-ch04-14-overwrite-vmfs.png)

I could have upgraded and kept what was there. For most environments, that's the normal path. But I didn't want any settings from the old build following me into the new one, so I chose to install and overwrite.

Next up are the keyboard layout and the root password. Put that password somewhere safe. You'll need it again when the VCF Installer connects to the hosts.

[![ESXi installer keyboard layout list with US Default selected.](images/btb-ch04-15-keyboard-layout.png "Keyboard layout.")](images/btb-ch04-15-keyboard-layout.png)

[![ESXi installer root password screen showing that the passwords match. The password fields are covered.](images/btb-ch04-16-root-password.png "Set the root password.")](images/btb-ch04-16-root-password.png)

### The CPU Warning

And there it is.

[![ESXi installer warning stating that the CPUs on this host are not supported by ESXi 9.1.2, that the install can be forced but is not officially supported or recommended, and referring to KB 82794.](images/btb-ch04-17-cpu-warning.png "The CPU warning I mentioned in Chapter 2.")](images/btb-ch04-17-cpu-warning.png)

I mentioned this one in Chapter 2. These are Intel Xeon E5-2695 v4 processors, and the installer is clear about it. They aren't supported by ESXi 9.1.2, and continuing isn't officially supported or recommended.

I expected it, and for a learning lab I'm comfortable with it. For a customer environment, this is where you stop and check the [Broadcom Compatibility Guide](https://compatibilityguide.broadcom.com/) first.

The KB number on that screen is the old one. The article is now [KB 318697](https://knowledge.broadcom.com/external/article/318697), and it explains which processors have been deprecated or discontinued.

### Letting It Run

One last confirmation, and the installer repartitions the disk.

[![ESXi installer Confirm Install prompt warning that the disk will be repartitioned. The device identifier is covered.](images/btb-ch04-18-confirm-install.png "Last chance to back out.")](images/btb-ch04-18-confirm-install.png)

This is the final chance to compare the device ID. Once you press F11, that LUN gets wiped.

[![ESXi installation progress at 8 percent, partitioning the disk.](images/btb-ch04-19-install-progress.png "And it's off and running.")](images/btb-ch04-19-install-progress.png)

[![ESXi installer Installation Complete screen with a reminder to remove the installation media.](images/btb-ch04-20-install-complete.png "ESXi 9.1.2 is installed. Remove the installation media before the reboot.")](images/btb-ch04-20-install-complete.png)

When it's done, detach the ISO from the KVM session before you reboot. If you leave it attached, the blade can boot right back into the installer instead of the LUN you just installed to.

[![ESXi installer Rebooting Server screen.](images/btb-ch04-21-rebooting.png "Rebooting.")](images/btb-ch04-21-rebooting.png)

## Putting the Host on the Network

After the reboot, the host came up with an address from DHCP. That's fine for a first boot, but it's not where this host is going to live.

[![ESXi 9.1.2 console after the first boot on a Cisco UCS B200 M4, showing the DHCP address 10.103.12.61.](images/btb-ch04-22-first-boot.png "First boot on ESXi 9.1.2, with an address from DHCP.")](images/btb-ch04-22-first-boot.png)

[![ESXi console root login prompt. The password field is covered.](images/btb-ch04-23-root-login.png "F2 to log in.")](images/btb-ch04-23-root-login.png)

From the console, I set the static address, subnet mask and gateway, along with the hostname and domain suffix, then restarted the management network.

[![ESXi console IPv4 configuration with the static address 10.103.16.51, subnet mask 255.255.255.0 and default gateway 10.103.16.1.](images/btb-ch04-24-static-address.png "The static address, subnet mask and gateway.")](images/btb-ch04-24-static-address.png)

[![ESXi console prompt to apply the changes and restart the management network.](images/btb-ch04-25-restart-management-network.png "Apply the changes and restart the management network.")](images/btb-ch04-25-restart-management-network.png)

None of these settings are complicated, but everything after this depends on them. The VCF Installer connects to each host by name, so the address shouldn't change later, the gateway has to be right and the name has to match DNS.

Broadcom's [network steps](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/preparing-your-environment/preparing-esx-hosts-for-vmware-cloud-foundation-or-vmware-vsphere-foundation/configure-the-network-on-vmware-cloud-foundation-hosts.html) are a little different from what I did here. They put the full name in the hostname field and leave the suffix list empty. I set the full name from the command line later on.

And the host is up.

[![ESXi console showing the management network settings with the hostname dc3-esxi01 and the address 10.103.16.51.](images/btb-ch04-26-management-network-set.png "Up and running. Take a closer look at the hostname.")](images/btb-ch04-26-management-network-set.png)

Do you see the mistake?

The hostname says `dc3-esxi01`. The record in DNS is `dc3-hst-esxi01`.

It's a small typo, but VCF cares about it. The name on the host, the name in DNS and the name on the host's certificate all have to agree, or validation is going to let you know about it.

I'd much rather find that now than halfway through a deployment. I fixed the name and moved on.

From there, it was rinse and repeat. The same install went onto the rest of the blades.

## Names, Time and Certificates

[![A directory book, clock and sealed certificate representing DNS, NTP and certificate readiness.](images/btb-ch04-art-03-establishing-trust.png "DNS, NTP and certificates. All three have to be right before the VCF Installer gets involved.")](images/btb-ch04-art-03-establishing-trust.png)

A fresh install isn't a finished host.

It's easy to get into a rhythm when you're installing eight hosts, and that's when little mistakes creep in. On the first host I missed part of the hostname. I also found that one host was already 47 seconds ahead of the others. Neither issue is something I want to discover after starting the VCF Installer.

Then there's the certificate. ESXi creates it during the install, before the host has its real name. My new hosts all came up with a certificate issued to `localhost.localdomain`. The VCF Installer compares the name on the certificate with the one you enter in the wizard, so it has to be fixed first.

I learned that one last time around, and I walked through it in [my VCF 9.1 deployment article](https://humbledgeeks.com/zero-to-vcap-deploying-vmware-cloud-foundation-91-screen-by-screen/).

Since I had to log in to every host anyway, I took care of all three in one pass. The order matters. The name comes first, because the new certificate is built from whatever the host is called at that moment. These are example values:

```bash
esxcli system hostname set --fqdn=esxi01.example.com
esxcli system ntp set --server=192.0.2.11 --server=192.0.2.12 --enabled=true
/sbin/generate-certificates
esxcli system hostname get
```

[![SSH session on the first host showing the commands that set the hostname, configure NTP and regenerate the certificate, followed by the fully qualified domain name dc3-hst-esxi01.humbledgeeks.com.](images/btb-ch04-27-hostname-ntp-certificate.png "Name, time and certificate in one pass. And yes, the hostname is right this time.")](images/btb-ch04-27-hostname-ntp-certificate.png)

`generate-certificates` doesn't print anything when it works. The host also keeps using the old certificate until you reboot it, so don't skip that part.

Pointing a host at a time server isn't the same as being in sync, either. After the reboots, I went back and checked what the hosts were really doing. All eight came back with a certificate that matched their full name, and every clock was in sync.

Broadcom covers both steps in [Configure NTP on the ESX Hosts](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/preparing-your-environment/preparing-esx-hosts-for-vmware-cloud-foundation-or-vmware-vsphere-foundation/configure-ntp-on-vmware-cloud-foundation-hosts.html) and [Regenerate the Self-Signed Certificate on the ESX Hosts](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/preparing-your-environment/preparing-esx-hosts-for-vmware-cloud-foundation-or-vmware-vsphere-foundation/regenerate-the-self-signed-certificate-on-esx-hosts.html).

Taking the time now is much easier than trying to troubleshoot all of that during deployment.

## Wiping the Datastore

Remember the 16 TB LUN I told you not to touch?

Now it was time to erase it.

The new hosts could still see the old datastore, `ds-vmfs01`, with about 2.3 TB of the old environment sitting on it. Reinstalling a host only touches the disk you select. Shared storage lives on the array, so it doesn't care how many times you rebuild the hosts in front of it.

I didn't need anything on it, and I didn't want to start a new deployment on top of old files.

This is how I worked through it:

1. Unmount the datastore on the hosts that have it mounted.
2. Confirm it's the right LUN. I checked the vendor, the size and the device ID before doing anything else.
3. From one host, erase the partition and create a new VMFS 6 datastore.
4. Rescan storage on the other hosts so they mount the new one.

Unmounting it isn't a safety net by itself. It only stops those hosts from using it. Before you erase shared storage, you also want to know that there are no virtual machines left on it, that it isn't being used for vSphere HA heartbeats and that no other host or cluster still depends on that LUN. In my case, the environment that used it was already gone.

[![SSH session on the first host showing a new VMFS 6 datastore named ds-vmfs01 being created successfully, then listed as mounted with almost all of its 17.59 TB free. The device and volume identifiers are covered.](images/btb-ch04-28-datastore-rebuilt.png "Same LUN, same name, nothing on it.")](images/btb-ch04-28-datastore-rebuilt.png)

I kept the same name. It's the same LUN, but the file system on it is brand new. After the rescan, all four management hosts had it mounted.

With VMFS on Fibre Channel, the VCF Installer doesn't create the datastore for you. It [has to exist already and be mounted on every host](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/deploy-a-new-vcf-fleet-or-a-new-vcf-instance.html) in the management domain before you start.

I did this from the command line because there was no vCenter left to do it from. If you still have one, Broadcom has the steps and the prerequisites in [Remove VMFS Datastores](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-1/vsphere-storage/working-with-datastores-in-vsphere-storage-environment/basic-administrative-operations-for-vsphere-datastores/remove-datastores.html).

## Where the Lab Stands

The old environment is gone.

All eight blades are running a fresh install of ESXi 9.1.2, with the right names, the right time and certificates that match.

The four management hosts are where I want them for the next step, and the shared datastore is empty and ready. The four workload hosts will get their turn after that. I'm not trying to do both domains at once. My next priority is getting the management domain up and running.

[![Knight looking toward an unfinished data center, with four prepared management hosts in the foreground.](images/btb-ch04-art-04-ready-to-build.png "Four hosts ready for the management domain. The building comes next.")](images/btb-ch04-art-04-ready-to-build.png)

## Certification Corner

Tearing down a lab isn't an objective in any of the three exam guides.

But the Administrator exam does expect you to deploy a workload domain cluster with supported storage other than vSAN, and every one of those starts with hosts that were prepared correctly. DNS, NTP, hostnames, certificates and storage aren't exciting, but they're where a lot of deployments go wrong.

## Let's Learn Together

This week's study group topic is documenting an environment before you change it.

If an environment you look after was gone tomorrow, which settings exist only in the running system and nowhere else? What has to stay online while you rebuild everything around it? And what did you learn to write down the hard way?

Join the conversation in the VCP-VCF-StudyGroup channel on Discord. If you're interested in joining the study group, please reach out to me on LinkedIn.

## What's Next?

The hosts are ready, the new names are in DNS and the datastore is clean.

In the next article, I'll start the VCF Installer and deploy the management domain on VMware Cloud Foundation 9.1.2.

Back to the lab!

Technology never stops evolving, and neither should we.

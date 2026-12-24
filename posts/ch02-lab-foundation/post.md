---
title: "Beyond the Badge: A Knight's Journey | Chapter 2: Back to the Lab: Building the Foundation"
slug: beyond-the-badge-chapter-2-back-to-the-lab-building-the-foundation
series: "Beyond the Badge: A Knight's Journey"
chapter: 2
author: Allen Johnson
publish_date: 2026-12-15
description: "No deployment yet. This is the starting point: what's in the lab today, what I'm planning to build on top of it and what I still haven't decided."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - VMware Cloud Foundation
  - VCF
  - Cisco UCS
  - NetApp
  - FlexPod
  - NSX
  - Home Lab
hero: hero/btb-ch02-hero.png
wp_id: 2747
---

<!-- Approved by Allen 2026-12-12. Pushed to WordPress as a draft (post 2747). Link counts in the Networking section and on the topology drawing changed afterwards to match the lab network record of 2026-10-03 (Allen, 2026-12-12) and pushed to the draft the same day. Publishing on 2026-12-15 is Allen's step. -->

## Where We Left Off

In [Chapter 1](https://humbledgeeks.com/beyond-the-badge-chapter-1-challenge-accepted/), I shared my goal of completing three additional VCAP certifications by May 1st, 2027, and my decision to completely redeploy my VMware Cloud Foundation environment from the ground up.

I also said that before deploying anything, I wanted to establish a solid foundation and document the environment we'll be working with throughout this series.

So that's what this chapter is.

No deployment yet. This is the starting point: what's in the lab today, what I'm planning to build on top of it and what I still haven't decided.

## The HumbledGeeks Solutions Lab

[![Illustration titled The Knight's Forge. A knight in a blue HumbledGeeks cloak sits at a desk with four monitors showing dashboards and a glowing cluster of servers.](images/btb-ch02-art-02-knights-forge.png)](images/btb-ch02-art-02-knights-forge.png)

Those who followed my Zero to VCAP series have already seen this lab. It's a FlexPod-style environment, with Cisco UCS for compute and NetApp for storage, and I covered how it was originally built in [Automating a Cisco UCS FlexPod with NetApp ASA A30 on Broadcom VCF](https://humbledgeeks.com/automating-a-cisco-ucs-flexpod-with-netapp-asa-a30-on-broadcom-vcf/).

The physical hardware isn't changing for this journey. What's changing is everything running on top of it.

Before I go any further, I want to be clear about what this lab is and what it isn't.

This is a dedicated learning and demonstration environment. It is not a supported production reference architecture, and I'm not presenting it as one.

Some of this hardware is a few generations old. In a customer environment, every component would be validated against the compatibility guides before anything was racked.

## Compute

[![Illustration titled The Compute Foundation. A chassis holds eight blades, seven marked M4 and one marked M5, above a plaque reading 8 Blades, 7 x B200 M4, 1 x B200 M5, 3,584 GB Total.](images/btb-ch02-art-03-compute-foundation.png)](images/btb-ch02-art-03-compute-foundation.png)

Compute is a single Cisco UCS 5108 chassis with eight blades. Seven of them are B200 M4 blades and one is a B200 M5.

Four of the blades have 512 GB of memory and the other four have 384 GB, which gives me 3,584 GB across the chassis.

The chassis connects to a pair of Cisco UCS 6332-16UP fabric interconnects, with two 10 GbE links to each fabric.

Now for the part I want to be upfront about.

I recently deployed VCF on these blades, and yes, I get the CPU warning.

Broadcom publishes which processors are deprecated and discontinued in VCF releases in [KB 318697](https://knowledge.broadcom.com/external/article/318697), and if you're planning a production deployment, that's where you start.

But this is my lab, and it's for learning.

## Networking

[![Illustration titled Connecting the Kingdom. Glowing towers on mountain peaks are joined by arcs of blue and gold light.](images/btb-ch02-art-04-connecting-the-kingdom.png)](images/btb-ch02-art-04-connecting-the-kingdom.png)

Upstream of the fabric interconnects is a pair of Cisco Meraki MS425-32 switches.

Each switch has one 10 GbE connection to FI-A and one 10 GbE connection to FI-B. That gives each fabric interconnect its own two-link, cross-stack LACP port channel.

[![Physical network topology of the HumbledGeeks Solutions lab, showing two Cisco Meraki MS425-32 switches, two Cisco UCS 6332-16UP fabric interconnects, the UCS 5108 chassis, a NetApp ASA A30 and a NetApp AFF A300](images/btb-ch02-01-physical-network-topology.png)](images/btb-ch02-01-physical-network-topology.png)

A couple of notes on the drawing. The port-channel IDs are illustrative. And for the AFF A300, only the Node 1 connections are drawn to keep things readable. Node 2 mirrors the same connectivity using its own LACP interface group.

These are the VLANs in place today:

| VLAN | Purpose |
|---|---|
| 12 | Out-of-band management |
| 15 | NFS |
| 16 | ESXi and ONTAP management |
| 17 | vMotion |
| 18 | vApps (VM network) |
| 20 | Domain controllers |
| 22 | LabBuilder (lab automation) |

You'll notice there's nothing on that list for the NSX overlay or the edge uplinks. Those come with the NSX design, and I'll cover them when we get there.

## Storage

[![Illustration titled The Storage Foundation. Two storage arrays, one labeled ASA A30, Fibre Channel, VMFS and one labeled AFF A300, NFS v3, are joined by a glowing storage icon.](images/btb-ch02-art-06-storage-foundation.png)](images/btb-ch02-art-06-storage-foundation.png)

There are two NetApp arrays in the lab, and both are staying.

The first is a NetApp ASA A30. Node 1 has two direct Fibre Channel connections to FI-A, and Node 2 has two direct Fibre Channel connections to FI-B. There are no external Fibre Channel switches. My plan is to use it for principal storage in both domains, as VMFS over Fibre Channel.

The second is a NetApp AFF A300. Each node has one 10 GbE connection to each Meraki switch, and each node has its own independent LACP interface group. My plan is to use it for supplemental storage in both domains, as NFS v3.

Why both?

I already have the storage, so I'm reusing it. It also gives me block and file in the same environment, which means I get to work with both protocols instead of just one.

Before I deploy anything, I'll be verifying path availability and failover on the Fibre Channel side.

## What Stays Outside VCF

[![Illustration titled Protecting the Foundation. Two servers labeled AD and DNS sit under a glass dome marked External to VCF, joined by a dotted line to a cloud labeled VCF.](images/btb-ch02-art-07-protecting-the-foundation.png)](images/btb-ch02-art-07-protecting-the-foundation.png)

Active Directory and DNS live outside of VCF, and that's on purpose.

I have two domain controllers, DC1 and DC2, running Windows Server 2025 with AD-integrated DNS. They run on their own ESXi hosts, completely separate from the VCF environment.

The reason is simple. I'm about to tear the VCF environment down, and the domain controllers need to stay up while I do it.

## The Plan

[![Illustration titled The Blueprint. A knight studies a blueprint of VCF 9.1.2 showing a management domain with four hosts and a VI workload domain with four hosts.](images/btb-ch02-art-08-blueprint.png)](images/btb-ch02-art-08-blueprint.png)

The target for the new deployment is VMware Cloud Foundation 9.1.2, which [became generally available in November](https://blogs.vmware.com/cloud-foundation/2026/11/24/announcing-general-availability-of-vmware-cloud-foundation-9-1-2/).

My existing environment is running VCF 9.1, and the three exams I'm preparing for are written against VCF 9.0.

So why 9.1.2?

I want the hands-on time on the newer release. Along the way, I'll document where it differs from the VCF 9.0 exam objectives, so nobody ends up studying a 9.1.2 behavior for a 9.0 question.

Here's what I'm planning to build. None of this exists yet, and I fully expect some of it to change once I start deploying.

- A management domain with four hosts
- A VI workload domain with four hosts
- A dedicated vCenter and a dedicated NSX instance for each domain
- VMFS over Fibre Channel as principal storage and NFS v3 as supplemental storage, in both domains
- Two NSX Edge nodes in the workload domain, with Tier-0 and Tier-1 gateways
- Supervisor and VKS in the workload domain
- VCF Operations and VCF Automation
- Identity Broker integration with Active Directory

[![Proposed logical architecture for the VMware Cloud Foundation 9.1.2 redeployment, with a management domain and a VI workload domain on Cisco UCS and NetApp storage](images/btb-ch02-02-logical-architecture.png)](images/btb-ch02-02-logical-architecture.png)

To be clear, that drawing is the proposed architecture. It is not an as-built deployment.

In Chapter 1, I said I wanted to explain why I'm making certain design decisions rather than simply documenting which buttons to click. So let's talk about a few of them.

Why two domains with four hosts each?

I want this lab to resemble an enterprise VCF deployment as much as possible while working within the limitations of my existing hardware.

Separating the management and workload domains allows me to demonstrate independent lifecycle management, resource isolation and the different responsibilities of each domain.

Having four hosts in each domain also gives me opportunities to demonstrate maintenance operations, HA, DRS and host failure scenarios.

Why a dedicated NSX instance for each domain?

This time around, I want to expand my hands-on experience with NSX rather than simply deploy what is necessary to get VCF operational.

Having a dedicated NSX instance for each domain allows me to explore independent configuration, lifecycle management, troubleshooting and network isolation.

It also gives me more opportunities to demonstrate these capabilities throughout the blog series and study group.

Why two NSX Edge nodes in the workload domain?

I want to demonstrate a redundant Edge architecture rather than deploy a single Edge node simply to get things working.

The workload domain is where I plan to deploy my workloads, Supervisor and VKS. This will give me opportunities to demonstrate Tier-0 and Tier-1 gateways, north-south connectivity, overlay networking, high availability and Kubernetes networking.

The final Edge placement and sizing will be validated during the design phase.

## Lessons From the Previous Deployment

[![Illustration titled Lessons From the Journey. An open notebook with a hand-drawn NSX sketch lies beside a stack of books, a lantern and a knight's helmet.](images/btb-ch02-art-10-lessons-from-the-journey.png)](images/btb-ch02-art-10-lessons-from-the-journey.png)

During my Zero to VCAP journey, my primary focus was learning the platform, successfully deploying VCF and preparing for my certifications.

This time, I want to spend more time understanding and demonstrating the architectural decisions behind the deployment.

Rather than simply getting everything operational, I want to explore different configurations, test failure scenarios, understand dependencies and document the reasoning behind my decisions.

I also want the lab to become a resource for technical demonstrations and collaborative learning through the study group.

A few specific lessons from last time are worth calling out, because they shaped this plan.

In the previous deployment, I shared the management domain's NSX instance with the workload domain to save resources in the lab. Then I enabled vSphere Supervisor and [hit a wall](https://humbledgeeks.com/zero-to-vcap-when-vsphere-supervisor-hit-a-wall-building-an-nsx-edge-spine-in-vcf-91/). The shared NSX instance had no edge cluster and no Tier-0 gateway behind it, and building them turned into a multi-day detour.

I also built a separate VLAN for the edge TEPs that the deployment wizard never ended up using. Part of that wall was self-inflicted.

And I went with static routing because the BGP support on my Meraki MX is limited.

## What I Haven't Decided Yet

[![Illustration titled The Road Ahead. A knight stands at a fork in a stone road between two signposts, one reading Static Routing and one reading BGP.](images/btb-ch02-art-11-road-ahead.png)](images/btb-ch02-art-11-road-ahead.png)

I said I'd share the entire experience, so here's what is still open.

The big one is routing.

My previous deployment used static routing. This time, I would like to explore dynamic routing and demonstrate how NSX integrates with the upstream physical network.

BGP is something I want to explore, but I still need to validate the capabilities of my existing Meraki infrastructure before committing to it.

I'll cover the detailed routing design in a future NSX chapter.

A few other things are still open as well:

- NSX sizing, along with the final Edge placement and sizing.
- Which four blades go to which domain. They don't all have the same memory, so the split matters.

I'd rather tell you what I don't know yet than pretend the design is finished.

## Certification Corner

Planning doesn't feel like exam preparation, but it is. You can't design a deployment without understanding what each component needs from the infrastructure underneath it.

One thing to keep in mind as you follow along. The exams are written against VCF 9.0 and my lab will be running VCF 9.1.2. Whenever the two behave differently, I'll call it out.

## Let's Learn Together

[![Illustration titled The Knights' Roundtable. Knights in armor sit around a round table with laptops, a glowing VCF hologram in the middle and books labeled VCAP, VCF and VKS. The banner reads Study Together. Share Knowledge. Grow Together.](images/btb-ch02-art-12-knights-roundtable.png)](images/btb-ch02-art-12-knights-roundtable.png)

This week's topic for the study group is a simple one: how would you design your VCF lab?

What hardware are you working with? What's its biggest limitation? Which decisions are you stuck with once the deployment is done?

You don't need a rack full of blades to take part. If you're interested in joining the study group, please reach out to me on LinkedIn.

## What's Next?

In the next article, I'll walk through the certification roadmap: the three exams and how I'm planning to study for them.

That way, you'll have an understanding of what I'm working toward before we start the technical deployment.

After that, it's time to tear the existing environment down and start building.

Back to the lab!

Technology never stops evolving, and neither should we.

---
title: "Beyond the Badge: A Knight's Journey | Chapter 10: Deploying Supervisor and VKS on VCF 9.1.2"
slug: vcf-9-1-2-supervisor-vks-deployment
series: "Beyond the Badge: A Knight's Journey"
chapter: 10
author: Allen Johnson
publish_date: 2026-12-29
seo_title: "Deploy vSphere Supervisor and VKS on VCF 9.1.2"
focus_keyword: "VCF 9.1.2 Supervisor and VKS deployment"
description: "Deploy vSphere Supervisor and VKS on VCF 9.1.2 using NSX VPC networking, NetApp NFS storage, VCF CLI and a validated Kubernetes cluster."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - VMware Cloud Foundation
  - VCF 9.1.2
  - vSphere Supervisor
  - VKS
  - Kubernetes
  - NSX
  - VPC
  - Broadcom Knight
  - HumbledGeeks
hero: hero/btb-ch10-hero.jpg
wp_id: 3088
---

*Building the Kubernetes Foundation*

This article is a hands-on walkthrough of a VCF 9.1.2 Supervisor deployment in a real lab. I activate vSphere Supervisor on a VMware Cloud Foundation 9.1.2 workload domain with VCF Networking with VPC, back it with NFS datastores through a tag based storage policy, create a vSphere Namespace, and build my first VMware vSphere Kubernetes Service (VKS) cluster from one YAML file. Then I prove the platform end to end: nodes, system pods, a persistent volume, a load balancer address, DNS and outbound traffic.

It's also Chapter 10 of my Beyond the Badge series. In [Chapter 9](https://humbledgeeks.com/vcf-9-1-2-nsx-networking-vds-vpc/), I built the network foundation: two NSX Edges, a Tier-0, a centralized transit gateway, address blocks and a three-tier VPC, with every path proven. I ended that chapter by saying the Supervisor wouldn't need a single new VLAN. This chapter is where I find out whether that was true.

I've activated a Supervisor before, in my Zero to VCAP series. This time I wanted to understand each piece well enough to explain why it's there: what the Supervisor is compared to a VKS cluster, what NSX builds when I create a namespace, and where a Kubernetes volume physically lands on my NetApp storage. Kubernetes and NSX are the two areas where I'm expanding my knowledge the most, and this chapter sits right where they meet.

## Table of Contents

- [The build at a glance](#the-build-at-a-glance)
- [What vSphere Supervisor and VKS are](#what-vsphere-supervisor-and-vks-are)
- [Reusing the Chapter 9 network](#reusing-the-chapter-9-network)
- [Before activating the Supervisor](#before-activating-the-supervisor)
- [Storage for Kubernetes: policy and content library](#storage-for-kubernetes-policy-and-content-library)
- [Activating the Supervisor, page by page](#activating-the-supervisor-page-by-page)
- [What the Supervisor built in NSX](#what-the-supervisor-built-in-nsx)
- [The first vSphere Namespace](#the-first-vsphere-namespace)
- [Connecting with the VCF CLI](#connecting-with-the-vcf-cli)
- [Asking the Supervisor what it offers](#asking-the-supervisor-what-it-offers)
- [The first VKS cluster, line by line](#the-first-vks-cluster-line-by-line)
- [Validating the platform](#validating-the-platform)
- [Chapter 10 results](#chapter-10-results)
- [Certification Corner](#certification-corner)
- [Frequently asked questions](#frequently-asked-questions)
- [Lessons learned](#lessons-learned)
- [Technical references and further reading](#technical-references-and-further-reading)
- [What's next?](#whats-next)

## The Build at a Glance

Here's the whole build on one page, in the order I did it. Every step is there because something later depends on it. The rest of this article walks through each one: what I configured, why, what the alternatives were, and how I proved it worked.

[![The Chapter 10 build in ten steps: tag the datastores, storage policy, content library, activate the Supervisor, vSphere Namespace, DNS and the CLI, ask the Supervisor, create the cluster, prove it, and clean up, each with what was done and why.](images/btb-ch10-diagram-05-build-order.png "The build at a glance, with the reason for each step.")](images/btb-ch10-diagram-05-build-order.png)

## What vSphere Supervisor and VKS Are

**Why:** these two names get used as if they were one thing, and for a while I used them that way too. They aren't the same, and almost every decision in this chapter makes more sense once the difference is clear.

**vSphere Supervisor** is a Kubernetes control plane built into a vSphere cluster. When I activate it, vCenter deploys control plane VMs and joins the ESXi hosts to them as worker nodes. From then on, the vSphere cluster has a Kubernetes API, and I can ask that API for infrastructure the same way a developer asks Kubernetes for a Deployment: a namespace, a virtual machine, a volume, a load balancer, or a whole Kubernetes cluster. I don't run my applications on the Supervisor. I use it to run the platform.

**A VKS cluster** is what most people mean when they say "a Kubernetes cluster": control plane nodes and worker nodes, running upstream Kubernetes, where applications are deployed with kubectl. The difference from building one by hand is who builds it. I describe the cluster in a short YAML file and hand it to the Supervisor. The Supervisor creates the node VMs, joins them together, and keeps them in the state I described.

[![A comparison of vSphere Supervisor and a VKS cluster: what each is, its nodes, what you ask it for, its Kubernetes version, who works there, and its names and addresses in this lab.](images/btb-ch10-diagram-01-supervisor-vs-vks.png "Both speak Kubernetes. One runs the platform, the other runs the applications.")](images/btb-ch10-diagram-01-supervisor-vs-vks.png)

Between the two sits the **vSphere Namespace**. It's a boundary I create in vCenter that says who is allowed in, which storage they can use, which VM sizes they can ask for, and which network they land on. A VKS cluster is always created inside one.

That gives me two APIs and two logins, and it's worth getting used to that early. One context talks to the Supervisor, where I create and manage clusters. Another talks to the cluster itself, where applications go.

[![The Supervisor hg-wld01-sup01 with three control plane VMs and its Supervisor Services, the vSphere Namespace hg-vks-lab containing the VKS cluster hg-vks-cl01 with three control plane nodes and three workers, and the lab admin VM with one context for the Supervisor and one for the cluster.](images/btb-ch10-diagram-02-control-plane-and-clusters.png "The Supervisor owns the cluster. The cluster owns the applications.")](images/btb-ch10-diagram-02-control-plane-and-clusters.png)

Broadcom's [Supervisor architecture](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/vsphere-supervisor-concepts/supervisor-architecture-and-components/supervisor-architecture.html) page covers the components in more depth, and their [VKS architecture questions answered](https://blogs.vmware.com/cloud-foundation/2026/06/09/architecting-vmware-vsphere-kubernetes-service-on-vcf-top-webinar-and-field-questions-answered/) article is a good second read once the basics are in place.

## Reusing the Chapter 9 Network

**Why:** the Supervisor needs a way in and out, routable addresses for its API and for load balancers, and a place to put its own networks. I built all of that in Chapter 9, so the goal here was to change nothing: no new VLANs, no new routes, no new Edges.

[VCF Networking with VPC](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds.html) is the network stack Broadcom [recommends for VKS](https://blogs.vmware.com/cloud-foundation/2026/11/17/virtual-private-clouds-in-vmware-vsphere-kubernetes-service-the-recommended-network-stack/) in VCF 9.1. With it, the Supervisor doesn't ask for port groups or segments. It asks for an NSX project, a VPC connectivity profile and IP blocks, and creates its own VPCs from them.

| The Supervisor needs | What it uses from Chapter 9 |
|---|---|
| A way in and out | The Edge cluster and the Tier-0 `humbledgeeks-wld01-t0` |
| Something to attach its VPCs to | The Default Transit Gateway |
| Rules for new VPCs | The Default VPC Connectivity Profile, with Default Outbound NAT on |
| Routable addresses | `vpc-external-10.103.50.0-24`, which the MX already routes to the Tier-0 |
| Addresses reachable between VPCs | `vpc-private-tgw-10.250.0.0-16` |
| DNS and NTP | The two domain controllers |

The alternatives are still there. The wizard also offers **vSphere Distributed Switch (VDS)** networking, where the Supervisor uses port groups and needs a separate load balancer, and Supervisors can be built on classic NSX segments as well. Both are worth knowing for the exam. Neither made sense here, with a working VPC design already in place.

The diagram below is the as-built result, so it's a preview of where this chapter ends up: the same Tier-0 and transit gateway as before, with three new VPCs next to the one from Chapter 9.

[![The lab network and Meraki MX, the Tier-0 and the Default Transit Gateway from Chapter 9, with four VPCs underneath: HG-3Tier-VPC from Chapter 9 and three new ones, kube-system for the Supervisor control plane, the Supervisor Services VPC and the hg-vks-lab namespace VPC with its node addresses, outbound NAT address and cluster API address.](images/btb-ch10-diagram-04-vks-networking.png "No new VLANs, routes or Edges. Only new VPCs under the existing transit gateway.")](images/btb-ch10-diagram-04-vks-networking.png)

## Before Activating the Supervisor

**Why:** the network was proven at the end of Chapter 9, so I didn't test it again. What I did need was everything the wizard would ask me that I hadn't decided yet, because some of those answers are hard to change once the Supervisor exists.

| Input | What I chose | Why |
|---|---|---|
| Management addresses | 10.103.16.160 to .164 | Five consecutive addresses on the management VLAN, reserved in my address plan and confirmed free: nothing in the DHCP client list, no DNS records, no replies |
| Private (VPC) CIDR | 172.26.0.0/16 | The wizard's default, 172.30.0.0/16, already shows up in my lab |
| Service CIDR | 172.24.0.0/16 | A range of its own, used only inside the Supervisor |
| Pod and service ranges for clusters | 172.28.0.0/16 and 172.29.0.0/16 | The ranges in Broadcom's examples overlap my lab, as I worked out in Chapter 9 |
| API name | `dc3-vcf-sup01.humbledgeeks.com` | Entered in the wizard now. The DNS record comes later, once the address exists |
| Storage | One policy over the two NFS datastores | Next section |
| Kubernetes releases | A content library | Next section |

One more decision was where to work from. Everything at the command line in this chapter runs on `hg-vlan18-01`, the Ubuntu VM on VLAN 18 from Chapter 9. I wanted the tools inside the lab, next to what they manage, and that VM already sits on a network that can reach both the management VLAN and the external block.

## Storage for Kubernetes: Policy and Content Library

**Why:** the Supervisor wizard asks for a storage policy on its third page, and a cluster can't be built without Kubernetes release images. Neither existed yet. Both are quick to create, and creating them first meant I could go through the wizard without leaving it.

### One policy for two NFS datastores

My workload domain's shared storage is two NFS 3 datastores on a NetApp AFF A300, `nfs_ds01` and `nfs_ds02`. Kubernetes doesn't know what a datastore is. What it understands is a **StorageClass**, and on VKS a StorageClass is created from a vSphere storage policy. So the policy I create here is the name every manifest that asks for storage will use from now on.

NFS datastores don't advertise capabilities to vCenter the way vSAN does, so the way to put them in a policy is a tag:

1. A tag category, `hg-k8s-storage`, limited to datastores and to one tag per object.
2. A tag, `nfs-a300`, assigned to both NFS datastores.
3. A VM storage policy, `hg-nfs-a300`, with one rule: tag based placement, use storage tagged with `nfs-a300`.

[![The nfs_ds02 datastore summary in vCenter: type NFS 3, with the tag nfs-a300 from the category hg-k8s-storage.](images/btb-ch10-01-datastore-tag.png "The tag is what lets an NFS datastore join a storage policy.")](images/btb-ch10-01-datastore-tag.png)

The policy wizard's Storage compatibility page is the check that matters. It should list exactly the datastores I tagged, and nothing else.

[![Create VM Storage Policy, Storage compatibility page: nfs_ds01 and nfs_ds02 listed as compatible, both NFS 3.](images/btb-ch10-02-storage-policy.png "One policy, two NFS datastores, and nothing else.")](images/btb-ch10-02-storage-policy.png)

Two things I learned from the documentation on [storage policies for VKS clusters](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/create-a-vsphere-storage-policy-for-tkg-service-clusters.html). First, the policy name becomes the StorageClass name, so it has to be a valid Kubernetes name: lower case, numbers and hyphens. The 9.1 wizard has a separate "K8s Compliant Name" field for policies that don't comply. Mine already did, so I left it empty. Second, the name is something I'll be living with, so I named it for what it is, not for a tier like "gold" that I'd have to explain later.

As a storage person, the alternative I thought about was one policy per datastore. With one array and one class of storage behind both, that would only have given me two names for the same thing.

### A content library for Kubernetes releases

Node images for VKS clusters come from a vCenter content library. vc02 didn't have one, so I created a subscribed library, `hg-vks-releases`, pointed at Broadcom's public URL for [Kubernetes releases](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/administering-kubernetes-releases-for-tkg-service-clusters/create-a-subscribed-content-library.html):

```
https://wp-content.broadcom.com/v2/latest/lib.json
```

I set it to download content only when needed and stored it on `nfs_ds01`. Seconds later it listed 183 items and used 0 B. That's the point of "when needed": the library holds the catalog, and an image is only downloaded when a cluster asks for that release.

[![The hg-vks-releases content library in vCenter: type Subscribed, 183 items, size 0 B, stored on nfs_ds01, subscription URL at wp-content.broadcom.com, content downloaded only when needed.](images/btb-ch10-03-content-library.png "183 releases in the catalog, nothing downloaded yet.")](images/btb-ch10-03-content-library.png)

The alternative is a local library, which is how an air-gapped site does it: download the images somewhere with internet access and import them. My lab has internet access, so a subscribed library is less work and stays current on its own.

## Activating the Supervisor, Page by Page

**Why:** this is the step that turns a vSphere cluster into a Kubernetes platform. It's a seven page wizard, and a few of the answers can't simply be edited afterwards, so I went through it slowly.

In vc02, the wizard is under **Kubernetes Infrastructure**, then **Advanced Activation**. Broadcom documents the same pages in [Deploy a Supervisor with VPC networking](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds/deploy-a-supervisor-with-nsx-vpc.html).

### Page 1: vCenter Server and Network

I selected vc02, which the wizard labels as supporting NSX, and kept **VCF Networking with VPC (recommended)**. The diagram on the right of this page is worth a minute: it shows the two system VPCs the Supervisor is about to create, and where the control plane VMs sit.

The blue banner says there's no content library assigned for Supervisor releases. That's a different library from the one I just made. It's for updating the Supervisor itself, it's optional, and it doesn't stop the activation.

[![Activate a Supervisor, page 1: dc3-vcf-vc02 selected, VCF Networking with VPC (recommended) chosen over vSphere Distributed Switch, with a diagram of the NSX project, transit gateway and the two system VPCs.](images/btb-ch10-04-network-stack.png "Page 1: the network stack. The diagram shows what's about to be built.")](images/btb-ch10-04-network-stack.png)

### Page 2: Supervisor location

There are two tabs here. **vSphere Zone Deployment** places the Supervisor on vSphere Zones that already exist, one or three of them, and three zones means three vSphere clusters. **Cluster Deployment** puts it on one cluster, which becomes one zone. I have one workload cluster, so that was the choice.

- **Supervisor name:** `hg-wld01-sup01`
- **Enable control plane high availability:** on. This gives me three control plane VMs. With it off, the Supervisor runs on one, which saves resources and means the Kubernetes API is down whenever that VM is. Three VMs give me redundancy inside this one vSphere Zone. They don't protect against losing the zone itself, which takes a Supervisor spread across three zones, and they aren't site-level protection.
- **Cluster:** `humbledgeeks-wld01-cl01`
- **vSphere Zone name:** `hg-wld01-zone01`

[![Activate a Supervisor, page 2: Cluster Deployment tab, Supervisor name hg-wld01-sup01, control plane high availability enabled, cluster humbledgeeks-wld01-cl01 with four hosts, vSphere Zone name hg-wld01-zone01.](images/btb-ch10-05-supervisor-location.png "Page 2: one cluster, one zone, a highly available control plane.")](images/btb-ch10-05-supervisor-location.png)

### Page 3: Storage

Three selections, and I gave all three the policy I'd just created: `hg-nfs-a300`. The first places the control plane VMs. The other two, ephemeral disks and the image cache, are used by vSphere Pods. I'm not using vSphere Pods in this chapter, and one policy for all three keeps it simple.

[![Activate a Supervisor, page 3: Control Plane Storage Policy, Ephemeral Disks Storage Policy and Image Cache Storage Policy all set to hg-nfs-a300.](images/btb-ch10-06-supervisor-storage.png "Page 3: the same policy for all three.")](images/btb-ch10-06-supervisor-storage.png)

### Page 4: Management Network

This is how the control plane VMs talk to vCenter. I chose **Static** on the workload domain's management port group and gave it the first of my five addresses. Five, for three VMs, because the Supervisor also needs a floating address and one spare that it uses during updates.

- **Network:** the management port group on VDS-01
- **IP addresses:** 10.103.16.160 to 10.103.16.164
- **Subnet mask and gateway:** 255.255.255.0 and 10.103.16.1
- **DNS and NTP:** 10.103.20.11 and 10.103.20.12, the domain controllers
- **DNS search domain:** humbledgeeks.com

DHCP is offered too. For something this central, I want to know its addresses before it has them.

[![Activate a Supervisor, page 4: Management Network in Static mode on the management port group, addresses 10.103.16.160 to 10.103.16.164, mask 255.255.255.0, gateway 10.103.16.1, DNS and NTP on the two domain controllers, search domain humbledgeeks.com.](images/btb-ch10-07-management-network.png "Page 4: five addresses on the management VLAN.")](images/btb-ch10-07-management-network.png)

### Page 5: Workload Network

This is the page where Chapter 9 pays off. Every object the wizard asks for already exists, and it found them on its own:

- **NSX Project:** Default
- **VPC Connectivity Profile:** Default VPC Connectivity Profile
- **External IP Blocks:** `vpc-external-10.103.50.0-24`
- **Private (Transit Gateway) IP Blocks:** `vpc-private-tgw-10.250.0.0-16`
- **Private (VPC) CIDRs:** 172.26.0.0/16
- **Service CIDR:** 172.24.0.0/16
- **DNS and NTP:** the domain controllers again

The wizard filled in the two CIDRs with its own defaults. I replaced both with the ranges from my plan. The page also shows how much of each block is already in use. My external block stood at 12.89%, which is the Chapter 9 VPC. I'll come back to that number at the end.

[![Activate a Supervisor, page 5: Workload Network with NSX Project Default, the Default VPC Connectivity Profile, external block vpc-external-10.103.50.0-24 at 12.89% usage, private transit gateway block vpc-private-tgw-10.250.0.0-16, Private VPC CIDR 172.26.0.0/16 and Service CIDR 172.24.0.0/16.](images/btb-ch10-08-workload-network.png "Page 5: every object on this page was built in Chapter 9.")](images/btb-ch10-08-workload-network.png)

### Page 6: Advanced Settings

- **Supervisor Control Plane Size:** Small. It's plenty for a lab with a handful of clusters, and the control plane can be scaled up later if that changes.
- **API Server DNS Name:** `dc3-vcf-sup01.humbledgeeks.com`. This puts the name into the API server's certificate, so I can log in by name later and have the certificate match.

[![Activate a Supervisor, page 6: Supervisor Control Plane Size Small, API Server DNS Name dc3-vcf-sup01.humbledgeeks.com.](images/btb-ch10-09-advanced-settings.png "Page 6: the size, and the name that goes into the certificate.")](images/btb-ch10-09-advanced-settings.png)

### Page 7: Ready to complete

The last place to catch a wrong value. I read the management addresses and the two CIDRs twice.

[![Activate a Supervisor, Ready to complete: vCenter and network, Supervisor location, storage policies and management network settings listed for review.](images/btb-ch10-10-review.png "Page 7: read it twice, then finish.")](images/btb-ch10-10-review.png)

### The result

I started the activation late in the evening and left it to work, so I don't have a duration to give you. The next morning the Supervisor was there: Config Status **Running**, four hosts, and a control plane address of **10.103.50.5**, taken from the external block.

[![Kubernetes Infrastructure, Supervisors: hg-wld01-sup01 with Config Status Running, Host Config Status Running, 4 hosts, control plane node address 10.103.50.5 and version v1.35.8.](images/btb-ch10-11-supervisor-running.png "The Supervisor, running, with an API address from the Chapter 9 external block.")](images/btb-ch10-11-supervisor-running.png)

In the inventory, the cluster now has a **Namespaces** resource pool holding three control plane VMs and three system namespaces that the Supervisor created for its own services.

[![vc02 inventory: under humbledgeeks-wld01-cl01, a Namespaces resource pool with three system namespaces and SupervisorControlPlaneVM 1, 2 and 3.](images/btb-ch10-12-control-plane-vms.png "Three control plane VMs, as ordinary VMs in the inventory.")](images/btb-ch10-12-control-plane-vms.png)

The Supervisor also comes with a set of **Supervisor Services** already active: VM Service, the Kubernetes Service, the Velero vSphere Operator and the Local Consumption Interface. The Kubernetes Service is VKS. That's the part that knows how to turn a YAML file into a cluster.

[![Kubernetes Infrastructure, Services: VM Service, Local Consumption Interface, Velero vSphere Operator and Kubernetes Service, each shown as an active core service.](images/btb-ch10-38-supervisor-services.png "The Kubernetes Service card is VKS.")](images/btb-ch10-38-supervisor-services.png)

## What the Supervisor Built in NSX

**Why:** I didn't create a single NSX object in this chapter, but NSX has new ones. Before building on top of them, I wanted to see what the Supervisor made, and I changed nothing while looking.

After the activation, the NSX VPC overview went from one VPC to three:

- **HG-3Tier-VPC**, my application VPC from Chapter 9, with its three subnets. Untouched.
- **kube-system_dbxx6**, with one private VPC subnet. This is where the three control plane VMs live.
- **vmware-system-supervisor-ser...** (NSX shortens the name), with one subnet from the private transit gateway block. This one is for the Supervisor Services.

[![NSX VPC Overview: 3 Virtual Private Clouds, 5 VPC subnets and 8 VMs, with HG-3Tier-VPC at three subnets and one subnet each for kube-system_dbxx6 and the Supervisor Services VPC.](images/btb-ch10-13-nsx-supervisor-vpcs.png "Two new VPCs, created by the Supervisor, next to the one from Chapter 9.")](images/btb-ch10-13-nsx-supervisor-vpcs.png)

All of them hang off the same Default Transit Gateway. That's exactly the picture the wizard drew on page 1, and it's why nothing on the physical network had to change: to my Meraki MX, the Supervisor's API address is just one more address in a /24 it already routes to the Tier-0.

It also answers a question I had about the private VPC CIDR. The control plane VMs took addresses from 172.26.0.0/16 inside their VPC. Later, my cluster nodes did the same inside theirs. The same private range is reused in each VPC without conflict, because a private VPC subnet is never routable outside its own VPC.

## The First vSphere Namespace

**Why:** a VKS cluster can't be created directly on the Supervisor. It has to live in a vSphere Namespace, and the namespace decides who can create it, what storage it may use, how big its nodes may be and which network it sits on.

I created the namespace in vc02 under **Kubernetes Infrastructure > Namespaces**. The wizard has four pages: Location, Configuration, Add Zones and Review.

- **Location:** the Supervisor `hg-wld01-sup01`
- **Name:** `hg-vks-lab`. The wizard warns that a namespace can't be renamed.
- **Description:** what it's for, in one line. Six months from now I'll be glad it's there.
- **Override the default network settings:** left unticked
- **Zone:** `hg-wld01-zone01`

[![Create Namespace, Configuration page: name hg-vks-lab, a description, and the option to override the default network settings left unticked.](images/btb-ch10-14-new-namespace.png "A name that can't be changed later, and the default network settings kept.")](images/btb-ch10-14-new-namespace.png)

Leaving the network box unticked is a real decision, not a skipped one. With the defaults, the namespace gets its own new VPC, built from the same connectivity profile and IP blocks the Supervisor uses. The alternative is to override and point the namespace at different network settings. One VPC per namespace gives each namespace its own outbound NAT address, which makes it easy to tell on the rest of the network where traffic came from.

A new namespace is an empty boundary. Three more settings make it usable, and the documentation covers each in [Create and configure a vSphere Namespace on a Supervisor with VPC](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/configuring-and-managing-vsphere-namespaces/managing-vsphere-namespaces-on-a-supervisor-with-nsx-vpc/create-and-configure-a-vsphere-namespace-on-a-supervisor-with-vpc.html).

**Storage.** I added the policy `hg-nfs-a300`. A limit can be set per policy, and in a shared environment I would set one so a single team can't fill the datastores. This namespace is mine alone and the datastores have plenty of room, so I left it without a limit.

**VM classes.** A [VM class](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/configuring-vsphere-namespaces-for-hosting-tkg-service-clusters/using-vm-classes-with-tkg-service-clusters.html) is a VM size that a cluster node is allowed to be. I associated three:

| VM class | vCPU | Memory | Reservation |
|---|---|---|---|
| best-effort-medium | 2 | 8 GiB | None |
| best-effort-large | 4 | 16 GiB | None |
| guaranteed-medium | 2 | 8 GiB | Full |

A guaranteed class reserves its CPU and memory on the host. A best-effort class doesn't, and shares like any other VM. I'm using best-effort for the cluster, and kept one guaranteed class available so I can compare them later.

**Permissions.** On the Permissions tab I gave my Active Directory admin group, `Infra_Admins`, the role **Namespaces Owner**. In 9.1.2 the role list in that dialog is the full vCenter role list, and the namespace roles are the ones that start with "Namespaces": View, Edit and Owner, plus a query role. The older documentation calls them Can view, Can edit and Owner.

[![The hg-vks-lab namespace Permissions tab: HUMBLEDGEEKS.COM\Infra_Admins with the role Namespaces Owner, defined on this object and its children.](images/btb-ch10-15-namespace-permissions.png "An Active Directory group as the namespace owner.")](images/btb-ch10-15-namespace-permissions.png)

I left CPU and memory without limits as well. The cluster is small compared to what the four hosts can carry, and I'd rather show quotas inside the cluster in the next chapter, where they're easier to demonstrate.

Each of those vCenter settings shows up on the Kubernetes side as an object, which is the idea I most wanted to get across in this section:

[![What is set on the hg-vks-lab namespace in vCenter and what it becomes in Kubernetes: permissions decide who can log in, the storage policy becomes two StorageClasses, VM classes become VirtualMachineClass objects, the default network settings become a VPC with its own outbound NAT address, and no limits means no quota.](images/btb-ch10-diagram-03-namespace.png "The namespace turns vCenter settings into Kubernetes objects.")](images/btb-ch10-diagram-03-namespace.png)

And in NSX, a fourth VPC appeared: `hg-vks-lab_cwv8g`, attached to the same transit gateway, with the private CIDR 172.26.0.0/16 and, for the moment, no subnets at all. Nothing lives in the namespace yet, so NSX hasn't built anything for it beyond the VPC itself.

[![NSX VPC list with hg-vks-lab_cwv8g expanded: Private VPC IP CIDR 172.26.0.0/16, connected through the Default Transit Gateway, and the topology view showing No Subnets Configured.](images/btb-ch10-17-namespace-vpc-before.png "Before the cluster: the namespace has a VPC, and the VPC is empty.")](images/btb-ch10-17-namespace-vpc-before.png)

## Connecting with the VCF CLI

**Why:** from here on, the work moves from the vSphere Client to the command line. I needed a name for the API, the tools installed inside the lab, and a login that verifies the server's certificate instead of skipping the check.

### A DNS name, after the address exists

The Supervisor chose 10.103.50.5 on its own, so the DNS record has to come after the activation, not before. I added an A record for `dc3-vcf-sup01` on the domain controllers, and confirmed that the name resolves and the API answers by name from inside the lab.

### The tools

The namespace's Summary page in vCenter links to a download page served by the Supervisor itself, at its API address. In 9.1.2 it offers the **VCF Consumption Command Line Interface**, the VCF CLI, with a choice of operating system and architecture.

[![The VCF Consumption Command Line Interface download page served by the Supervisor, with Linux and AMD64 selected and the getting started steps: extract the archive, vcf context create, vcf context list, vcf context use.](images/btb-ch10-19-vcf-cli-download.png "The Supervisor serves its own CLI download page.")](images/btb-ch10-19-vcf-cli-download.png)

On `hg-vlan18-01`, the Linux archive unpacks to a single executable. I installed it as `vcf`, and added kubectl at the same minor version as the Supervisor:

```
tar -xvzf vcf-cli.tar.gz
sudo install -m 0755 vcf-cli-linux_amd64 /usr/local/bin/vcf
vcf version
kubectl version --client
```

That reported VCF CLI v9.1.2 and kubectl v1.35.0. If you've used earlier releases, this replaces the `kubectl vsphere login` plugin. Broadcom's steps are in [Download and install the CLI tools](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/download-and-install-the-kubernetes-cli-tools-for-vsphere.html).

### Trusting the certificate

The Supervisor's login endpoint on port 443 presents a certificate issued by vc02's own certificate authority. My admin VM doesn't trust that CA by default, and I didn't want to get into the habit of skipping verification. vCenter publishes its root certificates at `/certs/download.zip`, so I downloaded the bundle from vc02, saved the root certificate as `~/vc02-ca.crt`, and checked with openssl that the Supervisor's certificate on 443 verifies against it. It did.

One detail worth knowing: the Kubernetes API on port 6443 uses a different certificate, issued by the Supervisor's internal Kubernetes CA. The CLI handles that for you. It's only confusing if you test the wrong port by hand.

### Logging in

```
vcf context create --endpoint dc3-vcf-sup01.humbledgeeks.com \
  --username <user@domain> --ca-certificate ~/vc02-ca.crt
```

The CLI asks for a name for the context, which I called `hg-sup01`, and then the password. The account is my Active Directory login, through the VCF SSO configuration from Chapter 8. It answered **Logged in successfully** and saved one context for the Supervisor and one for each namespace my account can reach, including `hg-sup01:hg-vks-lab`. That context exists because of the Owner role I gave my group on the namespace.

[![Terminal on hg-vlan18-01: vcf context create against dc3-vcf-sup01.humbledgeeks.com with a CA certificate, the prompt for a context name, Logged in successfully, and the list of saved contexts including hg-sup01 and hg-sup01:hg-vks-lab.](images/btb-ch10-20-vcf-cli-login.png "One login, one context per namespace. The account name is blurred.")](images/btb-ch10-20-vcf-cli-login.png)

The first thing I asked the Supervisor was what it's made of:

[![kubectl get nodes on the Supervisor: three control plane nodes at v1.35.8 and the four ESXi hosts dc3-hst-esxi05 to 08 as agent nodes, all Ready.](images/btb-ch10-21-supervisor-nodes.png "Seven nodes: three control plane VMs and my four ESXi hosts.")](images/btb-ch10-21-supervisor-nodes.png)

Seven nodes, all Ready. Three are the control plane VMs. The other four are my ESXi hosts, listed as Kubernetes nodes with the role `agent`. They belong to the Supervisor. They aren't the nodes of a VKS cluster, which are six separate VMs that I create later in this chapter. Seeing `dc3-hst-esxi05` in the output of `kubectl get nodes` was the moment the idea of the Supervisor stopped being abstract for me.

## Asking the Supervisor What It Offers

**Why:** a cluster YAML file names four things that only exist on my Supervisor: a Kubernetes release, a cluster template, VM sizes and a storage class. I could have copied those values from an example and hoped. Instead, I asked the Supervisor four questions first, so every value in my file is one it told me it has.

This was my favorite five minutes of the build, because it's where the vCenter work from the earlier sections comes back as Kubernetes objects.

I switched to the namespace context and ran four commands:

```
vcf context use hg-sup01:hg-vks-lab
kubectl get kr
kubectl get clusterclass -A
kubectl get virtualmachineclass
kubectl get storageclass
```

| Command | What it answers | Field it fills in the cluster file | What my Supervisor said |
|---|---|---|---|
| `kubectl get kr` | Which Kubernetes releases can be built here | `topology.version` | 1.33 to 1.36 usable. I chose `v1.35.11---vmware.7-vkr.1` |
| `kubectl get clusterclass -A` | Which cluster templates are installed | `topology.classRef` | `builtin-generic-v3.7.0` in `vmware-system-vks-public` |
| `kubectl get virtualmachineclass` | Which VM sizes this namespace may use | The `vmClass` variable | The three classes I associated |
| `kubectl get storageclass` | Which storage this namespace offers | The `storageClass` variable | `hg-nfs-a300` and `hg-nfs-a300-latebinding` |

### Kubernetes releases

`kr` is short for Kubernetes release. The list comes from the content library, and it's long: 51 releases, from 1.25 to 1.37.

[![kubectl get kr: 51 Kubernetes releases from v1.25.7 to v1.37.3 with READY and COMPATIBLE columns, True for the 1.33 to 1.36 releases and False for older and newer ones.](images/btb-ch10-22-kubernetes-releases.png "Listed is not the same as usable. READY and COMPATIBLE are the columns that matter.")](images/btb-ch10-22-kubernetes-releases.png)

Being in the list doesn't mean a release can be used. The library carries far more than this Supervisor can run. The two columns that matter are **READY** and **COMPATIBLE**, and both are True only for 1.33 through 1.36. Older releases and the 1.37 releases are listed and not compatible. One release in the middle, v1.35.0, is marked as deactivated by a later 1.35 build.

I chose the newest 1.35 release, `v1.35.11---vmware.7-vkr.1`, and not the newest release overall. Two reasons. It's the same minor version as the Supervisor itself, 1.35.8. And staying one minor version behind the newest usable release, 1.36, leaves me a real rolling upgrade to perform later, which is an exam topic I want to practice on a cluster that has something running on it.

Note the name format. The cluster file wants the value from the NAME column, with the three hyphens, not the version with the plus sign.

### Cluster templates, VM classes and storage classes

A **ClusterClass** is the template a cluster is stamped from. It defines what a control plane and a node pool look like, and which variables I'm allowed to set. VKS ships them versioned, and the newest on my Supervisor is `builtin-generic-v3.7.0`.

The VM classes are exactly the three I associated with the namespace in vCenter, no more. A class that isn't in this list isn't available to clusters in this namespace.

[![kubectl get clusterclass -A listing builtin-generic-v3.1.0 to v3.7.0 in vmware-system-vks-public, and kubectl get virtualmachineclass listing best-effort-large with 4 CPU and 16Gi, best-effort-medium and guaranteed-medium with 2 CPU and 8Gi.](images/btb-ch10-23-clusterclass-vmclass.png "The templates the Supervisor ships, and the three VM classes the namespace allows.")](images/btb-ch10-23-clusterclass-vmclass.png)

The storage classes were the surprise. I assigned one storage policy, and Kubernetes shows two storage classes:

[![kubectl get storageclass: hg-nfs-a300 with volume binding mode Immediate and hg-nfs-a300-latebinding with WaitForFirstConsumer, both using the provisioner csi.vsphere.vmware.com, reclaim policy Delete, volume expansion allowed.](images/btb-ch10-24-storageclass.png "One vSphere storage policy, two Kubernetes storage classes.")](images/btb-ch10-24-storageclass.png)

Both point at the same policy and the same two datastores. The difference is when the volume is created. `hg-nfs-a300` binds immediately: the volume is created as soon as it's claimed. `hg-nfs-a300-latebinding` waits until a pod that uses the claim is scheduled, so the volume can be created where that pod will run. With a single zone, as I have, the result is the same either way. With several zones, late binding is what keeps a volume and its pod in the same place.

Both classes allow volume expansion, and both delete the underlying volume when the claim is deleted. That last one is worth remembering before deleting anything with data in it.

## The First VKS Cluster, Line by Line

**Why:** this is what the whole chapter has been building toward, and it turns out to be the shortest step. The cluster is one YAML file. Understanding each line of it is the difference between being able to change it later and being afraid to.

Here's the file exactly as I applied it. It's also in the series repository as [hg-vks-cl01.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch10-supervisor-vks/cluster/hg-vks-cl01.yaml), with comments on what to change for your own environment.

```yaml
apiVersion: cluster.x-k8s.io/v1beta2
kind: Cluster
metadata:
  name: hg-vks-cl01
  namespace: hg-vks-lab
spec:
  clusterNetwork:
    pods:
      cidrBlocks: ["172.28.0.0/16"]
    services:
      cidrBlocks: ["172.29.0.0/16"]
    serviceDomain: cluster.local
  topology:
    classRef:
      name: builtin-generic-v3.7.0
      namespace: vmware-system-vks-public
    version: v1.35.11---vmware.7-vkr.1
    controlPlane:
      replicas: 3
    workers:
      machineDeployments:
        - class: node-pool
          name: np-general
          replicas: 3
          variables:
            overrides:
              - name: vmClass
                value: best-effort-large
    variables:
      - name: vmClass
        value: best-effort-medium
      - name: storageClass
        value: hg-nfs-a300
      - name: volumes
        value:
          - name: containerd
            mountPath: /var/lib/containerd
            capacity: 40Gi
```

| Lines | What they say | Why I set them this way |
|---|---|---|
| `apiVersion`, `kind` | A Cluster API `Cluster` object | This is the open source Cluster API, not a VMware-only resource. The older `TanzuKubernetesCluster` kind is not what new clusters use |
| `metadata.namespace` | The vSphere Namespace that owns the cluster | The cluster inherits its access, storage, VM classes and VPC from `hg-vks-lab` |
| `clusterNetwork` | Pod and service ranges inside the cluster | Set explicitly so they don't overlap my lab, the Supervisor's ranges or the IP blocks. They only exist inside the cluster |
| `classRef` | The ClusterClass to build from | The value from `kubectl get clusterclass -A` |
| `version` | The Kubernetes release | The NAME from `kubectl get kr` |
| `controlPlane.replicas` | Three control plane nodes | One or three. Three keeps the cluster's API and etcd available through the loss of a node, and through an update |
| `machineDeployments` | One node pool, `np-general`, with three workers | A node pool is a group of identical workers. More pools can be added later for different sizes |
| `overrides` | Workers use `best-effort-large` | A value set on a pool overrides the cluster-wide variable for that pool only |
| `variables.vmClass` | The default size, `best-effort-medium` | Applies to everything without an override, which here means the control plane |
| `variables.storageClass` | `hg-nfs-a300` | Where the nodes' own disks are placed |
| `variables.volumes` | A separate 40 GiB volume for `/var/lib/containerd` | Container images are stored there, and the node's system disk is small. This keeps images from filling it |

Two Broadcom pages match this file: the [VKS 3.7.0 API reference for `cluster.x-k8s.io/v1beta2`](https://developer.broadcom.com/xapis/vmware-vsphere-kubernetes-service/3.7.0/api-docs.html#cluster.x-k8s.io-v1beta2) and the full list of [cluster variables](https://developer.broadcom.com/xapis/vmware-vsphere-kubernetes-service/3.7.0/variable-docs.html) for the same version. Their [default cluster example](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-consumption/latest/managing-vsphere-kuberenetes-service-clusters-and-workloads/about-tkg-cluster-provisioning/using-the-cluster-v1beta1-api/using-the-versioned-clusterclass/v1beta1-example-default-cluster.html) is useful for seeing the overall shape, but it's written for the older `v1beta1` API, so don't copy its field names into a `v1beta2` file.

### Applying it

Before applying anything, I asked the Supervisor to check the file without creating it:

```
kubectl apply --dry-run=server -f hg-vks-cl01.yaml
kubectl apply -f hg-vks-cl01.yaml
kubectl get cluster,machine -n hg-vks-lab
```

A server-side dry run sends the file through the same validation as a real apply. It came back clean, so I applied it for real and watched.

The build has an order to it. The first control plane node is created on its own. The workers are created early and wait for that first node. Once it's up, the workers join, and the second and third control plane nodes are added one at a time. The cluster reported **available in under nine minutes, and all six nodes were ready in under ten**.

[![kubectl get cluster,machine in hg-vks-lab: cluster hg-vks-cl01 on ClusterClass builtin-generic-v3.7.0, available True, control plane 3 desired and 3 available, workers 3 desired and 3 available, phase Provisioned, and six machines Running in failure domain hg-wld01-zone01 at v1.35.11.](images/btb-ch10-25-cluster-available.png "Three control plane machines and three workers, all running.")](images/btb-ch10-25-cluster-available.png)

In vCenter, the nodes are ordinary virtual machines. They appear under the namespace, inside an object named for the cluster.

[![vc02 inventory: under Namespaces, hg-vks-lab contains hg-vks-cl01 with six node VMs, three np-general workers and three control plane nodes, next to the system namespaces and the three Supervisor control plane VMs.](images/btb-ch10-26-node-vms.png "Kubernetes nodes are VMs. vCenter shows them where you'd expect.")](images/btb-ch10-26-node-vms.png)

The namespace's Summary page tells the same story from the vSphere side. I captured this a few minutes into the build: one Kubernetes cluster, the first persistent volume claims already made for node disks, three VM classes and no limits.

[![The hg-vks-lab namespace Summary a few minutes into the cluster build: Config Status Running, storage policy hg-nfs-a300 with no limit, 1 Kubernetes cluster, 3 associated VM classes, 1 zone.](images/btb-ch10-18-namespace-summary.png "The namespace while the cluster was building.")](images/btb-ch10-18-namespace-summary.png)

### What changed in NSX

The namespace's VPC is no longer empty. NSX now shows one private VPC subnet in `hg-vks-lab_cwv8g`, with six VMs on it. I didn't create a subnet, a segment or a port. Applying one YAML file to the Supervisor did.

[![NSX VPC list with hg-vks-lab_cwv8g expanded after the cluster was built: the topology now shows a Private VPC Subnet with 6 VMs under the VPC gateway.](images/btb-ch10-37-namespace-vpc-after.png "After the cluster: one subnet, six VMs, created by the Supervisor.")](images/btb-ch10-37-namespace-vpc-after.png)

The namespace's own network page in vCenter shows the same objects from the other side: the NSX project, the connectivity profile, the VPC, and both IP blocks with their usage.

[![The hg-vks-lab namespace network settings in vCenter: NSX Project Default, Default VPC Connectivity Profile, VPC hg-vks-lab_cwv8g, external block vpc-external-10.103.50.0-24, private transit gateway block, Private VPC CIDR 172.26.0.0/16 and default subnet size 32.](images/btb-ch10-16-namespace-network.png "What the namespace inherited from Chapter 9, seen from vCenter.")](images/btb-ch10-16-namespace-network.png)

### Logging in to the cluster

The cluster has its own API, at its own address, so it needs its own context. The login is the same command as before with two more flags:

```
vcf context create --endpoint dc3-vcf-sup01.humbledgeeks.com \
  --username <user@domain> --ca-certificate ~/vc02-ca.crt \
  --workload-cluster-name hg-vks-cl01 --workload-cluster-namespace hg-vks-lab
```

It reported a successful login to the cluster at **10.103.50.8**, a second address from the external block. Broadcom's steps are in [Log in to a VKS cluster with the VCF CLI](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/connect-to-a-tkg-service-cluster-as-a-vcenter-single-sign-on-user-with-kubectl/log-in-using-credentials.html).

Pay attention to the context names here. I named this context `hg-vks-cl01`, and the CLI saved two: `hg-vks-cl01`, which is the Supervisor again, and `hg-vks-cl01:hg-vks-cl01`, which is the cluster. The pattern is `<context>:<namespace>` for a namespace and `<context>:<cluster>` for a workload cluster. My habit now is to run `kubectl get nodes` before applying anything. If ESXi hosts are in the list, I'm talking to the Supervisor.

```
vcf context use hg-vks-cl01:hg-vks-cl01
kubectl get nodes -o wide
```

## Validating the Platform

**Why:** a cluster that reports Available has proven that its nodes booted. It hasn't proven that it can pull an image, give a pod a disk, hand out a load balancer address, resolve a name or reach the outside. Those are the things my applications will need in the next chapter, so I tested each one before calling this done.

### Nodes and system pods

Six nodes, all Ready, all at v1.35.11, running Photon OS with containerd. Their addresses, 172.26.0.2 to .7, come from the private subnet in the namespace's VPC.

[![kubectl get nodes -o wide on hg-vks-cl01: three np-general workers and three control plane nodes, all Ready at v1.35.11, internal addresses 172.26.0.2 to 172.26.0.7, VMware Photon OS, containerd.](images/btb-ch10-27-nodes-ready.png "Six nodes, ready, on addresses from the namespace VPC.")](images/btb-ch10-27-nodes-ready.png)

`kubectl get pods -A` listed 48 system pods, all Running. Nothing here was installed by me. The cluster arrived with its networking (Antrea), DNS (CoreDNS), the vSphere storage driver, and the usual control plane components, three of each for the three control plane nodes.

[![kubectl get pods -A on hg-vks-cl01, first part of the list: Antrea agents and controller, CoreDNS, etcd, kube-apiserver, kube-controller-manager, kube-proxy and kube-scheduler pods, the cloud provider and the vSphere CSI controller, all Running.](images/btb-ch10-28-system-pods.png "Part of the system pod list. The cluster arrives with networking, DNS and storage in place.")](images/btb-ch10-28-system-pods.png)

### A smoke test

For the rest, I wrote a small manifest, [smoke-test.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch10-supervisor-vks/validation/smoke-test.yaml), that's in the repository next to the cluster file. It creates a namespace with five objects: a 1 GiB volume claim, an NGINX Deployment with two replicas, a LoadBalancer Service in front of it, and a small toolbox pod with the volume mounted. Every container runs as a non-root user, so the manifest is accepted under the restricted pod security standard without changing any cluster settings.

```
kubectl apply -f smoke-test.yaml
kubectl -n smoke-test get pods,pvc,svc
```

Less than a minute later:

[![kubectl get pods,pvc,svc in the smoke-test namespace: two smoke-web pods and the toolbox pod Running, the claim smoke-pvc Bound to a 1Gi volume on storage class hg-nfs-a300, and the service smoke-web of type LoadBalancer with external IP 10.103.50.9.](images/btb-ch10-29-smoke-test.png "Images pulled, a volume bound and a load balancer address assigned, in under a minute.")](images/btb-ch10-29-smoke-test.png)

That one screen answers three questions. The pods are Running, so the nodes can pull images from a public registry. The claim is Bound, so the storage class works. And the Service has an external address, **10.103.50.9**, from the Chapter 9 external block.

### The load balancer, from the lab

An address in a table isn't a working path. From `hg-vlan18-01`, on VLAN 18, I requested the page:

[![curl of http://10.103.50.9 from hg-vlan18-01 returning the first lines of the nginx welcome page.](images/btb-ch10-30-loadbalancer-curl.png "From a VM on a lab VLAN, through the MX, the Tier-0 and the VPC, to a pod.")](images/btb-ch10-30-loadbalancer-curl.png)

That request left a lab VLAN, was routed by the MX to the Tier-0 using the static route from Chapter 9, and reached a pod inside a cluster that didn't exist an hour earlier. I didn't add a route, a NAT rule or a load balancer for it. With VPC networking, NSX provides the load balancing for both the cluster API addresses and Services like this one, so there's no separate load balancer product to deploy. I haven't looked at the load balancer objects in NSX itself yet. That's on my list for the next chapter.

### Where a volume actually lives

This is the part I was most curious about. On NetApp NFS, what is a Kubernetes volume?

Inside the toolbox pod, the mounted volume looks like this:

[![Inside the toolbox pod: df -T /data shows /dev/sdc with filesystem type ext4 mounted on /data, and a test file written and read back.](images/btb-ch10-31-volume-inside-pod.png "Inside the pod it's a local ext4 disk, not an NFS mount.")](images/btb-ch10-31-volume-inside-pod.png)

It's a block device, `/dev/sdc`, formatted ext4. Not an NFS mount. The pod has no idea NFS is involved. That matters for applications that don't behave well on network file systems, and it's the opposite of what I assumed before I looked.

The chain from the pod down to the array goes like this:

1. In the cluster, the claim `smoke-pvc` is bound to a persistent volume.
2. On the Supervisor, that volume appears as a claim in the `hg-vks-lab` namespace. Its name is the cluster's ID followed by the volume's ID, which is how I matched the two.
3. The Supervisor's claim is bound to its own volume, and that's the name vCenter shows.
4. In vCenter, it's a container volume: a virtual disk on one of the NFS datastores, attached to the worker VM where the pod runs.
5. On the array, that disk is a file in the NFS volume behind the datastore.

So the storage path is: pod, ext4 filesystem, virtual disk, VM, datastore, NFS, NetApp. Kubernetes asks for a volume, vSphere creates a virtual disk, and the datastore is NFS only from the hosts' point of view.

[![Logical mapping from a Kubernetes pod's ext4 filesystem and its persistent volume claim through vSphere CSI, a VKS worker VM's virtual disk, an NFS 3 datastore and the NetApp AFF A300.](images/btb-ch10-art-01-persistent-storage.jpg "In this lab's block-volume example, the pod sees an ext4 filesystem on a virtual disk; ESXi accesses the backing datastore using NFS. The PVC/PV and CSI are the provisioning and ownership mapping, not a literal data-plane hop. The Supervisor-side PVC/PV mapping is described in the accompanying text.")](images/btb-ch10-art-01-persistent-storage.jpg)

This is how a block volume from this storage policy behaves. Other Kubernetes storage types, such as shared file volumes, are mounted differently.

Looking at the Supervisor's claims showed me something else I hadn't expected:

[![kubectl get pvc in the hg-vks-lab namespace on the Supervisor: 13 claims, all Bound on hg-nfs-a300. One 1Gi claim for the smoke test, and for each of the six nodes a 20Gi system disk and a 40Gi containerd volume.](images/btb-ch10-32-supervisor-pvcs.png "Thirteen claims: one is my test volume, twelve are the nodes themselves.")](images/btb-ch10-32-supervisor-pvcs.png)

There are thirteen claims, and I only made one. The other twelve are the cluster's own nodes. Each node VM has a 20 GiB system disk and a 40 GiB containerd volume, and the Supervisor tracks every one of them as a persistent volume claim against my storage policy. Two things follow from that.

First, the `volumes` variable I set at the cluster level applied to all six nodes, control plane included, not only to the workers. That's what "cluster-wide variable" means, and it's fine, but it's 120 GiB I hadn't counted. If I only wanted it on the workers, it belongs in the node pool's overrides.

Second, a storage limit on the namespace would have counted these. An empty six node cluster already claims about 360 GiB, thin provisioned. Worth knowing before choosing a limit.

vCenter shows the same thirteen under the cluster's **Monitor > Cloud Native Storage > Container Volumes**, spread across both NFS datastores by the policy.

[![vCenter Container Volumes for the cluster humbledgeeks-wld01-cl01: 13 container volumes listed with their datastore, nfs_ds01 or nfs_ds02, and their Supervisor volume names.](images/btb-ch10-33-container-volumes.png "The same volumes from the vSphere side, placed on both datastores by the policy.")](images/btb-ch10-33-container-volumes.png)

### DNS and outbound traffic

From the toolbox pod, I resolved one name inside the cluster and one in my lab:

[![nslookup from the toolbox pod: kubernetes.default.svc.cluster.local resolves to 172.29.0.1 and dc3-vcf-vc02.humbledgeeks.com resolves to 10.103.16.117, both answered by the cluster DNS service at 172.29.0.10.](images/btb-ch10-34-pod-dns.png "Cluster names and lab names both resolve from inside a pod.")](images/btb-ch10-34-pod-dns.png)

Both answers came from 172.29.0.10, the cluster's DNS service, which sits in the service range I set in the cluster file. Cluster names are answered there, and lab names are forwarded to my lab's DNS servers. The same pod also reached a public website, so outbound traffic works.

The last question was what address that outbound traffic carries. I used the same method as in Chapter 9: a small web server on `hg-vlan18-01`, a request from the pod, and the server's log.

[![A temporary web server on hg-vlan18-01 logging a request from the toolbox pod: the source address is 10.103.50.7.](images/btb-ch10-36-pod-egress.png "Traffic from a pod reaches the lab as 10.103.50.7.")](images/btb-ch10-36-pod-egress.png)

The pod's request arrived from **10.103.50.7**. That's the namespace VPC's outbound NAT address, assigned by the Default Outbound NAT setting from Chapter 9. Anything in my lab that needs to allow traffic from this namespace has one address to allow, and both clusters I plan to put in this namespace will share it.

### Cleaning up

The smoke test did its job, so I removed it. Deleting the namespace deletes everything in it, including the claim and the load balancer address. Because the storage class has a reclaim policy of Delete, the underlying virtual disk goes with the claim.

[![kubectl get nodes showing six Ready nodes, kubectl delete namespace smoke-test reporting the namespace deleted, and kubectl get ns listing the remaining system namespaces.](images/btb-ch10-39-cleanup.png "Six nodes ready, the test removed, only system namespaces left.")](images/btb-ch10-39-cleanup.png)

### What it cost in addresses

Back to the number from page 5 of the wizard. Before the Supervisor, NSX reported my external block as 12.89% used: 33 of 256 addresses, all allocated to the Chapter 9 VPC. At the end of this chapter it reports 16.02%, which works out to 41 of 256.

[![NSX IP Address Blocks: vpc-external-10.103.50.0-24 with 33 of 256 addresses used by HG-3Tier-VPC and an overall usage of 16.02%, and the private transit gateway block at 0.42%.](images/btb-ch10-40-ip-blocks.png "33 addresses from Chapter 9, 41 overall after the Supervisor, a namespace and a cluster.")](images/btb-ch10-40-ip-blocks.png)

So the platform as a whole accounts for eight more allocated addresses. I can name three of them from my own tests: 10.103.50.5 is the Supervisor API, 10.103.50.7 is the namespace's outbound NAT address, and 10.103.50.8 is the cluster API. I didn't trace the other five one by one, so I'm not going to guess at them. The smoke test's 10.103.50.9 was temporary and was handed back when I deleted it. The cluster's nodes and pods don't use this block at all. They live on private ranges.

## Chapter 10 Results

| Area | Result |
|---|---|
| Storage policy | `hg-nfs-a300`, tag based, matching exactly the two NFS datastores |
| Content library | `hg-vks-releases`, subscribed, 183 items, downloaded on demand |
| Supervisor | `hg-wld01-sup01` Running on four hosts, three control plane VMs, Kubernetes 1.35.8, API at `dc3-vcf-sup01.humbledgeeks.com` |
| Network | VCF Networking with VPC on the Chapter 9 transit gateway, profile and IP blocks. No physical network changes |
| CLI access | VCF CLI and kubectl on a lab VM, logged in with an Active Directory account over verified TLS |
| Namespace | `hg-vks-lab` with an AD group as owner, one storage policy, three VM classes and its own VPC |
| Cluster | `hg-vks-cl01`, Kubernetes 1.35.11, three control plane nodes and three workers, all Ready |
| Storage | A volume claimed, bound, written and read, and traced to a virtual disk on the NFS datastores |
| Load balancing | A LoadBalancer Service given 10.103.50.9 and reached from a lab VLAN |
| DNS and egress | Cluster and lab names resolve from a pod. Outbound traffic leaves as 10.103.50.7 |
| Cleanup | Smoke test removed and its address released |

## Certification Corner

Here's where this chapter's work meets the exam guides, without claiming more than I actually did.

In the [VCAP VCF vSphere Kubernetes Service exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide):

- Objective 1.3 is determining the reference architecture (NSX, VDS, zones) for a VKS deployment. Here: a single-zone Supervisor on VPC networking, and why I didn't choose the VDS option.
- Objectives 2.1 and 3.4 cover Supervisor capabilities and the process of enabling a Supervisor. Here: the seven page activation with a highly available control plane, and a look at the core Supervisor Services.
- Objectives 2.2 and 4.1 cover Supervisor networking with VDS, NSX segments or VPCs. Here: VPC only. The other options, and Avi, are study topics for me.
- Objective 2.3 is storage policies and persistent volume integration. Here: one tag based policy, the two storage classes it produced, and a volume traced end to end. One zone only.
- Objective 2.4 is identity and access. Here: a namespace role for an Active Directory group and login with the VCF CLI. External identity providers weren't part of this chapter.
- Objective 2.5 is Kubernetes releases and content libraries. Here: a subscribed library and reading `kubectl get kr`. Local and air-gapped libraries weren't part of this chapter.
- Objective 4.2 is configuring vSphere Namespaces and zones. Here: one namespace, in one zone.
- Objectives 4.5 and 4.14 cover provisioning clusters with kubectl and the VCF CLI, and editing cluster YAML. Here: writing the file and provisioning one cluster. Scaling, modifying and deleting clusters come in the next chapter.

In the [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide), objective 4.30 is creating Supervisor clusters with the NSX VPC, NSX segment, vDS and Avi options. Here: the VPC option.

The exams are written against VCF 9.0, and I'm running 9.1.2. A few differences worth knowing for this chapter: in 9.1.2 the Supervisor is managed under Kubernetes Infrastructure in the vSphere Client and VPC is the recommended network stack. Login is `vcf context create` with the VCF CLI, where older material shows `kubectl vsphere login`. And clusters are Cluster API `Cluster` objects built from a versioned ClusterClass, where older material shows `TanzuKubernetesCluster`. Go back to the exam guide and the 9.0 documentation as well.

## Frequently Asked Questions

### What's the difference between vSphere Supervisor and a VKS cluster?

The Supervisor is a Kubernetes control plane built into a vSphere cluster. It manages infrastructure: namespaces, VMs, volumes and clusters. A VKS cluster is a Kubernetes cluster made of VMs, created and maintained by the Supervisor, where applications run. See [What vSphere Supervisor and VKS are](#what-vsphere-supervisor-and-vks-are).

### Do I need three control plane nodes?

No. Both the Supervisor and a VKS cluster can run with one. Three keeps the Kubernetes API available when a node fails or is being updated. My lab has the capacity, so I chose three for both. Everything here is in one vSphere Zone, so this is control plane redundancy within that zone, not multi-zone or site-level resilience.

### Can VKS use NFS datastores?

Yes. My Supervisor control plane, my cluster nodes and my persistent volumes are all on NFS 3 datastores, selected by a tag based storage policy. Each volume is a virtual disk on the datastore, and the pod sees a local block device. See [Where a volume actually lives](#where-a-volume-actually-lives).

### Do I need a separate load balancer for VKS?

Not with VCF Networking with VPC. NSX provided the addresses and the load balancing for the Supervisor API, the cluster API and my test Service. I didn't deploy Avi.

### Which CLI do I use to log in?

In 9.1.2, the VCF CLI: `vcf context create` to log in and `vcf context use` to switch, with kubectl for everything after that. The Supervisor serves the download itself. See [Connecting with the VCF CLI](#connecting-with-the-vcf-cli).

### Why did one storage policy create two storage classes?

Each policy assigned to a namespace produces a class that binds immediately and a `-latebinding` class that waits until a pod is scheduled. They use the same storage. See [Asking the Supervisor what it offers](#asking-the-supervisor-what-it-offers).

### Which Kubernetes version should I pick for a cluster?

One that `kubectl get kr` shows as both READY and COMPATIBLE. I chose the newest release one minor version below the newest usable one, so an upgrade is still available to practice.

## Lessons Learned

- **The Supervisor isn't the cluster.** One runs the platform and one runs applications. Two APIs, two contexts.
- **Good networking makes this step boring.** Page 5 of the wizard was five dropdowns, because Chapter 9 was already done.
- **Create the storage policy and library first.** The wizard needs one, the cluster needs the other, and both take minutes.
- **Name the API after it has an address.** The Supervisor picks its own address from the external block.
- **Ask before you write.** Four commands gave me every value in the cluster file.
- **Listed isn't usable.** The content library holds more releases than a Supervisor can run. READY and COMPATIBLE decide.
- **Check which API you're talking to.** `kubectl get nodes` before `kubectl apply`.
- **Nodes are volumes too.** Every node disk is a claim against the namespace's storage policy, and a cluster-wide variable applies to every node.
- **A volume on NFS isn't an NFS mount.** The pod gets a block device. The NFS part stays between the hosts and the array.

## Technical References and Further Reading

**Broadcom and VMware**

- [Virtual Private Clouds in VMware vSphere Kubernetes Service: The Recommended Network Stack](https://blogs.vmware.com/cloud-foundation/2026/11/17/virtual-private-clouds-in-vmware-vsphere-kubernetes-service-the-recommended-network-stack/)
- [Architecting VMware vSphere Kubernetes Service on VCF: Top Webinar and Field Questions Answered](https://blogs.vmware.com/cloud-foundation/2026/06/09/architecting-vmware-vsphere-kubernetes-service-on-vcf-top-webinar-and-field-questions-answered/)
- [Operationalizing the VMware Cloud Foundation Control Plane for Kubernetes Workloads](https://blogs.vmware.com/cloud-foundation/2026/08/13/operationalizing-vmware-cloud-foundation-control-plane-for-kubernetes-workloads/)
- [Supervisor Networking with Virtual Private Clouds (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds.html)
- [Requirements for Supervisor Deployment with VPC Networking (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds/nsx-vpc-workflow-for-supervisor/requirements-for-supervisor-deployment-with-nsx-vpc.html)
- [Deploy a Supervisor with VPC Networking (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds/deploy-a-supervisor-with-nsx-vpc.html)
- [Supervisor Architecture (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/vsphere-supervisor-concepts/supervisor-architecture-and-components/supervisor-architecture.html)
- [vSphere Supervisor Release Notes (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/release-notes/vmware-vsphere-supervisor-release-notes.html)
- [Create a vSphere Storage Policy for VKS Clusters (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/create-a-vsphere-storage-policy-for-tkg-service-clusters.html)
- [Using Kubernetes Releases with VKS Clusters (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/administering-kubernetes-releases-for-tkg-service-clusters/using-kubernetes-releases-with-tkg-service-clusters.html)
- [Create a Subscribed Content Library (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/administering-kubernetes-releases-for-tkg-service-clusters/create-a-subscribed-content-library.html)
- [Create and Configure a vSphere Namespace on a Supervisor with VPC (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/configuring-and-managing-vsphere-namespaces/managing-vsphere-namespaces-on-a-supervisor-with-nsx-vpc/create-and-configure-a-vsphere-namespace-on-a-supervisor-with-vpc.html)
- [Configure vSphere Namespace Permissions (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/configuring-vsphere-namespaces-for-hosting-tkg-service-clusters/configure-vsphere-namespace-persmissions-for-vcenter-sso-users-and-groups.html)
- [Using VM Classes with VKS Clusters (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/configuring-vsphere-namespaces-for-hosting-tkg-service-clusters/using-vm-classes-with-tkg-service-clusters.html)
- [Download and Install the CLI Tools (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/download-and-install-the-kubernetes-cli-tools-for-vsphere.html)
- [Connect to the Supervisor as a vCenter Single Sign-On User (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/connect-to-the-supervisor-cluster-as-a-vcenter-single-sign-on-user.html)
- [Log In to a VKS Cluster with the VCF CLI (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/connect-to-a-tkg-service-cluster-as-a-vcenter-single-sign-on-user-with-kubectl/log-in-using-credentials.html)
- [VKS 3.7.0 API Reference, cluster.x-k8s.io/v1beta2 (Broadcom Developer Portal)](https://developer.broadcom.com/xapis/vmware-vsphere-kubernetes-service/3.7.0/api-docs.html#cluster.x-k8s.io-v1beta2)
- [Default Cluster Example, older v1beta1 API (Broadcom TechDocs)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-consumption/latest/managing-vsphere-kuberenetes-service-clusters-and-workloads/about-tkg-cluster-provisioning/using-the-cluster-v1beta1-api/using-the-versioned-clusterclass/v1beta1-example-default-cluster.html)
- [VKS Cluster Variables (Broadcom Developer Portal)](https://developer.broadcom.com/xapis/vmware-vsphere-kubernetes-service/3.7.0/variable-docs.html)
- [VCAP VCF vSphere Kubernetes Service exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)
- [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

**From HumbledGeeks**

- [Chapter 2: Back to the Lab: Building the Foundation](https://humbledgeeks.com/beyond-the-badge-chapter-2-back-to-the-lab-building-the-foundation/)
- [Chapter 5: Deploying VCF 9.1.2](https://humbledgeeks.com/beyond-the-badge-chapter-5-deploying-vcf-9-1-2/)
- [Chapter 6: VCF 9.1.2 Day 2, From Deployment to Operational Readiness](https://humbledgeeks.com/beyond-the-badge-chapter-6-vcf-9-1-2-day-2-operational-readiness/)
- [Chapter 7: Deploying a VCF 9.1.2 Workload Domain](https://humbledgeeks.com/beyond-the-badge-chapter-7-deploying-a-vcf-9-1-2-workload-domain/)
- [Chapter 8: VCF 9.1.2 Workload Domain Day 2 Configuration](https://humbledgeeks.com/beyond-the-badge-chapter-8-vcf-9-1-2-workload-domain-day-2/)
- [Chapter 9: Building the Network Foundation for VCF 9.1.2](https://humbledgeeks.com/vcf-9-1-2-nsx-networking-vds-vpc/)
- [Running DOOM on Kubernetes: vSphere Kubernetes Service (VKS) on My FlexPod VCF 9.1](https://humbledgeeks.com/running-doom-on-kubernetes-vsphere-kubernetes-service-vks-on-my-flexpod-vcf-91/)

## Let's Learn Together

This week's study group topic is the line between the Supervisor and a VKS cluster.

In your environments, who owns each side? Does one team run both, or does the platform team stop at the namespace and hand over from there? And if you've built clusters from YAML, which fields did you get wrong the first time?

Join the conversation in the VCP-VCF-StudyGroup channel on Discord. It's informal and open to everyone. If you'd like to join, please reach out to me on LinkedIn.

## What's Next?

With this chapter, the Kubernetes foundation is in place: a Supervisor, a namespace, a six node VKS cluster, storage that I can trace down to the array, and load balancer addresses that work from the lab. It's a platform with nothing running on it, which is the right place to stop.

Next, I'll put it to work. That means William Lam's DOOM deployment on a small throwaway cluster, a highly available NGINX with rolling updates and rollbacks, PostgreSQL on persistent storage, and moving a real application from Docker onto Kubernetes, along with the Day 2 tasks that come with running workloads: scaling, access control, quotas and network policy. After that comes a private container registry with Harbor.

Back to the lab!

Technology never stops evolving, and neither should we.

# VCAP-VCF VKS (3V0-24.25)

| | |
|---|---|
| Certification | VMware Certified Advanced Professional - VMware Cloud Foundation VKS |
| Exam | Advanced VMware Cloud Foundation 9 vSphere Kubernetes Service (3V0-24.25) |
| Format | 60 items, 135 minutes, passing score 300 (scaled) |
| Price | $250 USD |
| Language | English, Japanese |
| Certification page | https://www.broadcom.com/support/education/vmware/certification/VKS-9.0 |
| Exam guide | https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide |
| Status | Planned. Target: on or about March 15, 2027 (Allen, 2026-12-14). Not booked. |

Verified against the Broadcom pages above on 2026-12-12.

Note: some third-party sites list VKS under a different code. Broadcom's pages give 3V0-24.25 for VKS.

## What is tested

All five sections are tested.

| Section | Objectives | Lab chapter (planned) |
|---|---|---|
| 1. IT Architectures, Technologies, Standards | 1.1 to 1.3 | Chapter 14 |
| 2. VMware Cloud Foundation (VCF) Products and Solutions | 2.1 to 2.6 | Chapter 14 |
| 3. Plan and Design | 3.1 to 3.5 | Chapter 14 |
| 4. Deploy, Configure, and Operate VMware Cloud Foundation (VCF) | 4.1 to 4.14 | Chapter 15 |
| 5. Troubleshoot and Optimize | 5.1 to 5.5 | Chapter 16 |

The 33 objective titles are in the table at the end of this file, copied from the exam guide (dated November 2026) on 2026-12-12.

## Recommended training (from the exam guide)

VKS Advanced Design, VKS Advanced Configuration, VKS Advanced Troubleshooting.

The guide describes the minimally qualified candidate as having 6 to 12 months of experience with VKS components.

## Objectives, lab coverage and study progress

Titles are as printed in the exam guide. The "Hands-on in the proposed lab?" column is the assistant's assessment against the proposed design in `lab/design.md`, not Broadcom's and not yet reviewed by Allen.

| Objective | Title (from the exam guide) | Chapter | Hands-on in the proposed lab? | Studied | Done in the lab |
|---|---|---|---|---|---|
| 1.1 | Differentiate between VMs and containers to select the appropriate compute model | 14 | Study. Concept, no lab step. | | |
| 1.2 | Use Kubernetes architecture, networking, storage, service mesh, and Helm | 14 | Partly. Kubernetes basics hands-on in VKS clusters. Service mesh and Helm are extra installs. | | |
| 1.3 | Determine the reference architecture (NSX, VDS, Zones) for a VKS deployment | 14 | Study, backed by the lab's NSX based deployment. | | |
| 2.1 | Configure vSphere Supervisor capabilities, services, and architecture topologies | 14 | Yes | | |
| 2.2 | Configure Supervisor cluster networking with VDS, NSX Segments, or VPCs | 14 | Partly. One networking option will be built. The others are study. | | |
| 2.3 | Configure Supervisor storage policies and persistent volume integration across zones | 14 | Partly. Storage policies yes. "Across zones" needs more than the one workload cluster in the plan. | | |
| 2.4 | Configure VKS identity and access using external providers and Kubernetes admin credentials | 14 | Yes | | |
| 2.5 | Manage Kubernetes releases and content libraries (subscribed, local, and air-gapped) for VKS clusters | 14 | Partly. Subscribed and local libraries yes. Air-gapped is study unless simulated. | | |
| 2.6 | Configure CNIs, NSX networking objects, and TLS certificates and secure VKS clusters | 14 | Yes | | |
| 3.1 | Evaluate the implication for Load Balancer size on Supervisor functionality | 14 | Study, with the lab as the example. | | |
| 3.2 | Evaluate the implication for Namespace Network options | 14 | Study, with the lab as the example. | | |
| 3.3 | Evaluate the architecture of vSphere namespaces with ingress and egress options | 14 | Study, with the lab as the example. | | |
| 3.4 | Create the process of enabling a Supervisor cluster | 14 | Yes | | |
| 3.5 | Create an implementation of service mesh | 14 | Partly. Needs a service mesh installed in a VKS cluster. Not in the plan yet. | | |
| 4.1 | Create Supervisor clusters with NSX VPC, NSX Segment, vDS, and Avi load balancer options | 15 | Partly. The plan is NSX networking. The vDS and Avi options are not in the plan. | | |
| 4.2 | Configure and manage vSphere Namespaces and Zones | 15 | Partly. Namespaces yes. Zones need more than one workload cluster. | | |
| 4.3 | Create workloads as Supervisor Pods or via VM Service | 15 | Yes | | |
| 4.4 | Install, uninstall, and manage Supervisor add-on services (e.g., Harbor, external-dns) | 15 | Yes | | |
| 4.5 | Provision, delete, monitor and scale VKS clusters using kubectl and VCF CLI tools | 15 | Yes | | |
| 4.6 | Update VKS clusters through rolling updates and configuration changes | 15 | Yes | | |
| 4.7 | Create, configure, and upgrade autoscalers | 15 | Yes | | |
| 4.8 | Manage package repositories, standard packages, registry secrets, and private registries | 15 | Yes | | |
| 4.9 | Create and manage snapshots in VKS clusters | 15 | Yes | | |
| 4.10 | Upgrade the Supervisor Service within a given situation | 15 | Yes | | |
| 4.11 | Create storage strategies using dynamic and static persistent volumes with support for expansion | 15 | Yes | | |
| 4.12 | Create workload deployment models, including pods, VMs, ingress controllers, and private registries | 15 | Yes | | |
| 4.13 | Implement backup and restore strategies using Velero with external object storage | 15 | Partly. Needs external object storage for Velero. To check whether the NetApp arrays can provide it. | | |
| 4.14 | Edit YAML code to modify VKS deployment | 15 | Yes | | |
| 5.1 | Diagnose and resolve Supervisor and VKS cluster provisioning, connectivity, or namespace errors | 16 | Yes | | |
| 5.2 | Troubleshoot VM class, cluster plans, content library, storage, and networking errors | 16 | Yes | | |
| 5.3 | Troubleshoot container deployment, registry, and trusted CA errors | 16 | Yes | | |
| 5.4 | Restart or recover failed VKS upgrades | 16 | Partly. Needs an upgrade to fail, or one staged to fail. | | |
| 5.5 | Optimize cluster performance using monitoring and scaling features | 16 | Yes | | |

**Summary of the assessment:** 19 of the 33 objectives look reachable hands-on in the proposed lab, 9 partly, and 5 are concept or design objectives that are mostly study.

# VCAP-VCF Administrator (3V0-11.26)

| | |
|---|---|
| Certification | VMware Certified Advanced Professional - VMware Cloud Foundation Administrator |
| Exam | Advanced VMware Cloud Foundation 9 Administrator (3V0-11.26) |
| Format | 60 items, 135 minutes, passing score 300 (scaled). Item types on the certification page: multiple choice, multiple choice multiple selection, drag and drop, matching, sequencing. Proctored |
| Price | $250 USD |
| Language | English / Japanese (certification page, seen 2026-12-14. Recorded as English on 2026-12-12) |
| Certification page | https://www.broadcom.com/support/education/vmware/certification/vcap-vcf-administrator9 |
| Exam guide | https://docs.broadcom.com/doc/vcap-admin-exam-guide |
| Status | In preparation. Target: on or about January 15, 2027 (Allen, 2026-12-14). Not booked. |

Verified against the Broadcom pages above on 2026-12-12.

## What is tested

| Section | Tested? |
|---|---|
| 1. IT Architectures, Technologies, Standards | No testable objectives |
| 2. VMware Cloud Foundation (VCF) Products and Solutions | No testable objectives |
| 3. Plan and Design | No testable objectives |
| 4. Deploy, Configure, and Operate VMware Cloud Foundation (VCF) | Yes, objectives 4.1 to 4.60 |
| 5. Troubleshoot and Optimize | No testable objectives |

The 60 objectives are listed in the exam guide. Roughly, and this grouping is mine rather than Broadcom's:

| Objectives | Area | Lab chapter (planned) |
|---|---|---|
| 4.1 to 4.9 | vSAN and storage | Chapter 7 |
| 4.10 to 4.18 | vSphere compute, performance and security | Chapter 17 |
| 4.19 to 4.29 | VCF Automation | Chapter 18 |
| 4.30 to 4.34 | Supervisor and VKS | Chapter 13 |
| 4.35 to 4.47 | VCF Operations, fleet management, single sign-on, configuration drift | Chapter 8 |
| 4.48 to 4.60 | NSX | Chapter 12 |

The 60 objective titles are in the table at the end of this file, copied from the exam guide (dated November 2026) on 2026-12-12.

## Recommended training (from the exam guide)

The Advanced Configuration courses for VCF Storage, VCF Automation, VCF Operations, VCF Networking and VCF Compute, plus vSphere Kubernetes Service: Advanced Configuration.

## Objectives, lab coverage and study progress

Titles are as printed in the exam guide. The "Hands-on in the proposed lab?" column is the assistant's assessment against the proposed design in `lab/design.md`, not Broadcom's and not yet reviewed by Allen. "Yes" means the planned build should give hands-on time with it, not that it has been done.

| Objective | Title (from the exam guide) | Chapter | Hands-on in the proposed lab? | Studied | Done in the lab |
|---|---|---|---|---|---|
| 4.1 | Given a scenario, deploy a vSAN Cluster within a VCF Workload Domain | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.2 | Given a scenario, deploy a vSAN Stretched Cluster within a VCF Workload Domain | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.3 | Given a scenario, deploy a VCF Workload Domain cluster with supported (non-vSAN) Storage | 7 | Yes. VMFS over Fibre Channel and NFS v3. | | |
| 4.4 | Given a scenario, configure vSAN Cross-Cluster Capacity Sharing and vSAN Storage Clusters | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.5 | Given a scenario, configure vSAN Encryption | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.6 | Given a scenario, configure vSAN Data Protection | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.7 | Given a scenario, complete Day 2 administration tasks on a vSAN Cluster | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.8 | Given a scenario, complete Day 2 administration tasks on a vSAN Stretched Cluster | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.9 | Given a scenario, create/configure a vSAN Storage policy | 7 | No. The proposed design has no vSAN. Practice in nested vSAN labs in Lab Builder as needed (Allen, 2026-12-17). | | |
| 4.10 | Given a scenario, configure vSphere advanced settings within a VCF Workload Domain | 17 | Yes | | |
| 4.11 | Given a scenario, manage Virtual Machines within a VCF Workload Domain | 17 | Yes | | |
| 4.12 | Given a scenario, configure Advance Network Operations within a VCF Workload Domain | 17 | Yes | | |
| 4.13 | Given a scenario, optimize CPU performance in a VCF Workload Domain | 17 | Yes | | |
| 4.14 | Given a scenario, optimize Memory performance in a VCF Workload Domain | 17 | Yes | | |
| 4.15 | Given a scenario, optimize the performance of vCenter Server | 17 | Yes | | |
| 4.16 | Given a scenario, monitor vSphere components within a VCF Workload Domain | 17 | Yes | | |
| 4.17 | Given a scenario, configure vSphere Security and Access Control in VCF | 17 | Yes | | |
| 4.18 | Given a scenario, configure VM Encryption and vSphere Trusted Environments | 17 | Partly. VM encryption needs a key provider. Trusted environments depend on TPM support in the blades, not checked. | | |
| 4.19 | Given a scenario, configure the Identity Provider for the Provider Management portal | 18 | Yes | | |
| 4.20 | Given a scenario, create and manage Provider Content Libraries within the Provider Management portal | 18 | Yes | | |
| 4.21 | Given a scenario, configure access control settings within the Provider Management Portal | 18 | Yes | | |
| 4.22 | Given a scenario, create a new Organization within the Provider Management portal | 18 | Yes | | |
| 4.23 | Given a scenario, enable and configure the Provider Consumption Organization (PCO) | 18 | Yes | | |
| 4.24 | Given a scenario, configure Identity Providers within a VCF All Apps Organization | 18 | Yes | | |
| 4.25 | Given a scenario, configure Access Control within a VCF All Apps Organization | 18 | Yes | | |
| 4.26 | Given a scenario, create and manage Projects within a VCF All Apps Organization | 18 | Yes | | |
| 4.27 | Given a scenario, create and manage Governance Policies within a VCF All Apps Organization | 18 | Yes | | |
| 4.28 | Given a scenario, create and manage a Namespace Class within a VCF All Apps Organization | 18 | Yes | | |
| 4.29 | Given a scenario, create and manage VPCs and VPC connectivity profiles within a VCF All Apps Organization | 18 | Yes | | |
| 4.30 | Create Supervisor clusters with NSX VPC, NSX Segment, vDS, and Avi load balancer options | 13 | Partly. The plan is NSX networking for the Supervisor. The vDS and Avi options are not in the plan. | | |
| 4.31 | Install, uninstall, and manage Supervisor add-on services (e.g., Harbor, external-dns) | 13 | Yes | | |
| 4.32 | Update VKS clusters through rolling updates and configuration changes | 13 | Yes | | |
| 4.33 | Manage package repositories, standard packages, registry secrets, and private registries | 13 | Yes | | |
| 4.34 | Upgrade the Supervisor Service within a given situation | 13 | Yes | | |
| 4.35 | Given a scenario, complete VCF Operations Day 2 Operational Tasks | 8 | Yes | | |
| 4.36 | Given a scenario, identify the process to reclaim resources | 8 | Yes | | |
| 4.37 | Given a scenario, identify the process to rightsize a workload | 8 | Yes | | |
| 4.38 | Given a scenario, complete Capacity Forecasting using What-If Scenarios | 8 | Yes | | |
| 4.39 | Given a scenario, complete VCF Operations cost management configuration | 8 | Yes | | |
| 4.40 | Given a scenario, create/update and apply a VCF Operations policy | 8 | Yes | | |
| 4.41 | Given a scenario, differentiate between the process for configuring Business Intent and Operational Intent | 8 | Yes | | |
| 4.42 | Given a scenario, create Business Applications | 8 | Yes | | |
| 4.43 | Given a scenario, configure an Alert | 8 | Yes | | |
| 4.44 | Given a scenario, identify the process steps for scaling a VCF Fleet Management - Lifecycle | 8 | Partly. Depends on what there is to scale in a two domain lab. | | |
| 4.45 | Given a scenario, upgrade the components of a VCF Fleet | 8 | Partly. Needs a release newer than 9.1.2 to upgrade to. | | |
| 4.46 | Given a scenario, configure VCF SSO using Identity and Access Management | 8 | Yes | | |
| 4.47 | Given a scenario, monitor VCF configuration using VCF Operations Config Drift | 8 | Yes | | |
| 4.48 | Given a scenario, identify the process steps for deploying VMware NSX Federation in VCF | 12 | No. Federation is not in the plan. The objective asks for the process steps, so study. | | |
| 4.49 | Given a scenario, configure NSX components | 12 | Yes | | |
| 4.50 | Given a scenario, identify the process for deploying an NSX Edge Cluster | 12 | Yes | | |
| 4.51 | Given a scenario, identify the process for creating an NSX Tier-0 gateway | 12 | Yes | | |
| 4.52 | Given a scenario, identify the process for configuring NSX VRF | 12 | Yes | | |
| 4.53 | Given a scenario, identify the process steps to create an NSX Logical Segment | 12 | Yes | | |
| 4.54 | Given a scenario, identify the process for creating an NSX Tier-1 gateway | 12 | Yes | | |
| 4.55 | Given a scenario, deploy and manage Virtual Private Cloud (VPC) | 12 | Yes | | |
| 4.56 | Configure Dynamic Host Control Protocol (DHCP) | 12 | Yes | | |
| 4.57 | Identify the use case for NAT | 12 | Yes | | |
| 4.58 | Given a scenario, configure Projects and Tenancy in NSX | 12 | Yes | | |
| 4.59 | Given a scenario, configure advanced NSX integrations | 12 | Partly. Depends on which integrations the training covers. | | |
| 4.60 | Perform operational tasks in a VMware NSX environment (syslog, backup/restore etc.) | 12 | Yes | | |

**Summary of the assessment:** 46 of the 60 objectives look reachable hands-on in the proposed lab, 5 partly, and 9 not. Eight of those nine are vSAN objectives (4.1, 4.2 and 4.4 to 4.9), to be practiced in nested vSAN labs in Lab Builder and not counted in the 46. The ninth is NSX Federation (4.48).

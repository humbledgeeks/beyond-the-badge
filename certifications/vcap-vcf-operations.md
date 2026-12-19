# VCAP-VCF Operations (3V0-22.25)

| | |
|---|---|
| Certification | VMware Certified Advanced Professional - VMware Cloud Foundation Operations |
| Exam | Advanced VMware Cloud Foundation 9 Operations (3V0-22.25) |
| Format | 60 items, 135 minutes, passing score 300 (scaled) |
| Price | $250 USD |
| Language | English, Japanese |
| Certification page | https://www.broadcom.com/support/education/vmware/certification/Operations9.0 |
| Exam guide | https://docs.broadcom.com/doc/VCAP-Operation-exam-guide |
| Status | Planned. Target: on or about February 15, 2027 (Allen, 2026-12-14). Not booked. |

Verified against the Broadcom pages above on 2026-12-12.

## What is tested

Sections 1, 2, 3 and 5 have no testable objectives. Only Section 4, Deploy, Configure, and Operate VMware Cloud Foundation (VCF), is tested.

## Objectives, lab coverage and study progress

Objective titles and the tasks under them are as printed in the exam guide (dated November 2026), copied on 2026-12-12. The guide's own wording is kept, including where it says "Aria Operations for Logs". The "Hands-on in the proposed lab?" column is the assistant's assessment against the proposed design in `lab/design.md`, not Broadcom's and not yet reviewed by Allen.

| Objective | Title (from the exam guide) | Tasks listed | Chapter | Hands-on in the proposed lab? | Studied | Done in the lab |
|---|---|---|---|---|---|---|
| 4.1 | Complete Day 2 Tasks in VCF Operations | 8 | 8, 9 | Partly. Collectors, Automation Central, access control and integrations: yes. Scaling the deployment is limited by host memory, and scaling the logs and networks components needs them deployed first (decision below). | | |
| 4.2 | Manage VCF Capacity with VCF Operations | 15 | 9 | Yes, with test workloads built for it: idle, powered off and oversized virtual machines, old snapshots, an orphaned disk. To check: how much collected history the recommendations need. | | |
| 4.3 | Forecast VCF Capacity Growth in VCF Operations | 7 | 9 | Partly. Workload and host scenarios: yes. The HCI host, VMware Cloud and public cloud scenarios may only be reachable as far as the wizard goes in this lab. To check. | | |
| 4.4 | Cost Management in VCF Operations | 7 | 9 | Yes | | |
| 4.5 | Managing VCF Operations with VCF Policy | 3 | 9 | Yes | | |
| 4.6 | Workload Optimization in VCF Operations | 7 | 9 | Partly. The intents can be configured. Seeing optimization actually move workloads needs more than one cluster to balance between, and the plan has one workload cluster. | | |
| 4.7 | Monitor Applications with VCF Operations | 8 | 10 | Yes, with a couple of test virtual machines running a simple application. | | |
| 4.8 | Installing Management Packs and creating Custom Management Packs in VCF Operations | 4 | 10 | Yes. The Kubernetes example needs the VKS clusters, so it may be revisited after Chapter 13. | | |
| 4.9 | VCF Operations Troubleshooting Tools and Methodologies | 6 | 10 | Partly. Alerts, notifications and the workbench: yes. An outbound plugin needs something to send to. Log Assist uploads to Broadcom support, so that one is the process steps. | | |
| 4.10 | Creating Custom Dashboards, Views and Reports in VCF Operations | 3 | 10 | Yes | | |
| 4.11 | Creating Super Metrics in VCF Operations | 1 | 10 | Yes | | |
| 4.12 | Log Event Monitoring and Analysis in VCF Operations | 4 | 10 | Depends on a decision: the logs component is not in the proposed design yet. | | |
| 4.13 | Monitoring Networks in VCF Operations for networks | 1 | 10 | Depends on a decision: the networks component is not in the proposed design yet. | | |
| 4.14 | Complete Fleet Management activities in VCF Operations | 5 | 8, 11 | Partly. Certificates, passwords and single sign-on: yes. An upgrade needs a release newer than 9.1.2 to move to. Scaling is the process steps. | | |
| 4.15 | Manage VCF licensing with VCF Operations | 1 | 11 | Yes. License keys never appear in a screenshot or in this repository. | | |
| 4.16 | Monitor Security, Compliance and Configuration in VCF Operations | 3 | 11 | Yes | | |

**Summary of the assessment:** 9 of the 16 objectives look reachable hands-on in the proposed lab (4.2, 4.4, 4.5, 4.7, 4.8, 4.10, 4.11, 4.15, 4.16), 5 partly (4.1, 4.3, 4.6, 4.9, 4.14), and 2 depend on a decision (4.12 and 4.13). The 16 objectives carry 83 tasks between them.

### Decision needed: the logs and networks components

Objectives 4.12 and 4.13, and two of the scaling tasks in 4.1, are about VCF Operations for logs and VCF Operations for networks. Neither is in the proposed design, and the previous build chose the smallest deployment sizes because of host memory. Deploying them, even briefly, gives hands-on time with both objectives. Leaving them out makes both study only. Allen's call, after the 9.1.2 sizing requirements have been checked against the blades.

### Overlap with the Administrator exam

Thirteen Administrator objectives (4.35 to 4.47) repeat tasks from this guide almost word for word, so the VCF Operations work done for the Administrator exam is the first pass at this one.

| Administrator objective | Same task in this guide |
|---|---|
| 4.35 Day 2 operational tasks | 4.1 |
| 4.36 Reclaim resources | 4.2 |
| 4.37 Rightsize a workload | 4.2 |
| 4.38 What-If scenarios | 4.3 |
| 4.39 Cost management configuration | 4.4 |
| 4.40 Create, update and apply a policy | 4.5 |
| 4.41 Business Intent and Operational Intent | 4.6 |
| 4.42 Business Applications | 4.7 |
| 4.43 Configure an Alert | 4.9 |
| 4.44 Scaling fleet management | 4.14 |
| 4.45 Upgrade the components of a fleet | 4.14 |
| 4.46 VCF SSO with Identity and Access Management | 4.14 |
| 4.47 Config Drift | 4.16 |

### Tasks under each objective

Copied from the exam guide. Most begin "Given a scenario," in the guide; that phrase is left off here where it was printed.

**4.1 Complete Day 2 Tasks in VCF Operations**

- [ ] Complete VCF Operations Day 2 Operational Tasks
- [ ] Configure Unified Cloud Proxies or Collector Groups
- [ ] Scale a VCF Operations deployment
- [ ] Scale a VCF Operations for logs deployment
- [ ] Scale a VCF Operations for network deployment
- [ ] Configure a job/task within Automation Central
- [ ] Configure Role-Based Access Control in VCF Operations
- [ ] Configure a new integration within VCF Operations

**4.2 Manage VCF Capacity with VCF Operations**

- [ ] Differentiate between capacity models (allocation vs demand)
- [ ] Identify the process to reclaim resources
- [ ] Configure Resource reclamation settings
- [ ] Reclaim resources from powered off Virtual Machines
- [ ] Reclaim resources from idle Virtual Machines
- [ ] Reclaim resources from Virtual Machine snapshots
- [ ] Reclaim resources from orphaned disks
- [ ] Exclude Virtual Machines from reclamation
- [ ] Identify the process to rightsize a workload
- [ ] Configure VCF Operations Policy settings for rightsizing
- [ ] Identify the process steps to rightsize workloads (Oversized / Undersized)
- [ ] Exclude Virtual Machines from rightsizing
- [ ] Configure advanced capacity management features
- [ ] Identify the process steps to configure the allocation capacity model
- [ ] Identify the process steps to create a custom profile

**4.3 Forecast VCF Capacity Growth in VCF Operations**

- [ ] Complete Capacity Forecasting using What-If Scenarios
- [ ] Complete a What-If scenario to add/remove workloads from within a VCF Private Cloud
- [ ] Complete a What-If scenario to add/remove hosts from within a VCF Private Cloud
- [ ] Complete a What-If scenario to add/remove HCI hosts from within a VCF Private Cloud
- [ ] Complete a What-If scenario to migrate workloads to/from a VMware Cloud
- [ ] Complete a What-If scenario to migrate workloads to/from a Public Cloud
- [ ] Commit multiple What-If scenarios

**4.4 Cost Management in VCF Operations**

- [ ] Complete VCF Operations cost management configuration
- [ ] Change the currency settings with VCF Operations
- [ ] Differentiate between Provider/Consumer and Cost vs Price
- [ ] Update cost drivers
- [ ] Create/update a Pricing / Rate card
- [ ] Configure Chargeback
- [ ] Configuring Billing for resources

**4.5 Managing VCF Operations with VCF Policy**

- [ ] Create/update and apply a VCF Operations policy
- [ ] Identify the policy hierarchy within VCF Operations
- [ ] Assign a policy to a specific inventory object

**4.6 Workload Optimization in VCF Operations**

- [ ] Differentiate between Business Intent and Operational Intent
- [ ] Differentiate between host and cluster-based business intent
- [ ] Differentiate between the different Operational Intent modes: Moderate, Consolidate and Balanced
- [ ] Identify the purpose of Buffer in Operational Intent
- [ ] Identify the benefit of Advanced Workload Placement when used with VCF Automation
- [ ] Identify the process or stages for configuring Operational Intent
- [ ] Identify the process or stages for configuring Business Intent

**4.7 Monitor Applications with VCF Operations**

- [ ] Create a Custom Group
- [ ] Differentiate between Service Discovery, Managed Telegraf and Opensource Telegraf
- [ ] Configure Service Discovery to monitor services
- [ ] Monitor applications and workloads using VCF Operation Application Monitoring
- [ ] Deploy the Managed Telegraf Agent
- [ ] Configure the Managed Telegraf agent to monitor operating system metrics
- [ ] Configure the Managed Telegraf agent to monitor application metrics
- [ ] Create Business Applications

**4.8 Installing Management Packs and creating Custom Management Packs in VCF Operations**

- [ ] Monitor additional solutions using Management Packs (such as Kubernetes)
- [ ] Install a Management Pack
- [ ] Configure a Management Pack
- [ ] Identify the process steps to create an additional Management Pack with the Management Pack Builder

**4.9 VCF Operations Troubleshooting Tools and Methodologies**

- [ ] Configure an Alert
- [ ] Configure an outbound plugin
- [ ] Configure a notification
- [ ] Create a Custom Alert
- [ ] Troubleshoot an issue using the troubleshooting workbench
- [ ] Upload a VCF log bundle with Log Assist

**4.10 Creating Custom Dashboards, Views and Reports in VCF Operations**

- [ ] Create or modify a custom dashboard
- [ ] Create a custom view
- [ ] Create a custom report

**4.11 Creating Super Metrics in VCF Operations**

- [ ] Create/update a super metric

**4.12 Log Event Monitoring and Analysis in VCF Operations**

- [ ] Configure Aria Operations for Logs for event monitoring
- [ ] Create an log event alert query in VCF Operations for logs
- [ ] Manage dashboards in VCF Operations for logs
- [ ] Manage content packs in VCF Operations for logs

**4.13 Monitoring Networks in VCF Operations for networks**

- [ ] Monitor VCF networks with VCF Operations for Networks

**4.14 Complete Fleet Management activities in VCF Operations**

- [ ] Identify the process steps for scaling a VCF Fleet Management - Lifecycle
- [ ] Upgrade the components of a VCF Fleet
- [ ] Manage SSL Certificates using Certificate Management
- [ ] Manage passwords using Password Management
- [ ] Configure VCF SSO using Identity and Access Management

**4.15 Manage VCF licensing with VCF Operations**

- [ ] Manage VCF licenses using License Management

**4.16 Monitor Security, Compliance and Configuration in VCF Operations**

- [ ] Monitor VCF Compliance using Compliance Benchmarks
- [ ] Monitor VCF configuration using VCF Operations Config Drift
- [ ] Monitor user logons with Audit Users

## Recommended training (from the exam guide)

VMware Cloud Foundation Operations: Advanced Design, Advanced Configuration, Advanced Troubleshooting.

The guide describes the minimally qualified candidate as having 6 to 12 months of hands-on VCF experience.

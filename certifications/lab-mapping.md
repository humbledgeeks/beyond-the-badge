# Certification to lab mapping

Draft, 2026-12-12. This matrix lines up the official exam objectives with the planned VCF 9.1.2 deployment, one lab activity at a time. The aim is that every major lab activity feeds exam preparation, a blog chapter and a study group week.

How it was built and what it is not:

- Objective numbers come from the three official exam guides (each dated November 2026). The titles are in [vcap-vcf-administrator.md](vcap-vcf-administrator.md), [vcap-vcf-operations.md](vcap-vcf-operations.md) and [vcap-vcf-vks.md](vcap-vcf-vks.md).
- Every objective in all three guides is assigned to exactly one activity: 60 Administrator, 16 Operations, 33 VKS. The script that builds this file checks that.
- Which activity an objective belongs to is the assistant's grouping, not Broadcom's. Whether it is reachable hands-on is assessed in the per-exam files against the proposed design in [lab/design.md](../lab/design.md), which is itself not built or validated.
- The exercises are proposals. None has been done.
- Course names are the ones the exam guides recommend. Which course module covers which objective is in [training.md](training.md).
- Version: the exams are written against VCF 9.0 and the lab will run 9.1.2. Differences are recorded in [roadmap.md](roadmap.md) as chapters run into them. None is recorded yet.

## The matrix

| # | Lab activity | Chapter | Administrator (3V0-11.26) | Operations (3V0-22.25) | VKS (3V0-24.25) |
|---|---|---|---|---|---|
| 1 | Management domain deployment | 5 | None | None | None |
| 2 | VI workload domain deployment | 6 | 4.3 | None | None |
| 3 | Storage | 7 | 4.1, 4.2, 4.4 to 4.9 | None | None |
| 4 | vSphere compute, performance and security | 17 | 4.10 to 4.18 | None | None |
| 5 | NSX deployment and configuration | 12 | 4.48, 4.49, 4.53, 4.56 to 4.60 | None | None |
| 6 | NSX Edge deployment | 12 | 4.50 | None | None |
| 7 | Tier-0 and Tier-1 gateways | 12 | 4.51, 4.52, 4.54, 4.55 | None | None |
| 8 | VCF Operations deployment and configuration | 8 and 9 | 4.35, 4.40 | 4.1, 4.5, 4.8 | None |
| 9 | Monitoring, alerting and troubleshooting | 10 | 4.42, 4.43 | 4.7, 4.9 to 4.13 | None |
| 10 | Capacity and performance management | 9 | 4.36 to 4.39, 4.41 | 4.2 to 4.4, 4.6 | None |
| 11 | VCF Automation | 18 | 4.19 to 4.29 | None | None |
| 12 | Identity Broker and Active Directory integration | 8 | 4.46 | None | 2.4 |
| 13 | Supervisor deployment | 13, 14 and 15 | 4.30, 4.31, 4.34 | None | 1.3, 2.1, 2.2, 3.1, 3.4, 4.1 to 4.4, 4.10 |
| 14 | VKS cluster deployment | 13 and 15 | 4.32, 4.33 | None | 1.1, 1.2, 2.5, 4.5 to 4.9, 4.12, 4.14 |
| 15 | Kubernetes networking and storage | 14 and 15 | None | None | 2.3, 2.6, 3.2, 3.3, 3.5, 4.11, 4.13 |
| 16 | Lifecycle management | 8 and 11 | 4.44, 4.45, 4.47 | 4.14 to 4.16 | None |
| 17 | Failure scenarios and troubleshooting | 16, and every chapter that breaks something | None | None | 5.1 to 5.5 |

Activities 3 and 4 were added to Allen's list so that the storage and vSphere objectives have a home.

## Where the three exams overlap

Found by comparing the objective titles in the guides.

- Administrator 4.35 to 4.47 repeat tasks from the Operations guide (table in [vcap-vcf-operations.md](vcap-vcf-operations.md)).
- Administrator 4.30, 4.31, 4.32, 4.33 and 4.34 carry the same titles as VKS 4.1, 4.4, 4.6, 4.8 and 4.10.
- So the Administrator exam, taken first, is also the first pass at the other two.

## Activity by activity

### 1. Management domain deployment

Chapter: 5. Objectives: Administrator none; Operations none; VKS none.

No objective in the three guides names the management domain deployment. It is the base every other objective stands on.

Recommended training: Not identified. To confirm from the course outlines.

Hands-on exercises (proposed):

- Validate the prerequisites before the installer does: DNS forward and reverse, NTP, host certificates, MTU end to end.
- Deploy the management domain and record every input and every validation warning.
- Take a configuration backup straight after deployment and confirm where it landed.

Additional study, where the lab does not reach:

- Deployment models and sizing in the VCF 9.1.2 documentation, checked against the blades.

Blog:

- Chapter 5: the deployment itself, including the CPU support warning and the sizing choices.
- Bonus post if the validation step throws something worth a story.

### 2. VI workload domain deployment

Chapter: 6. Objectives: Administrator 4.3; Operations none; VKS none.

Recommended training: VCF Compute: Advanced Configuration; VCF Storage: Advanced Configuration

Hands-on exercises (proposed):

- Commission the hosts and create the workload domain on VMFS over Fibre Channel.
- Add NFS v3 as supplemental storage.
- Remove a host from the cluster and add it back.

Additional study, where the lab does not reach:

- What changes when the principal storage is vSAN instead (Administrator 4.1 and 4.2).

Blog:

- Chapter 6: the workload domain, and why the two domains are separate.

### 3. Storage

Chapter: 7. Objectives: Administrator 4.1, 4.2, 4.4 to 4.9; Operations none; VKS none.

Not on Allen's list of activities, added so that every objective has a home. Eight Administrator objectives are vSAN. The dedicated VCF environment uses NetApp storage over Fibre Channel and NFS, so hands-on vSAN practice happens in nested vSAN labs in Allen's separate Lab Builder environment (Allen, 2026-12-17).

Recommended training: VCF Storage: Advanced Configuration

Hands-on exercises (proposed):

- Storage policies on the datastores the lab does have.
- In a nested vSAN lab in Lab Builder, outside the dedicated VCF environment: deploy a cluster, apply a policy, turn on encryption, walk the Day 2 tasks.

Additional study, where the lab does not reach:

- The eight vSAN objectives are not covered by the dedicated VCF environment. Study them alongside the nested labs. Allen already holds VCAP-VCF Storage.

Blog:

- Chapter 7: what the lab uses for storage, and what the exam guide expects instead.

### 4. vSphere compute, performance and security

Chapter: 17. Objectives: Administrator 4.10 to 4.18; Operations none; VKS none.

Not on Allen's list of activities, added so that every objective has a home.

Recommended training: VCF Compute: Advanced Configuration

Hands-on exercises (proposed):

- Advanced host and cluster settings, then confirm the effect.
- Create CPU and memory contention on purpose and read it in the performance charts.
- Roles, permissions and a key provider for virtual machine encryption.

Additional study, where the lab does not reach:

- vSphere Trusted Environments (4.18): depends on TPM support in the blades, not checked.

Blog:

- Chapter 17: performance and security in the workload domain.

### 5. NSX deployment and configuration

Chapter: 12. Objectives: Administrator 4.48, 4.49, 4.53, 4.56 to 4.60; Operations none; VKS none.

Recommended training: VCF Networking: Advanced Configuration

Hands-on exercises (proposed):

- Segments, DHCP and NAT for a test workload.
- A project with its own tenancy.
- Syslog, a backup, and a restore of that backup.

Additional study, where the lab does not reach:

- NSX Federation (4.48): process steps only, not in the lab.
- Advanced integrations (4.59): depends on which ones the course covers.

Blog:

- Chapter 12: one NSX instance per domain, and what that changes from last time.

### 6. NSX Edge deployment

Chapter: 12. Objectives: Administrator 4.50; Operations none; VKS none.

Recommended training: VCF Networking: Advanced Configuration

Hands-on exercises (proposed):

- Deploy the two node Edge cluster in the workload domain.
- Fail one Edge node and watch what happens to the traffic.

Additional study, where the lab does not reach:

- Edge sizing against the host memory. Open in the design.

Blog:

- Chapter 12, with the lesson from the previous build's unused edge overlay VLAN.

### 7. Tier-0 and Tier-1 gateways

Chapter: 12. Objectives: Administrator 4.51, 4.52, 4.54, 4.55; Operations none; VKS none.

Recommended training: VCF Networking: Advanced Configuration

Hands-on exercises (proposed):

- Tier-0 with the upstream routing that the Meraki check allows (BGP is open).
- A Tier-1 and a VRF.
- A Virtual Private Cloud with a connectivity profile.

Additional study, where the lab does not reach:

- BGP, if the Meraki infrastructure cannot do it. Then it is documentation and Hands-on Labs.

Blog:

- Chapter 12, or a bonus post on the BGP question, whichever way it goes.

### 8. VCF Operations deployment and configuration

Chapter: 8 and 9. Objectives: Administrator 4.35, 4.40; Operations 4.1, 4.5, 4.8; VKS none.

Recommended training: VCF Operations: Advanced Configuration

Hands-on exercises (proposed):

- Collectors and collector groups, role-based access, a new integration.
- A policy applied to one cluster only.
- Install and configure a management pack.

Additional study, where the lab does not reach:

- Scaling the deployment (Operations 4.1): limited by host memory, so mostly process steps.

Blog:

- Chapter 8 for the Administrator pass, Chapter 9 for the deeper Operations pass.

### 9. Monitoring, alerting and troubleshooting

Chapter: 10. Objectives: Administrator 4.42, 4.43; Operations 4.7, 4.9 to 4.13; VKS none.

Recommended training: VCF Operations: Advanced Configuration; VCF Operations: Advanced Troubleshooting

Hands-on exercises (proposed):

- A custom alert with a notification, tested by breaking the thing it watches.
- One dashboard, one view, one report and one super metric, each answering a real question about the lab.
- Telegraf agent and service discovery on a test application.
- The troubleshooting workbench on a problem created on purpose.

Additional study, where the lab does not reach:

- Logs and networks components (Operations 4.12, 4.13): a decision, see the Operations file.

Blog:

- Chapter 10. A good candidate for a troubleshooting story.

### 10. Capacity and performance management

Chapter: 9. Objectives: Administrator 4.36 to 4.39, 4.41; Operations 4.2 to 4.4, 4.6; VKS none.

Recommended training: VCF Operations: Advanced Configuration; VCF Operations: Advanced Design

Hands-on exercises (proposed):

- Build idle, powered off and oversized virtual machines, then reclaim and rightsize them.
- What-If scenarios for adding workloads and hosts.
- Cost drivers, a rate card and chargeback for one project.

Additional study, where the lab does not reach:

- Workload optimization across clusters (Operations 4.6): one workload cluster in the plan.
- What-If scenarios for HCI hosts and public cloud (Operations 4.3).

Blog:

- Chapter 9.

### 11. VCF Automation

Chapter: 18. Objectives: Administrator 4.19 to 4.29; Operations none; VKS none.

Recommended training: VCF Automation: Advanced Configuration

Hands-on exercises (proposed):

- Provider portal: identity provider, content library, access control, a new organization.
- All Apps organization: a project, a governance policy, a namespace class, a VPC with a connectivity profile.
- Request a workload as a tenant user and follow it through.

Additional study, where the lab does not reach:

- Advanced workload placement with VCF Operations (Operations 4.6 names the benefit).

Blog:

- Chapter 18.

### 12. Identity Broker and Active Directory integration

Chapter: 8. Objectives: Administrator 4.46; Operations none; VKS 2.4.

Identity also appears inside other activities: Administrator 4.17, 4.19 and 4.24, Operations 4.1 and 4.14.

Recommended training: VCF Operations: Advanced Configuration

Hands-on exercises (proposed):

- Connect VCF single sign-on to Active Directory on the two domain controllers.
- Map directory groups to roles and log in as each one.
- Take one domain controller offline and see what still works.

Additional study, where the lab does not reach:

- Identity options the lab does not use.

Blog:

- Chapter 8. Identity was listed in Chapter 1 as its own topic.

### 13. Supervisor deployment

Chapter: 13, 14 and 15. Objectives: Administrator 4.30, 4.31, 4.34; Operations none; VKS 1.3, 2.1, 2.2, 3.1, 3.4, 4.1 to 4.4, 4.10.

Recommended training: vSphere Kubernetes Service: Advanced Configuration; VKS Advanced Design

Hands-on exercises (proposed):

- Enable the Supervisor with NSX networking, and write down each stage of the process.
- Install and remove a Supervisor service such as Harbor.
- A namespace, a Supervisor pod and a virtual machine through VM Service.
- Upgrade a Supervisor service.

Additional study, where the lab does not reach:

- The vDS and Avi options (Administrator 4.30, VKS 4.1) and zones (VKS 4.2): not in the plan.

Blog:

- Chapter 13 for the first look, Chapters 14 and 15 for design and operation.
- The previous build's Supervisor story is already published, so this one can compare.

### 14. VKS cluster deployment

Chapter: 13 and 15. Objectives: Administrator 4.32, 4.33; Operations none; VKS 1.1, 1.2, 2.5, 4.5 to 4.9, 4.12, 4.14.

Recommended training: vSphere Kubernetes Service: Advanced Configuration

Hands-on exercises (proposed):

- Provision, scale and delete a cluster with kubectl and the VCF CLI.
- A rolling update, an autoscaler and a snapshot.
- Package repository, a standard package, a registry secret and a private registry.
- Change a deployment by editing its YAML.

Additional study, where the lab does not reach:

- Air-gapped content libraries (VKS 2.5), Helm and service mesh basics (VKS 1.2).

Blog:

- Chapters 13 and 15.

### 15. Kubernetes networking and storage

Chapter: 14 and 15. Objectives: Administrator none; Operations none; VKS 2.3, 2.6, 3.2, 3.3, 3.5, 4.11, 4.13.

Recommended training: VKS Advanced Design; vSphere Kubernetes Service: Advanced Configuration

Hands-on exercises (proposed):

- Dynamic and static persistent volumes, then expand one.
- Ingress and egress for a namespace, and a TLS certificate on a workload.
- Velero backup and restore, if the object storage question is answered.

Additional study, where the lab does not reach:

- Service mesh (VKS 3.5): an extra install, not in the plan.
- Persistent volumes across zones (VKS 2.3).
- External object storage for Velero (VKS 4.13): to check whether the NetApp arrays can provide it.

Blog:

- Chapters 14 and 15.

### 16. Lifecycle management

Chapter: 8 and 11. Objectives: Administrator 4.44, 4.45, 4.47; Operations 4.14 to 4.16; VKS none.

Recommended training: VCF Operations: Advanced Configuration

Hands-on exercises (proposed):

- Certificate and password management from fleet management.
- A compliance benchmark and a configuration drift check, then cause some drift.
- An upgrade, if a release newer than 9.1.2 exists by then.

Additional study, where the lab does not reach:

- Upgrade and scaling process steps, if there is nothing to upgrade to.

Blog:

- Chapter 8 and Chapter 11.

### 17. Failure scenarios and troubleshooting

Chapter: 16, and every chapter that breaks something. Objectives: Administrator none; Operations none; VKS 5.1 to 5.5.

Only the VKS guide tests a troubleshooting section. Failure tests still belong in every build chapter, because Allen wants to test failure scenarios this time and because they make the best articles.

Recommended training: VKS Advanced Troubleshooting; VCF Operations: Advanced Troubleshooting

Hands-on exercises (proposed):

- Break provisioning, a content library, a registry trust and a storage class on purpose, and fix each.
- Stage a failed VKS upgrade and recover it.
- One planned failure per build chapter: a fabric interconnect, a switch, an Edge node, a storage path.

Additional study, where the lab does not reach:

- Whatever cannot safely be broken in the lab.

Blog:

- Chapter 16, the open slot in Chapter 19, and bonus posts.

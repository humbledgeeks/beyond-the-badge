# Chapter 10 working notes

Not published. This file is in a public repository, so no passwords, keys or customer details here either.

Status 2026-12-26: plan for Chapters 10 to 12 approved by Allen. Runbook and steps written (`lab/_private/chapter-10-supervisor-vks-runbook.md`, `chapter-10-steps.md`). Lab build not started. `post.md` is an outline only.

Status 2026-12-27: lab build complete. `post.md` is the full first draft (44 images, 5 diagrams), preview PDF sent to Allen. Certification Corner claims Administrator 4.30 only (4.32, cluster updates, was not done in this chapter).

Final pass 2026-12-27 (Allen's handoff): hero and storage illustration added, v1beta2 API reference linked, HA scope and address counts clarified, Chapter 9 permalink, meta description. Target publication Tue Dec 29, 2026.

## Decisions (Allen, 2026-12-26)

- VCF Networking with VPC, reusing the Chapter 9 transit gateway, connectivity profile and IP blocks. No new VLANs.
- Supervisor control plane: three Small nodes. First cluster `hg-vks-cl01`: three control plane nodes, three workers.
- Storage: one tag-based policy over the two NFS datastores.
- Kubernetes release: one minor below the newest in the content library, so a cluster upgrade stays available as a later exercise.
- Namespace `hg-vks-lab`. No application workloads in this chapter beyond the smoke test.

## SEO

- SEO title: Deploy vSphere Supervisor and VKS on VCF 9.1.2
- Focus keyword: VCF 9.1.2 Supervisor and VKS deployment
- Slug: vcf-9-1-2-supervisor-vks-deployment
- Meta description: the front matter description
- Supporting terms, used naturally: vSphere Kubernetes Service, vSphere Namespace, VKS cluster YAML, Cluster API, VPC networking, storage policy, VCF CLI
- FAQ candidates: Supervisor versus VKS cluster? One or three control plane nodes? Is NFS supported for VKS? Do I need Avi? Which CLI replaces kubectl vsphere login?
- No SEO plugin on the site yet (open decision from Chapter 9)

## Lab notes and ground truth

Filled in during the build, from Allen's screenshots and command output only.

2026-12-26, storage and library (from screenshots):
- Tag category `hg-k8s-storage` (one tag per object, datastores only), tag `nfs-a300`, assigned to `nfs_ds01` and `nfs_ds02`.
- VM storage policy `hg-nfs-a300`: tag based placement only, "Use storage tagged with" `nfs-a300`. Compatible storage: exactly the two NFS 3 datastores. The 9.1 wizard has a "K8s Compliant Name" field (left empty, the name already complies) and an "Enable Zonal topology for Supervisor" option (off, one zone).
- vc02 had no content library. Created `hg-vks-releases`, subscribed to `https://wp-content.broadcom.com/v2/latest/lib.json`, download when needed, on `nfs_ds01`. Synced 183 items, 0 B stored (metadata only).

## Certification objectives this chapter covers

From `certifications/vcap-vcf-vks.md` (3V0-24.25) and the Administrator guide. Final wording is settled after the build, and only for what was done.

| Exam | Objective | Hands-on in the lab? | 9.0 against 9.1.2 |
|---|---|---|---|
| VKS | 1.3 Reference architecture (NSX, VDS, zones) | Design discussion, one zone built | 9.1 adds VPC as the recommended stack |
| VKS | 2.1, 3.4, 4.1 Supervisor capabilities and enabling it | Yes, with VPC. VDS, NSX segment and Avi are discussed only | Menu is Kubernetes Infrastructure in 9.1 |
| VKS | 2.2 Supervisor networking with VPCs | Yes | |
| VKS | 2.3 Storage policies and persistent volume integration | Yes, one zone | |
| VKS | 2.4 Identity and access | Namespace permissions and VCF CLI login. External providers: study | `kubectl vsphere login` is deprecated in 9.x |
| VKS | 2.5 Kubernetes releases and content libraries | Subscribed library. Air-gapped: study | |
| VKS | 3.1 to 3.3 Load balancer and namespace network options | Design discussion | |
| VKS | 4.2 vSphere Namespaces | Yes | |
| VKS | 4.5, 4.14 Provision a cluster with kubectl, edit YAML | Yes | `Cluster` v1beta2; `TanzuKubernetesCluster` is not supported for new clusters on VKS 3.7 |
| VKS | 5.1 Provisioning and connectivity errors | Validation checks | |
| Admin | 4.30 | Yes, with VPC | |

## Diagrams

| File | Shows | Status |
|---|---|---|
| images/btb-ch10-diagram-01-supervisor-vs-vks.png | Supervisor versus VKS cluster | After the build |
| images/btb-ch10-diagram-02-control-plane-and-clusters.png | Supervisor control plane and workload cluster relationship | After the build |
| images/btb-ch10-diagram-03-namespace.png | Namespace: permissions, VM classes, storage policy to StorageClass | After the build |
| images/btb-ch10-diagram-04-vks-networking.png | VKS networking on the Chapter 9 NSX and VPC design | After the build |
| images/btb-ch10-diagram-05-build-order.png | The build in order, with the reason for each step | After the build |

## Screenshots to capture

In the order Allen reaches each screen. R = required, O = optional. Save to `_inbox/` with any name. Redact before use: the signed-in email, any token or password, Meraki serials. Console output can be pasted as text instead of a screenshot.

| ID | Section | Where | What to capture | Why it matters | Expected | R/O | New name in `images/` | Caption |
|---|---|---|---|---|---|---|---|---|
| 10-01 | Prerequisites | NSX > System > Fabric > Nodes > Edges | The Edge cluster with both nodes | The Supervisor consumes this cluster | Both Up, tunnels up | R | btb-ch10-01-nsx-edges-baseline | The network the Supervisor will consume |
| 10-02 | Storage | vc02 > a datastore > Summary > Tags | The tag on an NFS datastore | Shows how a non-vSAN datastore joins a policy | Tag listed | R | btb-ch10-02-datastore-tag | Tagging the NFS datastores |
| 10-03 | Storage | Policies and Profiles > VM Storage Policies > the policy > Storage Compatibility | Compatible datastores | Proves the policy matches both datastores | Both NFS datastores compatible | R | btb-ch10-03-storage-policy | One policy, two NFS datastores |
| 10-04 | Content library | vc02 > Content Libraries | The Kubernetes release library and its items | Node images come from here | Library present, releases listed | R | btb-ch10-04-content-library | Where the node images come from |
| 10-05 | Activation | Wizard, vCenter Server and Network | Network stack choice | The first design decision | VCF Networking with VPC selected | R | btb-ch10-05-network-stack | Choosing VPC networking |
| 10-06 | Activation | Wizard, Supervisor location | Name, HA toggle, cluster | One cluster is one zone | Cluster deployment, HA on | R | btb-ch10-06-supervisor-location | One cluster, one zone, an HA control plane |
| 10-07 | Activation | Wizard, Storage | The three policy selections | Where control plane disks live | The policy on all three | R | btb-ch10-07-supervisor-storage | Storage for the control plane |
| 10-08 | Activation | Wizard, Management Network | Static addressing, DNS, NTP | These cannot be changed later | Five addresses, lab DNS and NTP | R | btb-ch10-08-management-network | Five addresses, and why |
| 10-09 | Activation | Wizard, Workload Network | Project, profile, blocks, CIDRs, DNS | Shows the Chapter 9 objects being reused | Existing profile and blocks selected | R | btb-ch10-09-workload-network | Reusing the Chapter 9 address blocks |
| 10-10 | Activation | Wizard, Advanced Settings and Review | Size, API DNS name, summary | Last place to catch a wrong value | Small, the API name | R | btb-ch10-10-review | The review page |
| 10-11 | Activation | Kubernetes Infrastructure > Supervisors | The Supervisor row when done | The result | Config Status Running | R | btb-ch10-11-supervisor-running | The Supervisor, running |
| 10-12 | Architecture | vc02 > Hosts and Clusters | The three control plane VMs and their hosts | Shows the HA control plane | Three VMs | R | btb-ch10-12-control-plane-vms | Three control plane VMs |
| 10-13 | NSX | NSX > VPCs > Virtual Private Clouds | The VPCs the Supervisor created | What it built on top of Chapter 9 | New system VPCs, Success | R | btb-ch10-13-nsx-supervisor-vpcs | What the Supervisor built in NSX |
| 10-14 | Namespace | New Namespace dialog | Name and network choice | Namespace to VPC mapping | Name, create a VPC | R | btb-ch10-14-new-namespace | Creating the namespace |
| 10-15 | Namespace | Namespace > Summary | Permissions, storage and capacity tiles | The namespace as configured | Group, policy, limit shown | R | btb-ch10-15-namespace-summary | The namespace, configured |
| 10-16 | Namespace | Namespace > VM Service > VM Classes | Bound classes | Classes must be bound before use | Three classes | R | btb-ch10-16-vm-classes | VM classes for cluster nodes |
| 10-17 | CLI | Terminal | `vcf context` login and `kubectl get nodes` on the Supervisor | Shows the current login method | Three nodes Ready | R | btb-ch10-17-vcf-cli-login | Logging in with the VCF CLI |
| 10-18 | Cluster | Terminal | `kubectl get cluster,machine` | Cluster lifecycle from the Supervisor | Available, six machines Running | R | btb-ch10-18-cluster-available | The cluster, provisioned |
| 10-19 | Cluster | vc02 > Hosts and Clusters | Node VMs under the namespace | Nodes are ordinary VMs | Six VMs | R | btb-ch10-19-node-vms | Kubernetes nodes as VMs |
| 10-20 | Validation | Terminal | `kubectl get nodes -o wide` on the cluster | Node readiness and version | Six Ready | R | btb-ch10-20-nodes-ready | Nodes ready |
| 10-21 | Validation | Terminal | `kubectl get pods -A` on the cluster | System pod health | All Running or Completed | R | btb-ch10-21-system-pods | System pods |
| 10-22 | Validation | Terminal | `kubectl get storageclass` and the smoke test PVC | Storage policy to StorageClass | Two classes, PVC Bound | R | btb-ch10-22-storageclass | Storage classes from the vSphere policy |
| 10-23 | Validation | vc02 > cluster > Monitor > Cloud Native Storage > Container Volumes | The smoke test volume | The volume seen from vCenter | Volume listed, compliant | R | btb-ch10-23-cns-volume | The volume in vCenter |
| 10-24 | Validation | Terminal and hg-vlan18-01 | Service external address, and curl from the lab | Load balancer and inbound path | Address from the external block answers | R | btb-ch10-24-loadbalancer-test | A LoadBalancer address, reached from the lab |
| 10-25 | NSX | NSX > VPCs > the namespace VPC | The Service's load balancer object | Ties the Service to NSX | Virtual server present | O | btb-ch10-25-nsx-lb | The Service in NSX |
| 10-26 | Services | Kubernetes Infrastructure > Services | The Kubernetes Service version | Which VKS version is running | 3.7.x | O | btb-ch10-26-vks-service-version | The VKS version |

## Sources checked

Verified 2026-12-26 unless noted. Broadcom KB articles could not be opened without sign-in and are not cited until Allen confirms them.

| Claim in the article | Source |
|---|---|
| VPC is the recommended network stack for VKS | https://blogs.vmware.com/cloud-foundation/2026/11/17/virtual-private-clouds-in-vmware-vsphere-kubernetes-service-the-recommended-network-stack/ |
| Supervisor with VPC: overview and what is created | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds.html |
| Requirements (Edge size, MTU, blocks, defaults) | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds/nsx-vpc-workflow-for-supervisor/requirements-for-supervisor-deployment-with-nsx-vpc.html |
| Activation wizard pages | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/supervisor-networking-with-virtual-private-clouds/deploy-a-supervisor-with-nsx-vpc.html |
| Supervisor architecture, control plane count, zones | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/vsphere-supervisor-concepts/supervisor-architecture-and-components/supervisor-architecture.html |
| Supervisor 9.1.2 embeds VKS 3.7.1; known issues | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/release-notes/vmware-vsphere-supervisor-release-notes.html |
| VKS 3.7: ClusterClass, supported releases, TanzuKubernetesCluster status | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/release-notes/vks-release-notes/vmware-tanzu-kubernetes-grid-service-37-release-notes.html |
| Storage policy to StorageClass, datastore types | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/create-a-vsphere-storage-policy-for-tkg-service-clusters.html |
| Content libraries and Kubernetes releases | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/administering-kubernetes-releases-for-tkg-service-clusters/using-kubernetes-releases-with-tkg-service-clusters.html |
| Subscribed content library URL forms | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/administering-kubernetes-releases-for-tkg-service-clusters/create-a-subscribed-content-library.html |
| Cluster provisioning and the default cluster example | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-consumption/latest/managing-vsphere-kuberenetes-service-clusters-and-workloads/about-tkg-cluster-provisioning/using-the-cluster-v1beta1-api/using-the-versioned-clusterclass/v1beta1-example-default-cluster.html |
| Cluster variables (vmClass, storageClass, volumes) | https://developer.broadcom.com/xapis/vmware-vsphere-kubernetes-service/3.7.0/variable-docs.html |
| VM classes | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/configuring-vsphere-namespaces-for-hosting-tkg-service-clusters/using-vm-classes-with-tkg-service-clusters.html |
| Namespace on a Supervisor with VPC | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/configuring-and-managing-vsphere-namespaces/managing-vsphere-namespaces-on-a-supervisor-with-nsx-vpc/create-and-configure-a-vsphere-namespace-on-a-supervisor-with-vpc.html |
| Namespace permissions and roles | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-1/managing-vsphere-kubernetes-service/configuring-vsphere-namespaces-for-hosting-tkg-service-clusters/configure-vsphere-namespace-persmissions-for-vcenter-sso-users-and-groups.html |
| VCF CLI download and Supervisor login | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/connect-to-the-supervisor-cluster-as-a-vcenter-single-sign-on-user.html |
| VCF CLI login to a VKS cluster | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/connect-to-a-tkg-service-cluster-as-a-vcenter-single-sign-on-user-with-kubectl/log-in-using-credentials.html |
| VCF CLI download | https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/vsphere-supervisor-installation-and-configuration/connecting-to-vsphere-with-tanzu-clusters/download-and-install-the-kubernetes-cli-tools-for-vsphere.html |
| VKS architecture questions answered | https://blogs.vmware.com/cloud-foundation/2026/06/09/architecting-vmware-vsphere-kubernetes-service-on-vcf-top-webinar-and-field-questions-answered/ |
| Operationalizing the control plane | https://blogs.vmware.com/cloud-foundation/2026/08/13/operationalizing-vmware-cloud-foundation-control-plane-for-kubernetes-workloads/ |
| VKS 3.6 deep dive | https://blogs.vmware.com/cloud-foundation/2026/11/23/escaping-the-silos-a-deep-dive-into-vsphere-kubernetes-service-3-6-and-the-hands-on-lab-you-need-to-take/ |

## As-built deviations from the plan

- Namespace `hg-vks-lab` has **no storage limit** on `hg-nfs-a300` (Allen, 2026-12-27). Do not write that a 500 GB limit was set.

## Article must explain: "Asking the Supervisor what it offers" (runbook step 6.5)

Allen, 2026-12-27: "please remember to add explanation what we just did for step 6.5". Write this as its own short section before the cluster YAML, with the why.

What we did: before writing a single line of cluster YAML, we switched to the namespace context (`vcf context use hg-sup01:hg-vks-lab`) and asked the Supervisor four questions. Each answer fills one field in the cluster file, so nothing in the file is guessed.

| Command | What it answers | Field it fills | As-built answer |
|---|---|---|---|
| `kubectl get kr` | Which Kubernetes releases can this Supervisor build, and which are usable (READY and COMPATIBLE both True) | `topology.version` (use the NAME column) | 1.33 to 1.36 usable; 1.25 to 1.32 and 1.37 listed but not compatible. Chose `v1.35.11---vmware.7-vkr.1` |
| `kubectl get clusterclass -A` | Which cluster templates (ClusterClasses) ship with this VKS version | `topology.classRef` | `builtin-generic-v3.7.0` in `vmware-system-vks-public` (v3.1.0 to v3.7.0 present) |
| `kubectl get virtualmachineclass` | Which VM sizes the namespace is allowed to use | `vmClass` variables | best-effort-medium (2 CPU, 8Gi), best-effort-large (4, 16Gi), guaranteed-medium (2, 8Gi) |
| `kubectl get storageclass` | Which storage the namespace offers | `storageClass` variable | `hg-nfs-a300` and `hg-nfs-a300-latebinding`, both from the one vSphere storage policy |

Points to make:
- The list of releases comes from the content library (`hg-vks-releases`); the VM classes and storage classes come from what was assigned to the namespace in vCenter. This is the moment the vCenter-side setup shows up as Kubernetes objects. Tie it back to the storage policy and namespace sections.
- A release being listed is not enough: the content library carries far more releases than this Supervisor can run. READY and COMPATIBLE are the columns that matter.
- Why 1.35 and not the newest: one minor below the newest usable release (1.36) leaves a real rolling upgrade for a later exercise. It also matches the Supervisor's own minor version (1.35.8).
- One storage policy produced two storage classes: Immediate binding and WaitForFirstConsumer (late binding). Explain the difference in one or two sentences.
- Also worth a sentence from step 6.4: `kubectl get nodes` on the Supervisor shows the three control plane VMs and the four ESXi hosts as `agent` nodes.
- Screenshots: 10-17d-kubernetes-releases, 10-17e-clusterclass-vmclass, 10-17f-storageclass (crop the CLI plugin message at the top of 10-17d).

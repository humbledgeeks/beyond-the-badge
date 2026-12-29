---
title: "Beyond the Badge: A Knight's Journey | Chapter 11: VCF 9.1.2 VKS Day 2 Operations, From Deployment to Real-World Applications"
slug: vcf-9-1-2-vks-day-2-kubernetes-observability
series: "Beyond the Badge: A Knight's Journey"
chapter: 11
author: Allen Johnson
publish_date: 2026-12-31
seo_title: "VMware VKS Day 2: Kubernetes Applications and Observability on VCF 9.1.2"
focus_keyword: "VMware VKS Day 2"
description: "VMware VKS Day 2 on VCF 9.1.2: KubeDOOM, PostgreSQL on persistent storage, Grafana, Prometheus, NetApp Harvest and Uptime Kuma on a real VKS cluster."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - VMware Cloud Foundation
  - VCF 9.1.2
  - VKS
  - Kubernetes
  - Grafana
  - Prometheus
  - NetApp Harvest
  - PostgreSQL
  - Uptime Kuma
  - Broadcom Knight
  - HumbledGeeks
hero: hero/btb-ch11-hero.jpg
wp_id: 3156
---

*Bringing Kubernetes to Life*

This article is about VMware VKS Day 2 operations on VCF 9.1.2: what happens after the cluster is built and somebody has to run things on it. I take the VMware vSphere Kubernetes Service (VKS) cluster from the last chapter and put real applications on it: KubeDOOM on its own small cluster, PostgreSQL on persistent storage, Grafana and Prometheus installed with Helm, NetApp Harvest reading my AFF A300, and Uptime Kuma. Then I do to them what operations does to everything sooner or later. I scale them, delete their pods, roll out a new version, roll it back, fence them in with quotas and network policies, and write down what a client actually saw while it happened.

It's Chapter 11 of my Beyond the Badge series. In [Chapter 9](https://humbledgeeks.com/vcf-9-1-2-nsx-networking-vds-vpc/) I built the NSX network foundation, and in [Chapter 10](https://humbledgeeks.com/vcf-9-1-2-supervisor-vks-deployment/) I activated vSphere Supervisor and built a six node VKS cluster with nothing running on it. An empty cluster proves the platform. It doesn't teach you much about Kubernetes.

I'm an infrastructure engineer first. Storage, compute and networking are home ground, and Kubernetes is where I'm stretching. So I picked workloads that force the questions I care about: where does a database's data really live, what does a load balancer address cost me in NSX, what does three replicas buy and what doesn't it buy, and can I see my NetApp array from inside the cluster that sits on top of it? Every number in this article comes from my lab. Where a test dropped a request, I say so.

## What We'll Be Building in Chapter 11

In Chapter 10, we deployed and configured Supervisor and VMware vSphere Kubernetes Service (VKS). Now it's time to put that infrastructure to work. In this chapter, we'll deploy six practical applications and demonstrate Kubernetes capabilities, including self-healing, persistent storage, observability, application availability, and enterprise storage monitoring.

These are actual screenshots from my HumbledGeeks Solutions Lab, not conceptual illustrations.

[![Six applications running on VMware vSphere Kubernetes Service (VKS) with VCF 9.1.2 in the HumbledGeeks Solutions Lab: KubeDOOM showing Kubernetes self-healing in a demo credited to William Lam, a Grafana dashboard of cluster resource usage, Prometheus scrape target health, PostgreSQL rows retained on persistent storage before and after pod recreation, NetApp Harvest showing ONTAP volume latency, throughput and IOPS from a NetApp AFF A300, and Uptime Kuma availability and response time monitoring.](images/btb-ch11-preview-six-workloads-on-vks.png "Bringing Kubernetes to Life: six practical workloads running on VKS. Every panel is an actual screenshot from this chapter. KubeDOOM demo credit: William Lam.")](images/btb-ch11-preview-six-workloads-on-vks.png)

## Table of Contents

- [The build at a glance](#the-build-at-a-glance)
- [Starting point and tooling](#starting-point-and-tooling)
- [KubeDOOM on its own cluster](#kubedoom-on-its-own-cluster)
- [Cluster lifecycle: scale and update](#cluster-lifecycle-scale-and-update)
- [PostgreSQL and persistent storage](#postgresql-and-persistent-storage)
- [Grafana with Helm](#grafana-with-helm)
- [Prometheus: what gets scraped](#prometheus-what-gets-scraped)
- [NetApp Harvest and the AFF A300](#netapp-harvest-and-the-aff-a300)
- [Day 2 operations](#day-2-operations)
- [Uptime Kuma: one more real application](#uptime-kuma-one-more-real-application)
- [Chapter 11 results](#chapter-11-results)
- [Certification Corner](#certification-corner)
- [Frequently asked questions](#frequently-asked-questions)
- [Lessons learned](#lessons-learned)
- [Technical references and further reading](#technical-references-and-further-reading)
- [What's next?](#whats-next)

## The Build at a Glance

Here's everything this chapter puts on the platform, and where each piece lives.

[![A map of the chapter: one vSphere Namespace hg-vks-lab holding two VKS clusters. hg-vks-cl01 has three Kubernetes namespaces: hg-observability with PostgreSQL, Grafana, Prometheus, kube-state-metrics and NetApp Harvest at the restricted pod security level, hg-node-exporter at privileged, and hg-uptime-kuma at baseline. hg-vks-doom has the demons and kubedoom namespaces.](images/btb-ch11-diagram-01-what-runs-where.png "One vSphere Namespace, two clusters, and the five application namespaces that remain at the end of the chapter.")](images/btb-ch11-diagram-01-what-runs-where.png)

Two words look alike here and mean different things. A **vSphere Namespace** is a vCenter object. It hands compute, a storage policy, VM classes and an NSX VPC to whoever builds clusters in it. A **Kubernetes namespace** is a partition inside one cluster. I have one vSphere Namespace, `hg-vks-lab`, and two clusters inside it. Across those two clusters, five Kubernetes namespaces hold the applications that are still running at the end of this chapter: three on `hg-vks-cl01` and two on `hg-vks-doom`. That count leaves out `hg-day2`, a temporary namespace I used for exercises and deleted, and the system namespaces every cluster brings with it.

The placement follows three decisions:

- **KubeDOOM gets its own cluster.** It deletes pods on purpose. I didn't want it anywhere near the cluster that carries my monitoring, and a small second cluster doubles as a safe place to practice scaling and updating.
- **One namespace for the observability platform.** PostgreSQL, Grafana, Prometheus and Harvest are one system with one set of network policies. They all run at the strictest pod security level.
- **Exceptions get their own namespace.** The node exporter has to read the host, and Uptime Kuma's image runs as root. Each sits in a namespace labelled for exactly what it needs, so the exception doesn't spread.

Every version is pinned. Nothing in this chapter uses `latest`.

| Component | Version | How it's installed |
|---|---|---|
| Helm | 4.3.3 | Binary on the admin VM |
| KubeDOOM | `ghcr.io/storax/kubedoom:0.6.0` | Manifest |
| PostgreSQL | `postgres:18.7` | Hand-written StatefulSet |
| Grafana | 13.4.1, chart `grafana-community/grafana` 15.7.0 | Helm |
| Prometheus | 3.17.0, chart `prometheus-community/prometheus` 31.3.3 | Helm |
| NetApp Harvest | 26.11.0, chart `oci://ghcr.io/netapp/charts/harvest` | Helm |
| Uptime Kuma | `louislam/uptime-kuma:2.5.3` | Manifest |

All the manifests and Helm values are in the series repository: [k8s/ch11-vks-day2](https://github.com/humbledgeeks/beyond-the-badge/tree/main/k8s/ch11-vks-day2). I link to the files as I go and only quote the parts worth reading here. No file in that folder holds a password, token or key. Every secret in this chapter was typed or generated at the terminal and went straight into a Kubernetes Secret.

## Starting Point and Tooling

**Why:** before adding load, I wanted to see what the cluster had to give.

Everything runs from `hg-vlan18-01`, the admin VM from Chapter 10, with the VCF CLI context for the workload cluster. My shell prompt shows the active context, and that habit matters more in this chapter than in the last one because I now have two clusters and a Supervisor to mix up. Before every apply, and certainly before every delete, I check which API I'm talking to.

[![Terminal output of kubectl get nodes showing six hg-vks-cl01 nodes Ready on v1.35.11, three control plane and three workers, followed by the CPU and memory requests allocated on each node.](images/btb-ch11-01-nodes-capacity.png "Six nodes Ready, and the three workers almost empty.")](images/btb-ch11-01-nodes-capacity.png)

The three workers carried almost nothing: a few hundred millicores of system pods each. My plan for the whole chapter came to under 3 vCPU and about 6 GiB of memory requests, so I didn't add nodes.

I also noted the NSX external address block before starting, because every LoadBalancer Service and every cluster API takes one address from it.

[![NSX Manager IP Address Blocks list. The external block vpc-external-10.103.50.0-24 shows 16.02% overall usage.](images/btb-ch11-02-nsx-ip-blocks-before.png "The external block before this chapter: 41 of 256 addresses in use.")](images/btb-ch11-02-nsx-ip-blocks-before.png)

### Helm

Helm is the package manager for Kubernetes. A **chart** is a package of templates, a **values file** is my answers to the chart's questions, and a **release** is one installed instance with a numbered history. I installed Helm 4.3.3 on the admin VM and added the two community repositories I needed:

```bash
# hg-vlan18-01
helm version --short
helm repo add grafana-community https://grafana-community.github.io/helm-charts
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
helm repo update
```

Two habits I kept for every Helm install in this chapter. First, a server side dry run before the real thing, with `--hide-secret` so rendered Secrets don't end up in the output, written to a folder only I can read. Second, a pinned `--version`, so the same command gives the same result next month.

### Pod Security Levels

VKS enforces Pod Security Standards, and a new namespace in a VKS cluster starts at **restricted**: no root, no privilege escalation, no host access, all capabilities dropped. I left that alone and changed it per namespace only where a workload needs more:

| Level | Where | Why |
|---|---|---|
| restricted | `hg-observability`, `demons` | The default. PostgreSQL, Grafana, Prometheus and Harvest all run inside it |
| baseline | `hg-uptime-kuma`, `kubedoom` | The images run as root, but need nothing from the host |
| privileged | `hg-node-exporter` | The node exporter reads the host's file systems and process table |

In an enterprise cluster this is the conversation to have before the first application team arrives. The exception is a label on a namespace, it's visible in `kubectl get ns --show-labels`, and it doesn't weaken anything next to it.

## KubeDOOM on Its Own Cluster

[![Concept art: the HumbledGeeks Knight faces a wall of glowing container cubes, a nod to the classic shooter. Illustration only, not a capture of the game.](images/btb-ch11-art-03-kubedoom-concept.jpg "Concept art. The real capture of the game is further down.")](images/btb-ch11-art-03-kubedoom-concept.jpg)

**Why:** it's the most memorable demonstration of self-healing I know, and it gave me a reason to build a second cluster.

KubeDOOM is DOOM with one twist: every demon is a Kubernetes pod, and shooting one deletes the pod. The project is [storax/kubedoom](https://github.com/storax/kubedoom), and [William Lam's VCF 9.0 lab series](https://williamlam.com/2025/08/ms-a2-vcf-9-0-lab-configuring-vsphere-kubernetes-service-vks.html) showed it running on VKS, with the manifest I started from. Full credit to both. I wrote about my first attempt in [Running DOOM on Kubernetes](https://humbledgeeks.com/running-doom-on-kubernetes-vsphere-kubernetes-service-vks-on-my-flexpod-vcf-91/) back in June. This time I wanted to run it the way I'd be comfortable explaining to a security team.

### A Second Cluster from the Same File

The cluster definition is the Chapter 10 file with four things changed: the name, one control plane node, a worker pool of two, and the medium VM class for every node. It goes to the Supervisor, in the vSphere Namespace context.

```yaml
# cluster/hg-vks-doom.yaml (excerpt)
  topology:
    classRef:
      name: builtin-generic-v3.7.0
      namespace: vmware-system-vks-public
    version: v1.35.11---vmware.7-vkr.1
    controlPlane:
      replicas: 1
    workers:
      machineDeployments:
        - class: node-pool
          name: np-doom
          replicas: 2
```

```bash
# hg-vlan18-01, Supervisor context hg-sup01:hg-vks-lab
kubectl apply -f cluster/hg-vks-doom.yaml
kubectl get cluster,machine -n hg-vks-lab
```

[![Terminal output of kubectl get cluster,machine. Two clusters are listed, hg-vks-cl01 and hg-vks-doom, both Available. hg-vks-doom has one control plane machine and two worker machines Running on v1.35.11.](images/btb-ch11-03-doom-cluster.png "Two clusters in one vSphere Namespace. The new one was Available about five minutes after the apply.")](images/btb-ch11-03-doom-cluster.png)

One control plane node means the cluster's API is down whenever that node is. For a demo cluster that's the right trade. For anything with users it isn't, which is why `hg-vks-cl01` has three.

### The Targets

The demons are eight small unprivileged NGINX pods in a namespace called `demons`, behind a LoadBalancer Service. They don't need to do anything except exist and answer on port 80.

```bash
# hg-vlan18-01, context hg-vks-doom:hg-vks-doom
kubectl apply -f kubedoom/demons.yaml
kubectl -n demons get pods,svc
```

[![Terminal output: the demons namespace, Deployment and Service are created. Eight demons pods reach Running in 37 seconds, and the Service demons-web gets the external address 10.103.50.10. A curl to that address returns 200.](images/btb-ch11-04-demons-service.png "Eight targets and one LoadBalancer address, answering from the lab.")](images/btb-ch11-04-demons-service.png)

### What I Changed in the Published Manifest

The published manifest works as it is. I changed three things, and each is marked in [kubedoom/kubedoom.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/kubedoom/kubedoom.yaml):

1. **The image is pinned** to `0.6.0`, and the game is pointed at the `demons` namespace and not `default`.
2. **Permissions are cut down to what the game uses.** The published version binds the service account to `cluster-admin`. In pod mode the game lists pods and deletes pods, so I gave it a Role for exactly that, in the `demons` namespace only.
3. **The VNC port isn't exposed.** The game is reached over VNC with a password that's public in the project's README. I made the VNC Service a ClusterIP, so the game has no NSX load balancer and no address to find on the lab network. The `demons-web` Service next to it is different on purpose: it is a LoadBalancer, and it's the one with an external address.

```yaml
# kubedoom/kubedoom.yaml (excerpt)
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: kubedoom-targets
  namespace: demons
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list", "delete"]
```

I didn't take my own word for it. `kubectl auth can-i` asks the API server what an identity may do:

```bash
# hg-vlan18-01, context hg-vks-doom:hg-vks-doom
SA=system:serviceaccount:kubedoom:kubedoom
kubectl auth can-i delete pods -n demons --as=$SA
kubectl auth can-i delete pods -n kube-system --as=$SA
kubectl auth can-i delete deployments -n demons --as=$SA
kubectl auth can-i '*' '*' --as=$SA
```

[![Terminal output: the kubedoom pod is Running and its Service is a ClusterIP on port 5900 with no external address. Four kubectl auth can-i checks for the kubedoom service account return yes, no, no, no.](images/btb-ch11-05-kubedoom-permissions.png "Yes to deleting pods in demons. No to everything else I asked.")](images/btb-ch11-05-kubedoom-permissions.png)

The namespace is labelled `baseline`, not `privileged` as published. The pod drops all capabilities and blocks privilege escalation, and baseline admitted it.

### Playing It

With no external address on the VNC Service, the way in is a port forward through the cluster API, which only works for someone who can already log in to the cluster. From my workstation I add an SSH tunnel to the admin VM and point a VNC viewer at the local end.

```bash
# hg-vlan18-01, context hg-vks-doom:hg-vks-doom (leave running)
kubectl -n kubedoom port-forward svc/kubedoom-svc 5900:5900

# workstation (leave running), then open a VNC viewer on localhost:5901
ssh -L 5901:localhost:5900 <user>@<admin VM>
```

[![A VNC viewer window showing DOOM running in the kubedoom pod: the first-person view of a room and the status bar at 100% health.](images/btb-ch11-06-doom-running.png "The actual game, running in a pod on hg-vks-doom. Every demon in it is a pod.")](images/btb-ch11-06-doom-running.png)

In a second terminal I watched the `demons` namespace while I played.

[![Terminal output of kubectl get pods -w in the demons namespace. Pods go to Terminating one after another, and for each a new pod with a new name appears, goes through Pending and ContainerCreating, and is Running one second later.](images/btb-ch11-07-pods-recreated.png "Five demons shot, five pods deleted, five replacements Running about a second later.")](images/btb-ch11-07-pods-recreated.png)

**What Kubernetes does behind the scenes:** the Deployment owns a ReplicaSet, and the ReplicaSet's whole job is to keep eight pods matching its label. It doesn't know or care why a pod disappeared. It sees seven, creates one and stops. That loop of comparing desired state with actual state is the idea underneath almost everything else in this chapter.

**Why it matters outside a game:** a node failure, a crashed process and an administrator's typo all look the same to a ReplicaSet. If the workload is a Deployment with more than one replica, losing a pod is a non-event.

### What the LoadBalancer Service Built in NSX

The `demons-web` Service asked for `type: LoadBalancer`. I never opened NSX to give it one.

[![NSX Manager, load balancing configuration of the VPC hg-vks-lab_cwv8g, Virtual Servers tab. Three L4 TCP virtual servers: hg-vks-cl01 on 10.103.50.8 port 6443, hg-vks-doom on 10.103.50.10 port 80 and hg-vks-doom on 10.103.50.9 port 6443.](images/btb-ch11-08-nsx-virtual-servers.png "Three virtual servers in the namespace VPC: two cluster APIs and the demons Service.")](images/btb-ch11-08-nsx-virtual-servers.png)

[![The Server Pools tab of the same view. Three round robin pools with three, two and one members.](images/btb-ch11-09-nsx-server-pools.png "The pool behind the demons Service has two members. I have eight pods.")](images/btb-ch11-09-nsx-server-pools.png)

That second screenshot answered a question I'd had since Chapter 10. The pool for `demons-web` had two members, and at that point I had two workers and eight pods. So NSX balances across the worker **nodes**, on a node port, and Kubernetes takes it from there to a pod. The cluster API works the same way: the pool for `hg-vks-cl01` has three members for three control plane nodes, and the one for `hg-vks-doom` has one.

## Cluster Lifecycle: Scale and Update

**Why:** adding capacity and moving to a new Kubernetes release are the two cluster level tasks every platform team does. I'd much rather learn them on the cluster where the worst outcome is a paused game.

### Scaling the Worker Pool

Scaling a VKS cluster is an edit to one number in the cluster file. The risk isn't the scaling. It's editing the wrong line, or applying to the wrong API. So I checked the change twice before it went anywhere: a plain `diff` of the file against a backup, and `kubectl diff` to see what the Supervisor would actually change.

```bash
# hg-vlan18-01, Supervisor context hg-sup01:hg-vks-lab
cp ~/ch11/cluster/hg-vks-doom.yaml ~/ch11-out/hg-vks-doom.before-scale.yaml
sed -i '/WORKERS/ s/replicas: 2/replicas: 3/' ~/ch11/cluster/hg-vks-doom.yaml
diff ~/ch11-out/hg-vks-doom.before-scale.yaml ~/ch11/cluster/hg-vks-doom.yaml
kubectl diff -f ~/ch11/cluster/hg-vks-doom.yaml
kubectl apply -f ~/ch11/cluster/hg-vks-doom.yaml
```

The file diff showed one changed line, line 44. `kubectl diff` showed the `np-doom` pool going from 2 replicas to 3 and the object's generation counter going up by one, nothing else. Only then the apply.

[![Terminal output of kubectl get cluster,machine. hg-vks-doom now lists four machines: one control plane and three workers, the newest worker 71 seconds old and Running.](images/btb-ch11-10-worker-scale.png "A third worker, Running 71 seconds after the apply.")](images/btb-ch11-10-worker-scale.png)

**Behind the scenes:** the Supervisor's Cluster API controllers saw a MachineDeployment that wanted three machines and had two. They asked VM Service for one more VM from the same class and image, it booted, joined the cluster and went Ready. Same reconcile loop as the demons, one level down, with VMs in place of pods.

### A Rolling Kubernetes Update

VKS tells you which update is supported, so I asked before choosing a version. The cluster object carries an `UpdatesAvailable` condition:

```bash
# hg-vlan18-01, Supervisor context hg-sup01:hg-vks-lab
kubectl -n hg-vks-lab get cluster hg-vks-doom -o yaml | grep -i -B6 'type: UpdatesAvailable'
```

The condition was True with the message `[v1.36.7+vmware.7-vkr.1]`: one minor release up, which is the rule for Kubernetes updates. Skipping a minor version isn't supported. The update itself is the same kind of edit as the scale: change the `version` line, check the diff, apply.

[![Terminal output of kubectl get cluster,machine. hg-vks-cl01 is still on v1.35.11. hg-vks-doom shows v1.36.7 with one control plane machine and three worker machines, all new names and all Running.](images/btb-ch11-11-rolling-update-done.png "About eleven minutes later: four new machines on 1.36.7, and hg-vks-cl01 untouched on 1.35.11.")](images/btb-ch11-11-rolling-update-done.png)

The whole update took about eleven minutes. Every machine in that screenshot has a new name. A VKS update doesn't patch nodes in place. It builds a new node from the new release image, waits for it to be Ready, moves the workload and removes an old one, first for the control plane and then for each worker.

**Why it matters:** this is the same procedure I'd use on a cluster with real workloads, and it's why those workloads need more than one replica and somewhere to go. I deliberately did not update `hg-vks-cl01`. An update is a change with a reason, and I didn't have one for that cluster.

## PostgreSQL and Persistent Storage

[![Illustration: a pod above a persistent volume claim, a storage class and a storage policy, resting on a NetApp array, with the data surviving as the pod above is replaced.](images/btb-ch11-art-05-persistent-storage.jpg "The idea in one picture: pods come and go, the volume stays.")](images/btb-ch11-art-05-persistent-storage.jpg)

**Why:** every exercise so far has been stateless. The moment an application has to remember something, the questions change, and for a storage person this is the most interesting part of Kubernetes.

Grafana needs a database, so PostgreSQL is the first thing in `hg-observability`. I wrote the manifest by hand with the official image: no operator and no third party chart, because I wanted to read every line. It's in [observability/postgresql/postgres.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/postgresql/postgres.yaml).

### StatefulSet, Not Deployment

A Deployment treats pods as interchangeable. A **StatefulSet** gives each pod a fixed name (`hg-postgres-0`), and through `volumeClaimTemplates` its own volume claim that follows that name. Delete the pod and the replacement gets the same name and the same volume. That's what a database needs.

### Two Accounts, Not One

The easy path is to let the application log in as the database superuser. I created a database administrator, `hg_pgadmin`, for administration and backups, and a separate ordinary role, `grafana`, that owns one database and nothing else. Both passwords were generated at the terminal and never displayed:

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl create namespace hg-observability
kubectl -n hg-observability create secret generic hg-postgres-admin \
  --from-literal=POSTGRES_USER=hg_pgadmin \
  --from-literal=POSTGRES_DB=postgres \
  --from-literal=POSTGRES_PASSWORD="$(openssl rand -hex 24)"
kubectl -n hg-observability create secret generic hg-postgres-grafana \
  --from-literal=username=grafana \
  --from-literal=database=grafana \
  --from-literal=password="$(openssl rand -hex 24)"
kubectl apply -f observability/postgresql/postgres.yaml
```

[![Terminal output: both storage classes listed with expansion true, the pod hg-postgres-0 Running, and the claim data-hg-postgres-0 Bound to a 5Gi volume with access mode RWO and reclaim policy Delete.](images/btb-ch11-12-pvc-bound.png "A claim, a volume and a Running database, two minutes after the apply.")](images/btb-ch11-12-pvc-bound.png)

Then I checked that the second account really is ordinary, by asking it to do something it shouldn't.

[![Terminal output of psql. The role list shows grafana with no attributes and hg_pgadmin as Superuser. The database grafana is owned by grafana. A CREATE DATABASE attempt as grafana fails with permission denied to create database.](images/btb-ch11-13-db-roles.png "The application account can't create a database. That error is the result I wanted.")](images/btb-ch11-13-db-roles.png)

### The Vocabulary, with My Objects

- **StorageClass** `hg-nfs-a300`: a kind of storage I can ask for. On VKS it comes from the vSphere storage policy of the same name that I assigned to the namespace in Chapter 10.
- **PersistentVolumeClaim** `data-hg-postgres-0`: the request, 5Gi with access mode ReadWriteOnce.
- **PersistentVolume** `pvc-4ffb5368...`: what the vSphere CSI driver created to satisfy it.
- **ReadWriteOnce:** one node mounts it at a time. Right for a database, and the reason this isn't shared storage. The limit is per node, not per pod: two pods on the same node could both use the volume. Exclusive use by a single pod is a different access mode, ReadWriteOncePod. Here the StatefulSet's single replica is what keeps it to one pod.
- **Reclaim policy Delete:** delete the claim and the volume and its data go with it. That's the default, and it's worth knowing before you clean up a namespace with a database in it.
- **Binding mode:** `hg-nfs-a300` binds immediately. Its twin `hg-nfs-a300-latebinding` waits until a pod is scheduled. I use the first here and the second for Prometheus, so both get exercised.

### The Pod Can Go, the Data Stays

I put three rows in a scratch database and deleted the pod. Not the claim. Only the pod.

[![Terminal output: a scratch database and a table lab_notes are created and three rows inserted, each with a timestamp of 2026-12-28 03:45:12.](images/btb-ch11-14-data-before.png "Three rows, written before the pod was deleted.")](images/btb-ch11-14-data-before.png)

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl -n hg-observability delete pod hg-postgres-0
kubectl -n hg-observability get pods -w
kubectl -n hg-observability exec hg-postgres-0 -- psql -U hg_pgadmin -d hg_scratch -c "SELECT * FROM lab_notes;"
```

[![Terminal output: the pod hg-postgres-0 is deleted and a new one is Running 14 seconds later. The same claim is still Bound to the same volume, and the query returns the same three rows with the original timestamps.](images/btb-ch11-15-data-after.png "A new pod 14 seconds later, the same volume, the same three rows.")](images/btb-ch11-15-data-after.png)

### Where the Volume Lives, Link by Link

In Chapter 10 I traced a test volume to a datastore. This time I followed a real one all the way to the array, reading each link from the system that owns it. I didn't assume any of them.

| Link | What I read | Where |
|---|---|---|
| Claim | `data-hg-postgres-0`, 5Gi | `kubectl get pvc` in the cluster |
| Volume | `pvc-4ffb5368-fd9a-4026-a1e5-9ffbd1acd816` | `kubectl get pv` |
| Supervisor volume | `pvc-f0e0b481-46f5-4d8a-958c-d6114d14fcd5` | The volume handle on the PV, then `kubectl get pvc` in the Supervisor namespace |
| Container volume | The same name, labelled `hg-postgres`, on `nfs_ds02` | vSphere Client, Container Volumes |
| Datastore | NFS 3, server 10.103.15.132, folder `/nfs_ds02` | vSphere Client, datastore Summary |
| ONTAP | Storage VM `svm0`, interface `n2_nfs_lif01` on node AFF-A300-02, volume `nfs_ds02` on aggregate `n2_aggr1` | ONTAP CLI |

[![vSphere Client, Container Volumes for the cluster humbledgeeks-wld01-cl01. The volume pvc-f0e0b481 is selected, on datastore nfs_ds02, and its label popup shows app.kubernetes.io/name hg-postgres and the VKS cluster name.](images/btb-ch11-16-cns-volume-labels.png "vCenter knows which application a volume belongs to. The Kubernetes labels come along.")](images/btb-ch11-16-cns-volume-labels.png)

The two volume names are worth a second look. A VKS cluster doesn't talk to vCenter directly. Its CSI driver asks the **Supervisor** for a volume, so one claim in my cluster becomes a second claim in the Supervisor namespace, and that one becomes the virtual disk. That's also why vCenter can show me Kubernetes labels on a disk: the information travels down the same chain.

[![vSphere Client Summary of the datastore nfs_ds02: type NFS 3, four hosts, server 10.103.15.132, folder /nfs_ds02, 1.12 TB used.](images/btb-ch11-33-datastore-nfs-ds02.png "The datastore: an NFS 3 export from one address.")](images/btb-ch11-33-datastore-nfs-ds02.png)

[![ONTAP CLI output. The interface with address 10.103.15.132 is n2_nfs_lif01 in storage VM svm0 on node AFF-A300-02. The volume with junction path /nfs_ds02 is nfs_ds02 on aggregate n2_aggr1 with 1.12TB used.](images/btb-ch11-34-ontap-volume-show.png "The array's side of the same export: storage VM, interface, node, volume and aggregate.")](images/btb-ch11-34-ontap-volume-show.png)

vCenter and ONTAP both report 1.12 TB used. Same volume, seen from both ends.

### Growing a Volume While the Database Runs

Both storage classes report `allowVolumeExpansion: true`, which I checked before relying on it. Growing the volume is a patch to the claim:

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl -n hg-observability exec hg-postgres-0 -- df -h /var/lib/postgresql
kubectl -n hg-observability patch pvc data-hg-postgres-0 -p '{"spec":{"resources":{"requests":{"storage":"10Gi"}}}}'
kubectl -n hg-observability get pvc -w
```

[![Terminal output: the claim is patched and its capacity changes from 5Gi to 10Gi. df inside the pod shows /dev/sdc at 9.8G. The pod has not restarted. The claim's events list ExternalExpanding, Resizing, FileSystemResizeRequired and FileSystemResizeSuccessful.](images/btb-ch11-17-pvc-expanded.png "From 5Gi to 10Gi with the database running. The events tell the story in order.")](images/btb-ch11-17-pvc-expanded.png)

Before the patch, `df` inside the pod showed 4.9G. After it, 9.8G, with zero restarts. The events show the two halves: the CSI resizer grew the virtual disk, then the kubelet on the worker grew the ext4 file system. One thing to know: the StatefulSet's template still says 5Gi. I changed the claim, not the template, and the volume claim template of an existing StatefulSet can't be edited. If this pod's claim is ever recreated from scratch, it starts at 5Gi again. That drift belongs in a runbook.

### What a Persistent Volume Is Not

I backed up the scratch database with `pg_dump`, dropped the table, restored it and counted three rows again. I ran that once to prove the commands, and they're in the manifest's notes.

A volume that survives its pod isn't high availability, isn't a backup and isn't disaster recovery. One PostgreSQL pod is still one point of failure, and I measure exactly what that costs [further down](#one-database-behind-three-replicas).

## Grafana with Helm

[![Illustration of the observability platform as built: Grafana in front, Prometheus collecting from Kubernetes and from NetApp Harvest, PostgreSQL holding Grafana's state, all on a VKS cluster above a NetApp array.](images/btb-ch11-art-04-observability-topology.jpg "The platform as built. Users in the lab reach Grafana through a reverse proxy first, which this picture leaves out.")](images/btb-ch11-art-04-observability-topology.jpg)

**Why:** Grafana is the one application here that people actually open, which makes it the right place to deal with secrets, HTTPS and a hostname.

Grafana and Prometheus are often named in one breath, so it's worth separating them. **Prometheus** collects and stores numbers over time. **Grafana** draws them and stores nothing but its own dashboards, users and settings. Those I keep in PostgreSQL and not on a Grafana volume, and that decision is what makes three replicas possible later.

### Secrets First

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
read -s -p "Grafana admin password: " GPW; echo
kubectl -n hg-observability create secret generic grafana-admin \
  --from-literal=admin-user=admin --from-literal=admin-password="$GPW"; unset GPW
kubectl -n hg-observability create secret generic grafana-secret-key \
  --from-literal=secret-key="$(openssl rand -base64 32)"
```

`read -s` keeps the password off the screen and out of the shell history. The second Secret is the key Grafana uses to encrypt data source credentials in its database. Every replica has to share it, or a second pod can't read what the first one saved.

### The Values File

The interesting part of [observability/grafana/values.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/grafana/values.yaml) is short:

```yaml
envValueFrom:
  GF_DATABASE_PASSWORD:
    secretKeyRef: { name: hg-postgres-grafana, key: password }
  GF_SECURITY_SECRET_KEY:
    secretKeyRef: { name: grafana-secret-key, key: secret-key }
grafana.ini:
  server:
    root_url: https://grafana.humbledgeeks.com
  database:
    type: postgres
    host: hg-postgres.hg-observability.svc.cluster.local:5432
    name: grafana
    user: grafana
persistence:
  enabled: false
service:
  type: LoadBalancer
  port: 80
  targetPort: 3000
```

The values file names Secrets. It never contains one, so it can sit in a public repository.

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
helm install grafana grafana-community/grafana --version 15.7.0 \
  -n hg-observability -f observability/grafana/values.yaml
helm list -n hg-observability
kubectl -n hg-observability get pods,svc
```

[![Terminal output of helm install: release grafana, revision 1, status deployed, chart grafana-15.7.0, app version 13.4.1. The chart prints a warning that persistence is disabled. The Service grafana is type LoadBalancer.](images/btb-ch11-18-grafana-helm.png "One command, one release. The persistence warning is expected: this Grafana keeps its state in PostgreSQL.")](images/btb-ch11-18-grafana-helm.png)

That warning box is the chart being careful, and for a default install it would be right. Here I answered it with a check: Grafana's health endpoint reports the database, and PostgreSQL shows who owns the tables Grafana created on first start.

[![Terminal output: the Service address is 10.103.50.11, the health endpoint returns database ok and version 13.4.1, and a query in PostgreSQL shows 92 tables in the grafana database owned by the role grafana.](images/btb-ch11-19-grafana-health.png "Database ok, and 92 tables owned by the ordinary grafana role.")](images/btb-ch11-19-grafana-health.png)

### A Name and a Certificate

NSX gave the Service an address, 10.103.50.11. Nobody wants to type that, and it's plain HTTP. I already run NGINX Proxy Manager in the lab with a wildcard certificate, so the path of least resistance was two small steps: a DNS record that points `grafana.humbledgeeks.com` at the proxy, and a proxy host that forwards to the Service address with WebSockets on and SSL forced.

To be clear about scope: this is HTTPS for my internal lab. The name resolves only on the lab's internal DNS, and the proxy and the load balancer address are private lab networks. A trusted certificate here means no browser warning for me. It doesn't mean Grafana is published to the internet, and it isn't.

```powershell
# Domain controller
Add-DnsServerResourceRecordA -ZoneName "humbledgeeks.com" -Name "grafana" -IPv4Address "<reverse proxy address>"
```

[![The Grafana login page in a browser at https://grafana.humbledgeeks.com/login.](images/btb-ch11-20-grafana-https.png "Grafana 13.4.1 on VKS, by name, over HTTPS.")](images/btb-ch11-20-grafana-https.png)

[![The three ways into the chapter's applications. Grafana: browser, NGINX Proxy Manager, NSX load balancer 10.103.50.11, node port, three Grafana pods, PostgreSQL. Uptime Kuma: the same path to 10.103.50.12 and one pod. KubeDOOM: VNC viewer, SSH tunnel, kubectl port-forward, ClusterIP Service, the pod.](images/btb-ch11-diagram-02-request-paths.png "How a request reaches each application. KubeDOOM's VNC Service has no load balancer. The demons-web Service on the same cluster does.")](images/btb-ch11-diagram-02-request-paths.png)

TLS ends at the proxy, and the hop from the proxy to the NSX address is HTTP inside the lab network. That's an honest lab answer and I wouldn't call it finished. Certificates issued inside the cluster with cert-manager come in the next chapter.

### Does a Dashboard Survive the Pod?

I built one small dashboard by hand, `HG Lab Overview`, and deleted the Grafana pod.

[![Grafana showing the dashboard HG Lab Overview with one time series panel, after the pod was replaced.](images/btb-ch11-21-grafana-dashboard.png "The hand-made dashboard, served by a pod that didn't exist when I saved it.")](images/btb-ch11-21-grafana-dashboard.png)

[![Terminal output: the Grafana pod is deleted, a replacement is Running and Ready 30 seconds later, and a pg_dump of the grafana database piped through grep finds HG Lab Overview four times.](images/btb-ch11-22-grafana-pod-replaced.png "The pod has no volume, and it doesn't need one. The dashboard is in PostgreSQL.")](images/btb-ch11-22-grafana-pod-replaced.png)

`helm history grafana` and `helm get values grafana` round off the Helm basics: the first shows every revision of the release, the second shows exactly which values produced the current one.

## Prometheus: What Gets Scraped

**Why:** dashboards need data, and Harvest needs something to scrape it.

I used the plain community chart, without the Prometheus Operator. For one cluster and a handful of scrape jobs, a values file I can read top to bottom beats a set of custom resources.

### The Node Exporter Gets Its Own Namespace

The chart bundles the node exporter, which reports CPU, memory, disk and network for each node. To do that it mounts the host's `/proc`, `/sys` and root file system, and the restricted level refuses that. The fix isn't to relax `hg-observability`. It's a second namespace that holds only the exporter:

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl create namespace hg-node-exporter
kubectl label namespace hg-node-exporter pod-security.kubernetes.io/enforce=privileged
```

```yaml
# observability/prometheus/values.yaml (excerpt)
prometheus-node-exporter:
  enabled: true
  namespaceOverride: hg-node-exporter
  hostNetwork: false
server:
  retention: 15d
  retentionSize: 15GB
  persistentVolume:
    size: 20Gi
    storageClass: hg-nfs-a300-latebinding
  service:
    type: ClusterIP
```

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
helm install prometheus prometheus-community/prometheus --version 31.3.3 \
  -n hg-observability -f observability/prometheus/values.yaml
```

[![Terminal output: the node exporter DaemonSet is rolled out with six pods, one on each of the three control plane nodes and three workers, each with a pod network address.](images/btb-ch11-23-node-exporter.png "Six exporter pods, one per node, in the one namespace that allows them.")](images/btb-ch11-23-node-exporter.png)

A **DaemonSet** is the third workload type in this chapter: one pod per node, control plane included, and a new node gets one automatically. With `hostNetwork: false` the exporters sit on the pod network like everything else. The Prometheus server's 20Gi claim uses the late binding class, so its disk was only created once the scheduler had chosen a worker for the pod.

Prometheus itself has no LoadBalancer. Its Service is a ClusterIP, and when I want its own UI I use a port forward. Grafana is the way in. A ClusterIP only keeps a Service off the lab network. It does nothing to stop other pods inside the cluster from connecting, and that gap is what the [network policies](#network-policies) later in this chapter close.

### What I Do and Don't Scrape

[![The Prometheus target health page. The pool harvest shows 1 of 1 up and kubernetes-api-servers shows 3 of 3 up, with each endpoint listed as UP.](images/btb-ch11-24-prometheus-targets.png "The API servers and, once it existed, the Harvest poller.")](images/btb-ch11-24-prometheus-targets.png)

By the end of the chapter Prometheus had 27 targets, all up: three API servers, six kubelets, six cAdvisor endpoints for container metrics, ten service endpoints, which include the six node exporters and kube-state-metrics, Prometheus itself and Harvest. That covers three different kinds of numbers, and it helps to keep them apart:

- **Node metrics** from the node exporter: is the VM healthy?
- **Container metrics** from cAdvisor in the kubelet: what is each pod using?
- **Object state** from kube-state-metrics: what does Kubernetes think it's running, and does that match what was asked for?

The chart's default jobs don't scrape the scheduler, the controller manager or etcd, and I left it that way. On a managed platform those belong to the platform's own monitoring.

### Dashboards and a Storage Metric

Grafana's Prometheus data source is provisioned from the values file, named exactly `prometheus` because the Harvest dashboards expect that name.

[![Grafana data source page for prometheus after pressing Test: Successfully queried the Prometheus API.](images/btb-ch11-25-datasource.png "The data source test, from Grafana to the in-cluster Prometheus Service.")](images/btb-ch11-25-datasource.png)

I imported four community dashboards from the [dotdc Kubernetes set](https://github.com/dotdc/grafana-dashboards-kubernetes) by ID in the Grafana UI (15757, 15758, 15759 and 15760), so they're stored in PostgreSQL like my own.

[![Grafana dashboard Kubernetes / Views / Global: six nodes, 16 namespaces, 54 running pods, global CPU usage at 3.00% real against 28.4% requested, memory at 10.74% real, with cluster CPU and memory utilization graphs.](images/btb-ch11-26-k8s-dashboard.png "The cluster at a glance. Real CPU use is 3%. Requests are 28%.")](images/btb-ch11-26-k8s-dashboard.png)

The two CPU numbers in that screenshot are the first lesson any Kubernetes dashboard teaches. The scheduler places pods by what they **request**, not by what they use. A cluster can be "full" at 3% real utilization if everyone asks for too much.

And here's the storage tie-in, from Kubernetes' side:

[![Grafana Explore with the query kubelet_volume_stats_used_bytes for the namespace hg-observability. Two series, one per volume, each labelled with the worker node and the ESXi host it runs on.](images/btb-ch11-27-volume-metric.png "Bytes used on each volume in the namespace, as the kubelet on each worker reports them.")](images/btb-ch11-27-volume-metric.png)

That's the pod's view of its disk. The array's view of the same storage is next.

## NetApp Harvest and the AFF A300

[![Illustration: metrics flowing from a NetApp AFF A300 through NetApp Harvest and Prometheus into Grafana dashboards.](images/btb-ch11-art-07-aff-a300-harvest-metrics.jpg "The flow as built: Harvest polls ONTAP, Prometheus scrapes Harvest, Grafana draws it.")](images/btb-ch11-art-07-aff-a300-harvest-metrics.jpg)

**Why:** this is the part I was looking forward to. The cluster's volumes live on my AFF A300. With Harvest, the monitoring that runs on the cluster can see the array underneath it, and a Kubernetes volume and an ONTAP volume end up on the same screen.

[NetApp Harvest](https://github.com/NetApp/harvest) is NetApp's open source collector. A **poller** logs in to an ONTAP cluster over its REST API, collects configuration, capacity and performance counters, and exposes them in Prometheus format. It comes with a full set of Grafana dashboards. I scoped it to one array, the A300, and did three things properly before installing anything.

### 1. A Certificate the Poller Can Verify

Out of the box an ONTAP cluster presents a self-signed management certificate, and the quick answer in every tutorial is `use_insecure_tls: true`. A monitoring account's password travels over that connection every minute. I'd rather it knew who it was talking to.

So I replaced the cluster's management certificate with one signed by the HumbledGeeks certificate authority, with the management name and addresses as subject alternative names. On ONTAP that's a certificate request, a signature from the CA, an install and one `security ssl modify`. The steps are in [ontap-management-certificate.md](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/netapp-harvest/ontap-management-certificate.md). The private key is generated on the array, shown once, and belongs nowhere else.

```bash
# hg-vlan18-01
echo | openssl s_client -connect 10.103.12.30:443 -CAfile ~/hg-root-ca.pem \
  -verify_ip 10.103.12.30 2>/dev/null | grep 'Verify return code'
```

[![Terminal output of openssl. The root certificate is HumbledGeeks-Root-CA. The connection to the array returns Verify return code 0 (ok). The server certificate's subject is dc3-san-netapp.humbledgeeks.com, issued by HumbledGeeks-Root-CA, with the DNS name and three management addresses as subject alternative names.](images/btb-ch11-28-ontap-cert-verified.png "Verify return code 0. The array proves who it is, by name and by address.")](images/btb-ch11-28-ontap-cert-verified.png)

The CA's public certificate went into the cluster as a ConfigMap, `ontap-ca`. A CA certificate is public by design, so a ConfigMap is the right object for it. A Secret isn't needed.

### 2. A Read-Only Account for Monitoring

Harvest never sees my ONTAP administrator account. I created a REST role that can only read, on only the API paths Harvest documents, and a user that holds only that role and can only log in to the REST API. No SSH, no console.

```
# ONTAP cluster shell
security login rest-role create -role harvest-rest-role -access readonly -api /api/cluster
security login rest-role create -role harvest-rest-role -access readonly -api /api/storage/volumes
...
security login create -user-or-group-name svc-harvest-ro -application http -role harvest-rest-role -authentication-method password
```

The full block is about 80 role lines, copied unchanged from the Harvest documentation, in [ontap-readonly-account.md](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/netapp-harvest/ontap-readonly-account.md). ONTAP prompts for the password, and the same password goes into a Kubernetes Secret with `read -s`. That makes two configuration changes on the A300 for this chapter, and I count both: the new management certificate and this role and user. Both are on the management side. I didn't touch a volume, an export or a data interface.

In an enterprise this is the difference between a monitoring tool and an incident. If that pod is ever compromised, the attacker holds an account that can read counters.

### 3. Inside the Restricted Level

The Harvest chart's defaults run as root and add a network capability. Neither passes the restricted level, and I wasn't going to loosen the namespace for one pod. The values in [observability/netapp-harvest/values.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/netapp-harvest/values.yaml) run the poller as a non-root user with every capability dropped, and it runs fine that way.

```yaml
# observability/netapp-harvest/values.yaml (excerpt)
  Pollers:
    aff-a300:
      auth_style: basic_auth
      username: svc-harvest-ro
      password: ${ONTAP_PASSWORD}
      use_insecure_tls: false
      ca_cert: /opt/harvest-ca/ca.pem
      collectors:
        - Rest
        - RestPerf
```

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
helm install harvest oci://ghcr.io/netapp/charts/harvest --version 26.11.0 \
  -n hg-observability -f observability/netapp-harvest/values.yaml \
  --set harvestConfig.Pollers.aff-a300.addr=10.103.12.30
kubectl apply -f observability/netapp-harvest/service.yaml
```

The chart expects the Prometheus Operator for scraping, which I don't run. A small Service of my own gives Prometheus a stable name for the poller, and one extra scrape job in the Prometheus values does the rest.

[![Terminal output: the poller log contains zero x509 errors, the Harvest configuration shows ca_cert set and use_insecure_tls false, and the Service hg-harvest has one endpoint on port 12990.](images/btb-ch11-29-harvest-tls-checks.png "Zero certificate errors, verification on, and one endpoint for Prometheus to scrape.")](images/btb-ch11-29-harvest-tls-checks.png)

The Prometheus target page earlier in this article shows the result: `harvest`, 1 of 1 up.

### The Dashboards

Harvest ships an importer for its dashboards. I ran it once as a short Kubernetes Job with a temporary Grafana service account token, and removed the Job, the token and its Secret afterwards. The Job is in [import-dashboards-job.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/netapp-harvest/import-dashboards-job.yaml).

[![Terminal output of the import Job: a long list of OK lines, then Imported 42 dashboards to NetApp AFF A300 and Imported 2 dashboards to NetApp AFF A300 Details.](images/btb-ch11-30-harvest-dashboards-import.png "44 dashboards in two folders, imported by a Job that no longer exists.")](images/btb-ch11-30-harvest-dashboards-import.png)

[![Grafana folder NetApp AFF A300 listing the ONTAP dashboards: Aggregate, Cluster, Data Protection, Datacenter, Disk, FlexGroup, Headroom, Health and more, each tagged harvest and ontap.](images/btb-ch11-31-netapp-dashboards-folder.png "A NetApp administrator's toolbox, running on Kubernetes.")](images/btb-ch11-31-netapp-dashboards-folder.png)

### Closing the Loop

Earlier I traced the PostgreSQL volume down to the ONTAP volume `nfs_ds02`. Here is that volume in the ONTAP: Volume dashboard, filtered to it.

[![Grafana dashboard ONTAP: Volume filtered to nfs_ds02 over the last 30 minutes: average latency 268 microseconds, throughput 5.18 MB/s, 429 IOPS, with graphs for each.](images/btb-ch11-32-ontap-volume-nfs-ds02.png "The datastore volume under my Kubernetes volumes: 268 microseconds average latency, 5.18 MB/s, 429 IOPS.")](images/btb-ch11-32-ontap-volume-nfs-ds02.png)

Those numbers are the whole datastore's traffic, the VKS node disks and every container volume on it together, not one pod's. That's the right mental model for NFS datastores under Kubernetes: the array sees one volume, and per-pod numbers come from the kubelet metric I showed in the Prometheus section. With both in the same Grafana, a question like "is the database slow or is the storage slow?" has two graphs to look at and not two teams to call.

So the full chain, every link read from a live system: **claim, Kubernetes volume, Supervisor volume, container volume in vCenter, NFS datastore, ONTAP volume and aggregate, and back up as a Harvest metric in Grafana.**

## Day 2 Operations

**Why:** everything above is deployment. This section is what I'd actually be asked to do in the months after.

For every exercise that could affect a client, I ran a small script in a second terminal. It requests a URL once a second and logs the time and the HTTP status. The log is the evidence. It shows what a client saw and nothing more.

```bash
# day2-operations/watch-url.sh (the loop)
while true; do
  code=$(curl -s -o /dev/null -m 2 -w '%{http_code}' "$url")
  printf '%s %s\n' "$(date +%H:%M:%S)" "$code" | tee -a "$log"
  sleep 1
done
```

### Scaling Grafana to Three Replicas

[![Illustration: one Grafana pod becoming three behind a load balancer, with a single PostgreSQL database behind them.](images/btb-ch11-art-06-grafana-scaling.jpg "Three replicas in front, one database behind. Keep that second half in mind.")](images/btb-ch11-art-06-grafana-scaling.jpg)

Scaling a Helm release is a values change and an upgrade. The second values file, [values-ha.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/observability/grafana/values-ha.yaml), sets three replicas, asks the scheduler to spread them across nodes, and lets the replicas find each other for alerting so three pods don't send three copies of an alert.

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
helm upgrade grafana grafana-community/grafana --version 15.7.0 -n hg-observability \
  -f observability/grafana/values.yaml -f observability/grafana/values-ha.yaml
```

[![Terminal output: three Grafana pods Running, each on a different worker node, and the Grafana endpoint slice listing three addresses on port 3000.](images/btb-ch11-35-grafana-scale.png "Three pods on three workers, three endpoints behind one Service.")](images/btb-ch11-35-grafana-scale.png)

This works only because of a decision made earlier: Grafana's state is in PostgreSQL, so the pods are interchangeable. With the chart's default local database, three replicas would be three different Grafanas.

### Self-Healing, Measured

With the recorder running against Grafana's health endpoint on the load balancer address, I deleted one of the three pods.

[![Terminal output: one Grafana pod is deleted, the rollout reports 2 of 3 updated replicas available, and then three pods are Running with the newest 12 seconds old.](images/btb-ch11-36-self-heal.png "One pod deleted, a replacement Ready 12 seconds later.")](images/btb-ch11-36-self-heal.png)

[![Terminal output: the recorder is stopped and its log summarized as 339 lines with status 200, from 02:16:38 to 02:22:23. helm history shows three revisions of the grafana release.](images/btb-ch11-37-self-heal-count.png "The log for the whole period: 339 checks, 339 answers of 200.")](images/btb-ch11-37-self-heal-count.png)

The recorder ran through the scale-up and the pod delete, a little under six minutes. Every one of 339 checks answered 200. That's what I measured, at one request a second from one client. It isn't a promise about every request under load. It's also a measurement of the Service, not of each pod: every check went through the load balancer and was answered by whichever replica it reached. I didn't test the three replicas one at a time.

**Behind the scenes:** a pod only receives traffic while it's in the Service's endpoint list, and it's only in that list while its readiness probe passes. The deleted pod left the list, the other two kept answering, and the new pod joined once Grafana reported ready.

### One Database Behind Three Replicas

Three Grafana pods look like high availability. So I tested the part that isn't replicated, and deleted the PostgreSQL pod with the recorder running.

[![Terminal output: hg-postgres-0 is deleted and is Running again 18 seconds later. The three Grafana pods, Prometheus, kube-state-metrics and the Harvest poller all stayed Running.](images/btb-ch11-38-db-single-point.png "The database pod back in 18 seconds. Nothing else restarted.")](images/btb-ch11-38-db-single-point.png)

[![Terminal output: the recorder log summarized as 94 lines with status 200 and 18 lines with status 503. The 503 answers run from 02:25:21 to 02:25:39.](images/btb-ch11-39-db-loss-count.png "94 answers of 200 and 18 of 503. Eighteen seconds without a database is eighteen seconds without Grafana.")](images/btb-ch11-39-db-loss-count.png)

For 18 seconds, all three Grafana replicas answered 503. Then PostgreSQL came back on the same volume and Grafana recovered by itself. I didn't restart or reconfigure anything.

This is the most useful result in the chapter for me. **Replicas of the stateless tier don't make the stateful tier available.** Three Grafana pods protect against losing a Grafana pod or a worker. They do nothing for the single database behind them. Making PostgreSQL itself highly available means replication and failover, typically with an operator, and that's a project of its own. For a lab's dashboards, an 18 second gap that heals itself is a trade I'll accept with my eyes open.

### Rolling Update and Rollback

I didn't practice a rollback on Grafana. A Grafana version change can migrate its database schema, and rolling the pods back doesn't roll the schema back. A throwaway NGINX is the honest place to practice: three replicas behind a temporary LoadBalancer in a namespace called `hg-day2`.

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl -n hg-day2 set image deployment/hg-web nginx=nginx/nginx-unprivileged:1.30.9-alpine-slim
kubectl -n hg-day2 rollout status deployment/hg-web
kubectl -n hg-day2 rollout history deployment/hg-web
```

[![Terminal output of the rollout from 1.30.8 to 1.30.9: the image is updated, rollout status steps through 1, 2 and 3 of 3 new replicas updated and old replicas pending termination, then reports successfully rolled out. The image is now 1.30.9-alpine-slim and the history shows revisions 1 and 2.](images/btb-ch11-40-rollout.png "One pod at a time: a new one starts and becomes ready before an old one is stopped.")](images/btb-ch11-40-rollout.png)

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl -n hg-day2 rollout undo deployment/hg-web
```

[![Terminal output of the rollback: deployment rolled back, the image is 1.30.8-alpine-slim again, the history shows revisions 2 and 3, and the recorder log is summarized as 60 lines with status 200 and one line with 000 at 02:31:04.](images/btb-ch11-41-rollback.png "Back on 1.30.8 with one command. And one line in the log that isn't a 200.")](images/btb-ch11-41-rollback.png)

Across the rollout and the rollback, 60 of 61 checks answered 200. One, at 02:31:04, got no answer inside two seconds. The rollout had started at 02:30:55, and `rollout status` reported success at 02:31:01. The namespace's events show the last old pod being told to stop about a second before that lost request. The rollback, half a minute later, dropped nothing.

I'm reporting that as measured because it's a real lesson. A rolling update never takes all pods down, but a single request can still be lost in the gap between a pod being told to stop and every load balancer and node in front of it learning that it's gone. The pod stops listening a moment before the last component stops sending. The usual fix is to give the old pod a few seconds to keep serving while it's being removed from rotation, with a short `preStop` sleep or proper connection draining in the application. I didn't go back and add it, so that's the fix on paper, not something I tested. Without it, "rolling" means "almost never drops a request", and the honest number here is 60 of 61.

### Quotas and Limits

A namespace without a quota can take the whole cluster. [quota-limits.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/day2-operations/quota-limits.yaml) caps `hg-day2` at five pods and sets default requests and limits for containers that don't declare any. Then I asked for six replicas.

[![Terminal output: the ResourceQuota hg-day2-quota with used and hard values, the Deployment hg-web at 5 of 6 replicas, and events stating pods are forbidden: exceeded quota hg-day2-quota, requested pods=1, used pods=5, limited pods=5.](images/btb-ch11-42-quota.png "Five of six. The sixth pod was refused, and the event says exactly why.")](images/btb-ch11-42-quota.png)

Notice where the failure shows up. The `kubectl scale` command succeeded. The Deployment simply never reached six, and the reason is in the namespace's events, not in the command's output. That pattern, where the request is accepted and the controller can't fulfil it, is most of Kubernetes troubleshooting.

### Reading Failures

Two deliberate mistakes, both common: a pod with an image tag that doesn't exist, and a claim that names a storage class that doesn't exist.

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl -n hg-day2 describe pod bad-image | tail -8
kubectl -n hg-day2 describe pvc no-such-class | tail -4
```

[![Terminal output: the pod bad-image is in ErrImagePull, with events showing the image pull failed with not found and then ImagePullBackOff. The claim no-such-class is Pending with the event storageclass hg-does-not-exist not found.](images/btb-ch11-46-troubleshoot.png "Neither object says Failed. One is backing off, one is Pending, and the events hold the reason.")](images/btb-ch11-46-troubleshoot.png)

The order I've settled on: `get` to see the state, `describe` to read the events, `logs` only when the container actually started. A pod that never pulled its image has no logs to read. When I was done, `kubectl delete namespace hg-day2` removed the Deployment, the quota, the broken objects and the temporary load balancer address in one step.

### A Read-Only Role

Not everyone who needs to look at the monitoring platform should be able to change it. [rbac-readonly.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/day2-operations/rbac-readonly.yaml) creates a service account and a Role that can get, list and watch pods, logs, Services and workloads in `hg-observability`. Secrets aren't in the list.

[![Terminal output: the service account, role and role binding are created. Five kubectl auth can-i checks as hg-viewer return yes for list pods, yes for get pods/log, no for get secrets, no for delete pods, and no for list pods in kube-system.](images/btb-ch11-43-rbac.png "Can read pods and logs. Can't read Secrets, can't delete, can't look in other namespaces.")](images/btb-ch11-43-rbac.png)

RBAC in Kubernetes only ever adds permissions. There is no deny rule. The role is safe because of what it leaves out.

### Network Policies

By default every pod in a cluster can reach every other pod. In `hg-observability` that means any pod, in any namespace, could open a connection to PostgreSQL. [network-policies.yaml](https://github.com/humbledgeeks/beyond-the-badge/blob/main/k8s/ch11-vks-day2/day2-operations/network-policies.yaml) changes that with six policies: one that denies all incoming traffic to the namespace, and five that allow the conversations the platform needs.

[![A map of the network policies in hg-observability. Lab users reach Grafana on 3000. Grafana reaches PostgreSQL on 5432 and Prometheus on 9090. Prometheus reaches kube-state-metrics on 8080 and NetApp Harvest on 12990. A test pod with no matching label reaches Grafana but times out against PostgreSQL and Prometheus.](images/btb-ch11-diagram-03-network-policies.png "Default deny, then one allow rule per conversation.")](images/btb-ch11-diagram-03-network-policies.png)

I tested it from a plain pod with no special labels, before and after.

[![Terminal output before the policies: from the test pod, PostgreSQL port 5432 is open, Prometheus port 80 is open and Grafana's health endpoint answers. Prometheus reports its targets up in six groups.](images/btb-ch11-44-netpol-before.png "Before: the test pod can reach the database. So could anything else.")](images/btb-ch11-44-netpol-before.png)

[![Terminal output after the policies: six network policies listed with their pod selectors. From the same test pod, PostgreSQL and Prometheus both report Connection timed out, and Grafana's health endpoint still answers with database ok.](images/btb-ch11-45-netpol-after.png "After: the same pod times out against PostgreSQL and Prometheus, and Grafana still answers.")](images/btb-ch11-45-netpol-after.png)

Then the check that matters more than the block: did I break anything? Grafana's health stayed ok, and Prometheus still had all 27 targets up, the same count as before. The policies restrict incoming traffic only. Outgoing traffic stays open, so DNS, the poller's connection to the array and Prometheus's scrapes of the nodes keep working. These policies are the one exercise I didn't clean up. They stay.

**Behind the scenes:** Kubernetes only stores a NetworkPolicy. The cluster's network plugin enforces it, which on VKS is Antrea. A policy on a cluster whose plugin doesn't enforce policies is a comment.

## Uptime Kuma: One More Real Application

**Why:** I wanted one more application that I'd use every day, deployed the plain way: a manifest, a volume and a Service, with no Helm.

[Uptime Kuma](https://github.com/louislam/uptime-kuma) is a self-hosted monitoring tool that answers one question well: is this thing up? It checks URLs, ports and hosts on a schedule and gives each a status, a response time graph and a history. It's a useful addition to the HumbledGeeks Solutions Lab because it's the quickest possible look at whether the services I depend on are answering. I'm not positioning it as a replacement for VCF Operations. VCF Operations is where the health, capacity and lifecycle of the platform live. Uptime Kuma is a simple external view, and here it's also a good example of an application on VKS that talks to services both inside and outside the cluster.

### The Deployment

Two files, in [k8s/ch11-vks-day2/uptime-kuma](https://github.com/humbledgeeks/beyond-the-badge/tree/main/k8s/ch11-vks-day2/uptime-kuma): a namespace with a 10Gi claim, and a Deployment with a Service.

```yaml
# uptime-kuma/kuma.yaml (excerpt)
spec:
  replicas: 1
  strategy:
    type: Recreate
  template:
    spec:
      enableServiceLinks: false
      containers:
        - name: kuma
          image: louislam/uptime-kuma:2.5.3
          volumeMounts:
            - name: data
              mountPath: /app/data
```

Four choices in there are worth explaining:

- **One replica and `Recreate`.** Uptime Kuma is a single process on a SQLite database file. Two copies must never write to the same file. The default rolling strategy would start a new pod before stopping the old one, and with a ReadWriteOnce volume that either fails or, worse, works. `Recreate` stops the old pod first. The price is a short outage on every restart, and I'll put a number on that below.
- **A `baseline` namespace.** The image runs as root, which the restricted level refuses. It needs nothing from the host, so baseline is enough.
- **The Service is called `kuma-web`, not `uptime-kuma`.** Kubernetes injects environment variables named after every Service in the namespace. A Service called `uptime-kuma` produces a variable `UPTIME_KUMA_PORT`, which the application reads as its own port setting and fails to start on. `enableServiceLinks: false` switches the injection off as well.
- **A block volume, not an NFS mount.** SQLite and network file systems don't get along, and the project says not to put its data directory on NFS. My datastore is NFS, but as Chapter 10 showed, the pod never sees that. It gets a virtual disk with a local file system.

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl apply -f uptime-kuma/namespace-and-volume.yaml
kubectl apply --dry-run=server -f uptime-kuma/kuma.yaml
kubectl apply -f uptime-kuma/kuma.yaml
kubectl -n hg-uptime-kuma get deploy,pods,svc,pvc -o wide
kubectl -n hg-uptime-kuma exec deploy/kuma -- df -hT /app/data
```

[![Terminal output: the Deployment kuma is 1 of 1 with image louislam/uptime-kuma:2.5.3, the Service kuma-web is a LoadBalancer with external address 10.103.50.12 on port 3001, the claim kuma-data is Bound to a 10Gi volume from hg-nfs-a300, df shows /dev/sdc as ext4 with 9.8G mounted at /app/data, and an HTTP request to the address returns 302.](images/btb-ch11-47-kuma-deployed.png "Running, with an NSX address, on a CSI block volume formatted as ext4.")](images/btb-ch11-47-kuma-deployed.png)

NSX handed out 10.103.50.12, the address the temporary NGINX Service had released earlier. For the name and the certificate I repeated the Grafana steps: a DNS record `kuma.humbledgeeks.com` pointing at the reverse proxy, and a proxy host forwarding to the Service address on port 3001 with the same wildcard certificate. WebSockets have to be on for this one. The Uptime Kuma interface is a live socket, and without it the page loads and never updates. As with Grafana, the name exists only on the lab's internal DNS. Nothing here is exposed to the internet.

[![Uptime Kuma's empty dashboard in a browser at https://kuma.humbledgeeks.com/dashboard, with zero monitors.](images/btb-ch11-48-kuma-https.png "A brand new Uptime Kuma on VKS, by name, over HTTPS.")](images/btb-ch11-48-kuma-https.png)

### Monitors Inside and Outside the Cluster

I set up five monitors, each checking every 60 seconds:

| Monitor | What it checks | Where the target is |
|---|---|---|
| Grafana | `https://grafana.humbledgeeks.com/api/health` | Out of the cluster, through the proxy and back in through NSX |
| Grafana (in-cluster Service) | `http://grafana.hg-observability.svc/api/health` | Inside the cluster, by Service name |
| Management domain vCenter | Its web interface over HTTPS | Outside the cluster, in the lab |
| Workload domain vCenter | Its web interface over HTTPS | Outside the cluster, in the lab |
| NetApp AFF A300 | Its HTTPS management name | Outside the cluster, in the lab |

[![Uptime Kuma with five monitors, all Up at 100%: the AFF A300 management name, the management vCenter, Grafana, Grafana (in-cluster Service) and the workload domain vCenter. The selected monitor shows a 49 ms response.](images/btb-ch11-49-kuma-monitors.png "Five monitors, five green. Two of them are the same Grafana seen from two directions.")](images/btb-ch11-49-kuma-monitors.png)

The two Grafana monitors are the pair I find most useful. The first takes the path a user takes: DNS, the proxy, the NSX load balancer, a node, a pod. The second goes straight to the Service inside the cluster. If the first goes red and the second stays green, Grafana is fine and the problem is in front of it. That's a diagnosis from two rows on a status page.

They also show the two kinds of name resolution a pod has. `grafana.hg-observability.svc` is answered by the cluster's own DNS. The lab names are passed on to my lab DNS servers. And they show the network policies from the last section doing what they were written to do: Uptime Kuma lives in a different namespace, and it can reach Grafana on port 3000 because that's the one door I left open.

The outbound checks to vCenter and the array leave the cluster through the namespace's NAT address, the same path I proved with a test pod in Chapter 10.

### Deleting the Pod

Day 2 validation for a stateful, single replica application comes down to one question: if the pod dies, what do I lose? I counted the rows in the database, deleted the pod and counted again.

```bash
# hg-vlan18-01, context hg-vks-cl01:hg-vks-cl01
kubectl -n hg-uptime-kuma delete pod -l app.kubernetes.io/name=kuma
kubectl -n hg-uptime-kuma rollout status deployment/kuma --timeout=300s
kubectl -n hg-uptime-kuma get pods,pvc -o wide
```

[![Terminal output: before the delete, the database holds 5 monitors and 24 heartbeats. The pod is deleted and a new pod with a different name is Running on a different worker 57 seconds later. The claim kuma-data is still Bound to the same volume. After the delete the database holds 5 monitors and 29 heartbeats.](images/btb-ch11-50-kuma-pod-recreated.png "A new pod on a different worker, the same volume, five monitors before and after.")](images/btb-ch11-50-kuma-pod-recreated.png)

The replacement pod landed on a different worker node. That detail is easy to read past. The volume was detached from one VM and attached to another, and the application found its database where it left it. The heartbeat count went from 24 to 29, so it was already recording new checks.

[![Uptime Kuma after the restart: five monitors Up, and the selected monitor's response time graph running continuously from 20:23 to 20:41.](images/btb-ch11-51-kuma-history.png "The configuration and the history from before the delete are both still there.")](images/btb-ch11-51-kuma-history.png)

Here's the number I promised: the new pod was Ready 57 seconds after the delete, and for that time the page was not reachable. One replica with `Recreate` means a restart is an outage, and so is a node failure or a cluster update. For a status page in a lab, under a minute is fine. It's still a different class of availability from the three Grafana pods, and it should be a decision, not a surprise.

## Chapter 11 Results

[![The lab at the end of Chapter 11. Access through NGINX Proxy Manager for Grafana and Uptime Kuma, 45 of 256 external addresses in use. hg-vks-cl01 with Grafana, PostgreSQL, Prometheus, NetApp Harvest, node exporter, kube-state-metrics, Uptime Kuma and its guard rails. hg-vks-doom with the demons and KubeDOOM. A storage row from three claims through vSphere CSI and container volumes to the NFS datastores and ONTAP volumes on the AFF A300, and back to Grafana.](images/btb-ch11-diagram-04-what-remains.png "What remains operational at the end of the chapter.")](images/btb-ch11-diagram-04-what-remains.png)

Everything below was checked at the end, after the exercises, not as each piece went in.

[![Terminal output: helm list shows three releases deployed, grafana 15.7.0, harvest 26.11.0 and prometheus 31.3.3. The pods in the three hg namespaces are all Running with zero restarts: six node exporters, three Grafana pods, the Harvest poller, hg-postgres-0, kube-state-metrics, the Prometheus server and Uptime Kuma.](images/btb-ch11-52-final-state.png "Three Helm releases and fourteen pods, all Running with zero restarts.")](images/btb-ch11-52-final-state.png)

[![Terminal output: three claims Bound, 10Gi for PostgreSQL, 20Gi for Prometheus and 10Gi for Uptime Kuma. Two LoadBalancer Services, grafana on 10.103.50.11 and kuma-web on 10.103.50.12. The namespaces hg-node-exporter labelled privileged, hg-observability with no extra label, and hg-uptime-kuma labelled baseline.](images/btb-ch11-53-final-state-storage.png "Three volumes, two load balancer addresses, three namespaces.")](images/btb-ch11-53-final-state-storage.png)

| Area | Result |
|---|---|
| `hg-vks-cl01` | Six nodes Ready on v1.35.11, not updated in this chapter |
| Helm releases | `grafana`, `prometheus` and `harvest`, all deployed |
| Pods | All Running, zero restarts |
| Storage | Three claims Bound, 40Gi requested. vCenter reports no reclaimable volumes |
| Access | Grafana and Uptime Kuma by name over HTTPS. PostgreSQL, Prometheus and Harvest internal only |
| Prometheus | 27 targets up, including the AFF A300 through Harvest |
| NetApp | 44 Harvest dashboards with live data from one array. Two configuration changes on the A300: a verifiable management certificate and a read-only account |
| Guard rails | Six network policies, a read-only role, pod security set per namespace |
| `hg-vks-doom` | One control plane and three workers on v1.36.7, scaled and updated in this chapter |
| Cleaned up | The `hg-day2` namespace and its load balancer address, test pods, the dashboard import Job and its token |

And the measured availability results, in one place:

| Test | What the client saw |
|---|---|
| Grafana scaled from 1 to 3, then one pod deleted | 339 of 339 checks through the load balancer answered 200 |
| PostgreSQL pod deleted behind three Grafana replicas | 94 of 112 answered 200. 18 answered 503, over 18 seconds, and it recovered without action |
| NGINX rolling update and rollback | 60 of 61 answered 200. One request got no answer as the last old pod stopped |
| Uptime Kuma pod deleted | Unreachable for under a minute. All monitors and history kept |

I kept `hg-vks-doom`. The plan was to delete it at the end, and then I thought about how often someone asks to see DOOM kill pods. It costs four small VMs and two addresses, and it's the cluster I can scale, update and break without thinking twice.

[![NSX Manager IP Address Blocks list at the end of the chapter. The external block vpc-external-10.103.50.0-24 shows 17.58% overall usage.](images/btb-ch11-54-nsx-ip-blocks-after.png "The external block afterwards: 45 of 256 addresses in use.")](images/btb-ch11-54-nsx-ip-blocks-after.png)

Four more addresses than at the end of Chapter 10: the API of `hg-vks-doom`, the `demons-web` Service, Grafana and Uptime Kuma. One address per cluster and one per LoadBalancer Service. That's the budget to plan with.

## Certification Corner

Here's where this chapter's work meets the exam guides, without claiming more than I actually did.

In the [VCAP VCF vSphere Kubernetes Service exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide):

- Objective 1.2 covers Kubernetes architecture, networking, storage, service mesh and Helm. Here: Deployments, a StatefulSet, a DaemonSet, Services of two types and three Helm releases with upgrades and history. No service mesh.
- Objectives 2.3 and 4.11 cover storage policies, dynamic volumes and expansion. Here: claims on both binding modes, a volume traced to the array and an online expansion from 5Gi to 10Gi. Snapshots weren't part of this chapter.
- Objective 2.6 is the CNI and securing clusters. Here: Antrea enforcing Kubernetes network policies, and pod security levels per namespace. TLS ends at a proxy outside the cluster, so I'm not claiming certificate management.
- Objectives 4.5 and 4.14 cover provisioning, scaling and deleting clusters, and editing cluster YAML. Here: a second cluster created and its worker pool scaled by editing the file. I didn't delete it.
- Objective 4.6 is rolling updates and configuration changes to clusters. Here: one minor version update on `hg-vks-doom`, after reading the supported path from the cluster.
- Objective 4.12 is workload deployment models. Here, in part: stateless and stateful workloads with LoadBalancer Services. Ingress and a private registry are still ahead.
- Objectives 5.1 and 5.2 cover troubleshooting clusters, namespaces, storage and networking. Here, in part: a claim that can't bind, an image that can't be pulled and a quota rejection, each read from events inside a workload cluster. Nothing in this chapter went wrong at the Supervisor or provisioning level.
- Objective 5.5 is optimizing with monitoring and scaling. Here, in part: the monitoring half, and manual scaling. No autoscaler.

In the [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide), objective 4.32 carries the same title as VKS 4.6, updating VKS clusters through rolling updates and configuration changes, and the same work applies.

Not every exercise in this chapter is a listed objective. Harvest, Grafana and Uptime Kuma aren't on any blueprint. They're here because operating real applications is how the listed objectives stopped being abstract for me. The exams are written against VCF 9.0 and I'm running 9.1.2, so go back to the exam guide and the 9.0 documentation as well.

## Frequently Asked Questions

### What does "Day 2" mean for VKS?

Day 0 is design, Day 1 is deployment, Day 2 is everything after: scaling, updating, securing, monitoring and troubleshooting what's running. For VKS that's two layers. The cluster itself is operated through the Supervisor, and the workloads are operated with kubectl and Helm inside the cluster.

### Should a database run on Kubernetes?

It can, and a StatefulSet with a persistent volume keeps its data across pod restarts. What a single pod doesn't give you is availability or backup. In my test, deleting the one PostgreSQL pod meant 18 seconds of errors from the application in front of it. See [One database behind three replicas](#one-database-behind-three-replicas).

### Do three replicas mean high availability?

Only for the tier that's replicated. Three Grafana pods survived the loss of one with no failed checks. The same three pods all failed together when their single database was gone.

### Can NetApp Harvest run with a read-only ONTAP account?

Yes, and it should. Harvest documents a least-privilege REST role. Mine can only read, only over the REST API, and the connection verifies the array's certificate. Creating that account and replacing the management certificate were the two changes I made on the array. See [NetApp Harvest and the AFF A300](#netapp-harvest-and-the-aff-a300).

### Do I need the Prometheus Operator?

Not for this. The plain community chart with a values file was enough for one cluster. The Harvest chart assumes the operator for scraping, and a small Service plus one scrape job replaced that.

### Why does each LoadBalancer Service use an NSX address?

Because that's what the type means on VKS with VPC networking: NSX creates a virtual server with an address from the external block. Grafana, Uptime Kuma and the demons Service each have one. Everything else is a ClusterIP, which keeps it off the lab network but not away from other pods. That part is the network policies' job. An ingress controller would let many applications share one address, and that's a later chapter.

### Why not expose KubeDOOM's VNC port with a load balancer?

Its password is public, and its service account can delete pods. The VNC Service is a ClusterIP, so nothing outside the cluster can connect to it directly. It takes a port forward, which needs a login to the cluster. A ClusterIP doesn't hide it from other pods in that cluster, which is one more reason the game has a cluster to itself. The `demons-web` Service is the only LoadBalancer there. See [What I changed in the published manifest](#what-i-changed-in-the-published-manifest).

### Can I skip a Kubernetes minor version when updating a VKS cluster?

No. One minor version at a time. The cluster's `UpdatesAvailable` condition lists the releases it can move to, so ask it before you edit the file.

## Lessons Learned

- **Measure, don't assume.** A one line script and a log turned "it should stay up" into 339 of 339, 94 of 112 and 60 of 61. Three different answers to what sounds like one question.
- **Replicas protect the tier they're in.** The database behind them is its own problem.
- **Put state in one place on purpose.** Grafana with its state in PostgreSQL scales with a number. Uptime Kuma with a SQLite file doesn't, and that's fine as long as it's a decision.
- **Keep the exception small.** One privileged namespace with one DaemonSet in it is easy to explain. A relaxed cluster isn't.
- **Give monitoring its own account and a certificate it can check.** Read-only and verified cost me an hour. The alternative is an admin password crossing the network every minute.
- **The request succeeding doesn't mean it happened.** Quota rejections, image pulls and unbound claims all show up in events, not in the command's output.
- **Test what you allowed, then test what you didn't break.** The blocked connection proves the policy. Twenty-seven targets still up proves I can keep it.
- **Diff before apply, especially on a cluster object.** One changed line is what I expected to see, and seeing it is the point.
- **Service names matter.** One collision between a Service name and an application's environment variable is enough to stop a pod from starting.
- **A pod's view and the array's view are different numbers.** The kubelet knows one volume. ONTAP knows the datastore. Having both in one Grafana is what makes them useful.

## Technical References and Further Reading

**Broadcom and VMware**

- [Managing VKS Clusters at Scale: Improvements in VCF 9.1](https://blogs.vmware.com/cloud-foundation/2026/09/30/managing-vks-clusters-at-scale-improvements-in-vcf-9-1/)
- [Configure Pod Security for VKS Releases 1.25 and Later (Broadcom TechDocs, 9.0)](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-0/managing-vsphere-kuberenetes-service-clusters-and-workloads/managing-security-for-tkg-service-clusters/configure-psa-for-tkr-1-25-and-later.html)
- [VKS 3.7.0 API Reference, cluster.x-k8s.io/v1beta2 (Broadcom Developer Portal)](https://developer.broadcom.com/xapis/vmware-vsphere-kubernetes-service/3.7.0/api-docs.html#cluster.x-k8s.io-v1beta2)
- [William Lam: MS-A2 VCF 9.0 Lab, Configuring vSphere Kubernetes Service](https://williamlam.com/2025/08/ms-a2-vcf-9-0-lab-configuring-vsphere-kubernetes-service-vks.html)
- [VCAP VCF vSphere Kubernetes Service exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)
- [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide)

**Kubernetes and Helm**

- [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/), [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/) and [DaemonSets](https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/)
- [Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)
- [Network Policies](https://kubernetes.io/docs/concepts/services-networking/network-policies/)
- [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Resource Quotas](https://kubernetes.io/docs/concepts/policy/resource-quotas/)
- [Helm documentation](https://helm.sh/docs/) and the [helm install reference](https://helm.sh/docs/helm/helm_install/)

**The applications**

- [storax/kubedoom](https://github.com/storax/kubedoom)
- [Official PostgreSQL image notes](https://hub.docker.com/_/postgres)
- [Grafana: set up for high availability](https://grafana.com/docs/grafana/latest/setup-grafana/set-up-for-high-availability/) and [alerting high availability](https://grafana.com/docs/grafana/latest/alerting/set-up/configure-high-availability/)
- [Grafana community Helm chart](https://github.com/grafana-community/helm-charts/tree/main/charts/grafana)
- [Prometheus documentation](https://prometheus.io/docs/) and the [Prometheus community Helm chart](https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus)
- [dotdc Kubernetes dashboards for Grafana](https://github.com/dotdc/grafana-dashboards-kubernetes)
- [Uptime Kuma](https://github.com/louislam/uptime-kuma) and its [reverse proxy notes](https://github.com/louislam/uptime-kuma/wiki/Reverse-Proxy)

**NetApp**

- [NetApp Harvest documentation](https://netapp.github.io/harvest/latest/)
- [Harvest on Kubernetes](https://netapp.github.io/harvest/26.11/install/k8/)
- [Prepare an ONTAP cluster for Harvest, including the least-privilege REST role](https://netapp.github.io/harvest/26.11/prepare-cdot-clusters/)
- [Harvest REST collector](https://netapp.github.io/harvest/26.11/configure-rest/)
- [ONTAP documentation](https://docs.netapp.com/us-en/ontap/)

**From HumbledGeeks**

- [Chapter 9: Building the Network Foundation for VCF 9.1.2](https://humbledgeeks.com/vcf-9-1-2-nsx-networking-vds-vpc/)
- [Chapter 10: Deploying Supervisor and VKS on VCF 9.1.2](https://humbledgeeks.com/vcf-9-1-2-supervisor-vks-deployment/)
- [Running DOOM on Kubernetes: vSphere Kubernetes Service (VKS) on My FlexPod VCF 9.1](https://humbledgeeks.com/running-doom-on-kubernetes-vsphere-kubernetes-service-vks-on-my-flexpod-vcf-91/)
- [The manifests and Helm values for this chapter](https://github.com/humbledgeeks/beyond-the-badge/tree/main/k8s/ch11-vks-day2)

## Let's Learn Together

This week's study group topic is the gap between "deployed" and "operated".

When you put a new application on Kubernetes, what do you test before you call it done? Do you delete a pod on purpose? Do you measure what a client sees during a rollout, or trust that rolling means safe? And for the storage people: how far down can you trace a volume in your environment before the trail goes cold?

Join the conversation in the VCP-VCF-StudyGroup channel on Discord. It's informal and open to everyone. If you'd like to join, please reach out to me on LinkedIn.

## What's Next?

The platform from Chapter 10 now has something to do. It runs a monitoring stack that can see its own nodes, its own pods and the NetApp array underneath them, a status page that watches services inside and outside the cluster, and a second cluster where breaking things is the point. More important to me, I have numbers for how each of them behaves when something goes away.

Two things in this chapter were lab answers that I said I wouldn't call finished: every image came from a public registry, and TLS ended at a proxy outside the cluster. Next, I'll deal with both, with a private container registry on Harbor and certificates issued inside the cluster.

Back to the lab!

Technology never stops evolving, and neither should we.

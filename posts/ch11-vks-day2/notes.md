# Chapter 11 working notes

Not published. This file is in a public repository, so no passwords, keys or customer details here either.

Status 2026-12-28: lab build complete (every runbook step done except three that Allen dropped). `post.md` written from the validated results, with 54 screenshots, 4 diagrams, 5 artwork images and a six-panel preview image of real screenshots supplied by Allen, placed in a section "What We'll Be Building in Chapter 11" after the introduction. Final review refinements applied (wording only). WordPress draft 3156, not published. The subtitles on artwork 04 to 07 now read "as built" or "as tested" in the web copies; the originals are untouched in `originals/`.

Status 2026-12-27, revision 2: review refinements applied to the manifests and the runbook (see "Refinements" below). Still nothing applied in the lab.

Status 2026-12-27: plan approved by Allen. Manifests and Helm values written in `k8s/ch11-vks-day2/`, none applied yet. Step-by-step runbook in `lab/_private/chapter-11-steps.md`. Lab build not started. No `post.md` yet: the article is written after the build, from what was validated.

Target publication: Thursday, December 31, 2026. Draft only until Allen approves.

## Decisions (Allen, 2026-12-27)

- KubeDOOM runs on its own small cluster `hg-vks-doom`, which is also the cluster lifecycle lab. `hg-vks-cl01` is not used for it. Allen decided on 2026-12-28 to keep this cluster running as a demo: it is not deleted at the end of the chapter.
- One namespace `hg-observability` for PostgreSQL, Grafana, Prometheus and Harvest. The node exporter gets its own namespace because it needs host access.
- Grafana is reached over HTTPS through the existing reverse proxy in front of an NSX LoadBalancer address. cert-manager stays in Chapter 12.
- Uptime Kuma (Allen, 2026-12-28): a new application deployed on VKS. Dedicated namespace, one replica with Recreate, 10Gi volume, NSX LoadBalancer, DNS name and HTTPS, five monitors inside and outside the cluster, pod delete with data kept. Not positioned as a replacement for VCF Operations. No notification integrations.
- Harvest monitors the AFF A300 only, through a dedicated read-only REST account.
- No Harbor, Loki, Tempo or service mesh in this chapter.

## Refinements after review (Allen, 2026-12-27)

- KubeDOOM: the service account may only list and delete pods in the `demons` namespace (the project's source shows that is all pod mode does). The VNC port is not exposed: ClusterIP, port-forward and an SSH tunnel. The NSX load balancer is shown with the `demons-web` Service instead.
- Cluster edits are checked before they are applied: a file diff and `kubectl diff`. The context is in the shell prompt.
- The optional Kubernetes update runs only if the cluster's `UpdatesAvailable` condition and the release list confirm the path.
- PostgreSQL: a database administrator and a separate, ordinary `grafana` role that owns one database. Grafana never connects as a superuser.
- Harvest verifies the array's certificate (`use_insecure_tls: false`, `ca_cert`). Allen decided (2026-12-27) to replace the array's management certificate with one from the HumbledGeeks certificate authority that carries the management addresses as subject alternative names. No certificate, file or object name uses the word lab. The stopgap overlay stays in the repository only as a documented fallback.
- Storage mapping is read from the systems, link by link: claim, volume, Supervisor claim and volume, datastore, NFS server and folder, storage VM, ONTAP volume, aggregate, Harvest metric. Nothing assumed.
- The storage workload gets a baseline before and a check of the other workloads during.
- Three Grafana replicas are tested against the loss of the single PostgreSQL pod, and the measured result is what the article reports.
- Helm dry runs use `--hide-secret` and write to a folder only the operator can read. Pinned image tags and chart versions are checked by `validation/check-versions.sh` (all eight image tags found on 2026-12-27).

## Article requirements (Allen, 2026-12-27)

- Headline: Chapter 11: VCF 9.1.2 VKS Day 2 Operations, From Deployment to Real-World Applications. A substantial article is fine.
- Clickable table of contents. Descriptive captions. Commands easy to copy, each block naming where it runs. Official documentation links. Links to the manifests in this repository. Internal links to Chapters 9 and 10.
- Every section explains what is done, why, what Kubernetes does behind the scenes, and how it applies in an enterprise. Exercises are tied to published VCAP VKS objectives where they apply.
- Explain: StatefulSet versus Deployment; claims, storage classes and storage policies; how Kubernetes storage relates to vSphere CNS and the AFF A300; Grafana versus Prometheus; Kubernetes metrics versus infrastructure metrics; replicas versus availability; stateless components versus stateful backends.
- The AFF A300 integration is a highlight: read-only account, verified REST connection, Harvest, Prometheus scrape, dashboards with real capacity, IOPS, throughput and latency, and the claim-to-volume mapping.
- Uptime Kuma: explain what it provides and why it is useful in the lab, as one more practical application on VKS.
- A final architecture diagram of what stays running.
- Voice as in the earlier chapters.

## SEO

- Title: VMware VKS Day 2: Kubernetes Applications and Observability on VCF 9.1.2
- Slug: vcf-9-1-2-vks-day-2-kubernetes-observability
- Focus keyword: VMware VKS Day 2
- Meta description: VMware VKS Day 2 on VCF 9.1.2: KubeDOOM, PostgreSQL on persistent storage, Grafana, Prometheus, NetApp Harvest and Uptime Kuma on a real VKS cluster.
- Emphasis asked for in review: VCF 9.1.2, VKS Day 2 operations, Kubernetes, Grafana, Prometheus, NetApp Harvest
- Supporting terms, used naturally: VCF 9.1.2, vSphere Kubernetes Service, Kubernetes observability, Grafana, Prometheus, PostgreSQL, NetApp Harvest, persistent storage, vSphere CSI, NSX VPC, LoadBalancer, StatefulSet, Uptime Kuma
- Internal links: Chapter 9 (https://humbledgeeks.com/vcf-9-1-2-nsx-networking-vds-vpc/), Chapter 10 once it is live, the June DOOM article
- No SEO plugin on the site yet (open decision from Chapter 9)

## Artwork (supplied by Allen 2026-12-27)

Conceptual visuals, not evidence. Originals in `hero/` and `originals/`, web copies in `images/`. Placement, alt text and captions follow Allen's handoff.

| Web copy | Placement | Review against the approved design |
|---|---|---|
| `hero/btb-ch11-hero.jpg` | Featured and social image only | Fine |
| `images/btb-ch11-art-03-kubedoom-concept.jpg` | Opening of the KubeDOOM section | Fine. Caption says it is an illustration, not the game |
| `images/btb-ch11-art-04-observability-topology.jpg` | Opening of the observability section | Does not show the reverse proxy in front of the LoadBalancer |
| `images/btb-ch11-art-05-persistent-storage.jpg` | PostgreSQL section | Matches the design |
| `images/btb-ch11-art-06-grafana-scaling.jpg` | Grafana scaling exercise | Matches if Grafana runs three replicas |
| `images/btb-ch11-art-07-aff-a300-harvest-metrics.jpg` | Harvest section | Accurate, A300 only. Carries a vendor logo |
| `images/btb-ch11-preview-six-workloads-on-vks.png` | Section "What We'll Be Building in Chapter 11" | Supplied by Allen 2026-12-28. Six panels of actual screenshots from the build, 3840 by 3300. Original in `originals/09-applications-showcase.png` |

Two more supplied images (02 and 08) are not used in the article and are not in the repository.

## Versions pinned for the build (read from the projects 2026-12-27)

| Component | Version |
|---|---|
| Helm | 4.3.3 (3.22.2 as fallback) |
| KubeDOOM | ghcr.io/storax/kubedoom:0.6.0 |
| PostgreSQL | postgres:18.7 |
| Grafana | chart grafana-community/grafana 15.7.0, Grafana 13.4.1 |
| Prometheus | chart prometheus-community/prometheus 31.3.3, Prometheus 3.17.0 |
| NetApp Harvest | chart and image 26.11.0 |
| Uptime Kuma | louislam/uptime-kuma:2.5.3 |
| NGINX (temporary) | nginx/nginx-unprivileged 1.30.8-alpine-slim, then 1.30.9-alpine-slim |
| Helper images | busybox:1.37.0, curlimages/curl:8.24.0 |

## References (read 2026-12-27, to recheck against installed versions before citing)

- William Lam, MS-A2 VCF 9.0 Lab: Configuring vSphere Kubernetes Service: https://williamlam.com/2025/08/ms-a2-vcf-9-0-lab-configuring-vsphere-kubernetes-service-vks.html
- storax/kubedoom: https://github.com/storax/kubedoom
- Running DOOM on Kubernetes (HumbledGeeks, June 2026): https://humbledgeeks.com/running-doom-on-kubernetes-vsphere-kubernetes-service-vks-on-my-flexpod-vcf-91/
- Managing VKS clusters at scale in VCF 9.1: https://blogs.vmware.com/cloud-foundation/2026/09/30/managing-vks-clusters-at-scale-improvements-in-vcf-9-1/
- Pod security for VKS releases 1.25 and later (9.0 page): https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-service-administration-and-development/9-0/managing-vsphere-kuberenetes-service-clusters-and-workloads/managing-security-for-tkg-service-clusters/configure-psa-for-tkr-1-25-and-later.html
- Kubernetes: Deployments, StatefulSets, Persistent Volumes, Network Policies, Pod Security Standards, Resource Quotas (kubernetes.io/docs)
- Grafana high availability: https://grafana.com/docs/grafana/latest/setup-grafana/set-up-for-high-availability/
- Grafana alerting high availability: https://grafana.com/docs/grafana/latest/alerting/set-up/configure-high-availability/
- Grafana Helm chart: https://github.com/grafana-community/helm-charts/tree/main/charts/grafana
- Prometheus: https://prometheus.io/docs/ and https://github.com/prometheus-community/helm-charts/tree/main/charts/prometheus
- NetApp Harvest: https://netapp.github.io/harvest/latest/ , Kubernetes install https://netapp.github.io/harvest/26.11/install/k8/ , REST collector https://netapp.github.io/harvest/26.11/configure-rest/ , ONTAP account https://netapp.github.io/harvest/26.11/prepare-cdot-clusters/ , https://github.com/NetApp/harvest
- Uptime Kuma: https://github.com/louislam/uptime-kuma , Docker tags https://github.com/louislam/uptime-kuma/wiki/Docker-Tags , reverse proxy https://github.com/louislam/uptime-kuma/wiki/Reverse-Proxy , issue 741
- Helm: https://helm.sh/docs/
- Official postgres image notes: https://hub.docker.com/_/postgres
- ONTAP documentation: https://docs.netapp.com/us-en/ontap/ ; command reference for security certificate generate-csr, security certificate install, security ssl modify (docs.netapp.com/us-en/ontap-cli/)
- Helm install reference (dry run, hide-secret): https://helm.sh/docs/helm/helm_install/
- Kubernetes network policies: https://kubernetes.io/docs/concepts/services-networking/network-policies/
- VKS cluster updates (9.0 pages; no 9.1 version found): updating a cluster by editing the release, and verifying compatibility, under techdocs.broadcom.com "Updating VKS clusters". Rule: one minor version at a time
- Dashboards: https://github.com/dotdc/grafana-dashboards-kubernetes , Node Exporter Full (1860)

## Lab notes and ground truth

Only what was done and seen. The private runbook holds the step by step record.

- `hg-vks-doom`: Available about five minutes after the apply. Workers scaled 2 to 3 (file diff: one line; third worker Running at 71 s). Updated v1.35.11 to v1.36.7 in about eleven minutes after `UpdatesAvailable` listed that release. `hg-vks-cl01` not updated. Cluster kept.
- KubeDOOM: service account may delete pods in `demons` only (`auth can-i`: yes, no, no, no). VNC through port forward. Five pods shot, each replaced about a second later. NSX pool for `demons-web` had two members with two workers and eight pods.
- PostgreSQL: roles `hg_pgadmin` (superuser) and `grafana` (ordinary, owns one database). Pod delete: Running at 14 s, same volume, same three rows. Volume traced to `nfs_ds02`, `svm0`, `n2_aggr1`. Online expansion 5Gi to 10Gi, no restart. `pg_dump` and restore run once.
- Grafana: chart 15.7.0, app 13.4.1, state in PostgreSQL (92 tables owned by `grafana`), HTTPS through the reverse proxy. Hand-made dashboard survived a pod delete.
- Prometheus: chart 31.3.3, v3.17.0, node exporter in `hg-node-exporter` on the pod network, 27 targets up.
- Harvest: 26.11.0, verified TLS against the HumbledGeeks CA, read-only REST account, 42 + 2 dashboards. `nfs_ds02` over 30 minutes: 268 microseconds, 5.18 MB/s, 429 IOPS.
- Availability as measured: scale to three and one pod delete, 339 of 339 answered 200. PostgreSQL pod delete, 94 of 112 answered 200 and 18 answered 503 over 18 seconds. NGINX rollout and rollback, 60 of 61 answered 200.
- Quota, RBAC, staged failures and six network policies as described in the article. The policies stay.
- Uptime Kuma: 2.5.3, `kuma-web` on 10.103.50.12, ext4 on a CSI block volume, five monitors Up. Pod delete: new pod on another worker at 57 s, monitors 5 and 5, history kept.
- End state: three releases deployed, 14 pods Running with zero restarts, three claims Bound, external block at 45 of 256.

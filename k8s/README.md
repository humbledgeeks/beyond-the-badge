# Kubernetes examples

The manifests, Helm values and application code used in the Kubernetes chapters of [Beyond the Badge: A Knight's Journey](https://humbledgeeks.com). They are the files I applied in the HumbledGeeks Solutions Lab, kept here so you can reuse them.

| Folder | Chapter | What it holds |
|---|---|---|
| `ch10-supervisor-vks/` | 10: Deploying Supervisor and VKS on VCF 9.1.2 | The VKS cluster definition and a platform smoke test |
| `ch11-vks-day2/` | 11: VKS Day 2 Operations and Real-World Workloads | A small cluster with KubeDOOM, PostgreSQL, Helm values for Grafana, Prometheus and NetApp Harvest, Uptime Kuma, Day 2 exercises |
| `ch12-harbor/` | 12: Deploying Harbor in the HumbledGeeks Solutions Lab | Planned |

## Before you use them

- **Values marked `CHANGE ME` are specific to an environment.** Storage class names, Kubernetes release names, host names and network ranges come from my lab. Each file says how to find your own.
- **Each file says where it is applied.** A VKS cluster definition goes to the Supervisor. Application manifests go to the workload cluster.
- **Each file carries a status line.** "Not yet applied in the lab" means it was written from the documentation and has not been proven yet. I update the line once it has run.
- **Images are pinned to a version.** Nothing relies on `latest`.

## No secrets here

This repository is public. It never holds passwords, tokens, private keys, kubeconfig files or Kubernetes Secret manifests with real values. Where a Secret is needed, the folder has an `*.example.yaml` with placeholders, or the chapter shows the `kubectl create secret` command to type yourself.

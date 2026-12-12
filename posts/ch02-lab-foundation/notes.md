# Chapter 2 working notes

Not published. Target date: Tuesday, December 22, 2026.

Chapter 1 promised this: "I'll cover the underlying infrastructure, compute, networking, storage and my initial architecture and design decisions for the new VMware Cloud Foundation deployment."

Nothing below is written as fact for the new deployment until Allen confirms it.

## Proposed outline

Working title: "Beyond the Badge: A Knight's Journey | Chapter 2: [Allen to choose]"

1. Where we left off. One short recap of Chapter 1 and why the lab comes first.
2. The HumbleGeeks Solutions lab. What it is, where it came from, a photo or two.
3. Compute. What the VCF hosts run on.
4. Networking. The physical network, VLAN plan, and what VCF needs from it.
5. Storage. What is available and what each tier is used for.
6. The starting point. What is running today and why it is being torn down instead of reused.
7. The plan for the new deployment. Target version, management domain, workload domain, and the main design decisions with the reasoning behind each.
8. What I need to have ready before I deploy anything. DNS, NTP, IP addressing, certificates, licensing, software.
9. Certification corner. Which exam guide areas the planning work touches.
10. Study group topic and what's next (Chapter 3).

## What I need from Allen

Please fill in or correct. Short answers are fine. I will ask follow up questions.

### Hardware

- [ ] Compute: chassis, blade or server models, how many hosts, CPU and memory per host.
- [ ] Which hosts go to the management domain and which to the workload domain.
- [ ] Network: switch models, fabric interconnects, uplink speeds.
- [ ] Storage: which arrays, which protocols, what each is used for.
- [ ] Anything new or changed since the Zero to VCAP build.

### Design decisions

- [ ] Target VCF version for the redeploy, and why that one. (The three exams are written against VCF 9.0.)
- [ ] Management domain: how many hosts, which storage.
- [ ] Workload domain: how many hosts, which storage, its own vCenter or shared.
- [ ] NSX: shared or separate instance, edge cluster plan.
- [ ] VLAN and IP plan. Which values are fine to publish.
- [ ] Principal storage choice for each domain and the reason.
- [ ] Anything you are deliberately doing differently this time, and why.
- [ ] Anything you tried last time that you would not do again.

### Material

- [ ] A photo of the rack or the lab (optional but great for this chapter).
- [ ] An architecture diagram, even a hand sketch. I can turn a sketch into a clean diagram.
- [ ] Screenshots of the current environment before teardown, if you want a "before" picture.

Drop files into `posts/ch02-lab-foundation/_inbox/`.

## Starting point from the published Zero to VCAP posts (previous build, confirm each)

These come only from articles already public on HumbledGeeks.com. They describe the earlier build, not the new one.

| Item | From the published posts | Still true for the new build? |
|---|---|---|
| Platform | FlexPod style design: Cisco UCS with NetApp storage | |
| Compute | Cisco UCS 5108 chassis with B200 M5 blades | |
| Fabric | Cisco UCS 6332-16UP fabric interconnects | |
| Storage | NetApp ASA A30 over Fibre Channel; a NetApp AFF A300 also in the lab | |
| VCF version | VCF 9.1 | |
| Layout | Separate management and workload domains, workload domain with its own vCenter | |
| Workload domain storage | VMFS on Fibre Channel | |
| Kubernetes | Supervisor and VKS enabled in the workload domain | |

## Screenshot list

| File in `_inbox/` | What it shows | New name in `images/` | Caption | Anything sensitive? |
|---|---|---|---|---|

## Sources checked

| Claim in the article | Source |
|---|---|

## Open questions

- Chapter title.
- How much of the IP and VLAN plan to show.

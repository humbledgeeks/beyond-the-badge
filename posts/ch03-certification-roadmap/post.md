---
title: "Beyond the Badge: A Knight's Journey | Chapter 3: The Roadmap to Three VCAPs"
slug: beyond-the-badge-chapter-3-the-roadmap-to-three-vcaps
series: "Beyond the Badge: A Knight's Journey"
chapter: 3
author: Allen Johnson
publish_date: 2026-12-19
description: "What the three exams are, what they actually test, how the lab lines up with them and how I plan to study between now and May 1st, 2027."
categories:
  - Beyond the Badge
  - Certifications
tags:
  - Beyond the Badge
  - Broadcom Knight
  - VMware Cloud Foundation
  - VCF
  - VCAP
  - VKS
  - Certification
  - Study Group
hero: hero/btb-ch03-hero.png
wp_id: 2814
---

## Where We Left Off

In [Chapter 2](https://humbledgeeks.com/beyond-the-badge-chapter-2-back-to-the-lab-building-the-foundation/), I walked through the HumbledGeeks Solutions lab and the VMware Cloud Foundation 9.1.2 environment I'm planning to build on top of it.

Before I tear anything down, I want to talk about what all of this is working toward.

Three VCAPs. One Deadline.

So this chapter is the roadmap. What the three exams are, what they actually test, how the lab lines up with them and how I plan to study between now and May 1st, 2027.

## The Three Exams

Here's what I'm signing up for.

| Certification | Exam | Code |
|---|---|---|
| VCAP VCF Administrator | Advanced VMware Cloud Foundation 9 Administrator | 3V0-11.26 |
| VCAP VCF Operations | Advanced VMware Cloud Foundation 9 Operations | 3V0-22.25 |
| VCAP VKS | Advanced VMware Cloud Foundation 9 vSphere Kubernetes Service | 3V0-24.25 |

All three follow the same format: 60 questions, 135 minutes and a passing score of 300, delivered as a proctored exam through Pearson VUE.

Broadcom publishes an exam guide for each one, and that's where I started.

- [VCAP VCF Administrator exam guide](https://docs.broadcom.com/doc/vcap-admin-exam-guide)
- [VCAP VCF Operations exam guide](https://docs.broadcom.com/doc/VCAP-Operation-exam-guide)
- [VCAP VKS exam guide](https://docs.broadcom.com/doc/VMware-VCAP-VKS-exam-guide)

If you're preparing for any exam, read the exam guide first. It tells you exactly what you're expected to know.

## What the Exam Guides Told Me

Reading all three side by side, a few things stood out.

The Administrator exam is broad. It has 60 objectives, and every one of them is in the Deploy, Configure, and Operate section. They cover storage, vSphere, VCF Automation, Supervisor and VKS, VCF Operations and NSX. That's pretty much the entire platform.

The Operations exam is narrow and deep. It has 16 objectives, all of them inside VCF Operations, and each one comes with a detailed list of tasks. Capacity, cost, policies, dashboards, super metrics, logs, fleet management, licensing and compliance.

The VKS exam is the only one of the three that tests all five sections of the exam guide. That means architecture and design questions, and troubleshooting questions, on top of deploying and operating.

The other thing I noticed is how much the three overlap.

Thirteen of the Administrator objectives are VCF Operations tasks that show up again in the Operations exam guide. Five more carry the same titles as objectives in the VKS exam guide.

So the work I put into the Administrator exam is also my first pass at the other two.

[![Illustration titled Three Certifications, One Foundation. Three shields labeled VCAP VCF Administrator, VCAP VCF Operations and VCAP VKS stand above a glowing VMware Cloud Foundation platform marked Compute, Storage, Networking, Management, Automation and Kubernetes.](images/btb-ch03-01-three-certifications.png "Three certifications, one platform. The shields are my own artwork, not official certification badges.")](images/btb-ch03-01-three-certifications.png)

## Why This Order

My plan is to take the Administrator exam first, then Operations, then VKS.

Having already earned both my VCP VCF Administrator and VCP VCF Architect certifications, I have a solid understanding of the VMware Cloud Foundation platform. I've also had the opportunity to deploy both VMware vSphere Foundation and VMware Cloud Foundation several times, not only in my own lab but also in customer environments.

I decided to start with the VCAP VCF Administrator certification because it covers a broad range of technologies across the entire VCF platform. This allows me to build upon my existing knowledge while developing a deeper understanding of each component.

From there, I'll focus on VCF Operations and vSphere Kubernetes Service. With the overlap between the three exams, I can build upon what I've already learned rather than approaching each certification independently.

For me, this journey is about expanding my existing knowledge, strengthening my technical expertise and becoming a more well-rounded VMware Cloud Foundation professional.

## Mapping the Exams to the Lab

In Chapter 1, I said I wanted to go through the entire deployment process again rather than simply use my existing environment to prepare for the exams.

So I took every objective from all three exam guides and lined it up against the lab I'm about to build.

The mapping represents the dedicated VCF environment I'm planning to deploy. It does not represent all the capabilities of my Solutions Lab.

The numbers below are my preliminary estimates. They are not official exam weighting, and they don't mean I'm ready for the exam.

For the Administrator exam, 46 of the 60 objectives are things I should be able to work through hands-on in the lab. Five are partly covered.

That leaves nine, and eight of those nine are vSAN.

The storage objectives in the Administrator exam are almost entirely vSAN: deploying a vSAN cluster, stretched clusters, encryption, data protection and storage policies.

My dedicated VCF environment utilizes NetApp storage, providing both Fibre Channel and NFS connectivity.

I also have an existing vSAN environment in my Solutions Lab. However, since it is running production workloads, I have no intention of tearing it down or redeploying it as part of this journey.

For any vSAN related exam objectives that require hands-on practice, I have my Lab Builder environment, where I can deploy nested vSAN virtual labs on demand without impacting my existing infrastructure.

Having already earned my VCAP Storage certification during my Zero to VCAP journey, I can build upon that knowledge while dedicating more of my physical VCF lab environment to Operations, Automation, NSX and VKS.

For the VKS exam, 19 of the 33 objectives map to things I'll be building. Most of the rest are design objectives, or options I'm not planning to deploy, like zones across multiple clusters.

For the Operations exam, 9 of the 16 objectives are fully within reach of the lab, and five more are partly covered.

The full mapping is in the [project repository](https://github.com/humbledgeeks/beyond-the-badge/blob/main/certifications/lab-mapping.md) for anyone who wants to use it for their own planning.

I'd rather know where the gaps are now than find out in the exam.

## The Version Question

There's one more thing to keep in mind.

The three exams are written against VCF 9.0. My lab will be running 9.1.2.

I mentioned this in Chapter 2, and I'm sticking with it. I want the hands-on time on the newer release.

But it does mean I need to pay attention. As I work through each area, I'll document where 9.1.2 behaves differently from 9.0, so nobody ends up studying a 9.1.2 behavior for a 9.0 question. That includes me.

## Lessons From Zero to VCAP

One of the biggest things I learned during my Zero to VCAP journey was the importance of combining official training with hands-on experience.

Watching training videos and reading documentation are important, but actually deploying, configuring and troubleshooting the technology is where things really start to come together for me.

I also found that documenting my experiences through blogging helped reinforce what I was learning. Sharing that knowledge with the community made the journey even more rewarding.

## How I Plan to Study

Each exam guide lists the recommended training.

For the Administrator exam, that's the Advanced Configuration courses for VCF Storage, VCF Automation, VCF Operations, VCF Networking and VCF Compute, along with vSphere Kubernetes Service: Advanced Configuration.

For the Operations exam, it's the VCF Operations Advanced Design, Advanced Configuration and Advanced Troubleshooting courses.

For the VKS exam, it's the VKS Advanced Design, Advanced Configuration and Advanced Troubleshooting courses.

Through my Broadcom partner entitlement, I have access to the official Broadcom training videos and recommended learning paths for each certification.

I've made this certification journey a priority and plan to dedicate more than 20 hours per week to my studies. This includes professional development during my workday, as well as personal time outside of normal working hours.

As most seasoned engineers know, staying current with technology sometimes requires investing a little extra time after hours.

Technology never stops evolving, and neither should we.

[![Illustration titled The Knight's Study Desk. A knight's helmet and blue cloak sit on a desk with three monitors showing VCAP training, VMware Cloud Foundation and technical documentation, three books for the three VCAP exams, a study plan notepad with five unchecked items and a banner reading 20+ Hours Per Week.](images/btb-ch03-02-study-desk.png "The Knight's Study Desk. Training on one screen, documentation on the other and 20+ hours a week.")](images/btb-ch03-02-study-desk.png)

I want a consistent process, so here's the one I'm going to follow for every topic:

1. Review the official exam objectives.
2. Complete the recommended Broadcom training videos.
3. Reinforce the training through technical documentation.
4. Apply the knowledge through hands-on lab exercises.
5. Document and share experiences through the blog and Discord.
6. Assess knowledge, identify gaps and revisit weaker areas before taking the exam.

[![Illustration titled The Six-Step Learning Cycle. Six circles joined by arrows read: 1. Review objectives, 2. Complete training, 3. Read documentation, 4. Hands-on labs, 5. Document and share, 6. Assess and refine.](images/btb-ch03-03-learning-cycle.png "The Six-Step Learning Cycle. Once around for every topic.")](images/btb-ch03-03-learning-cycle.png)

Watching a course is the easy part. It's steps three through six where things actually stick.

And to be clear, I won't be using exam dumps. Not for myself and not in the study group. The exam guides, the official training, the product documentation and time in the lab are the plan.

The goal isn't simply to pass three exams by May 1st, 2027. It's to develop a deeper practical understanding of the entire VMware Cloud Foundation platform.

## The Timeline

Here are the dates I'm working toward.

- January 15, 2027: VCAP VCF Administrator
- February 15, 2027: VCAP VCF Operations
- March 15, 2027: VCAP VKS
- May 1, 2027: Final deadline

These are target dates, not scheduled exams. Nothing is booked yet.

[![Illustration titled The Certification Roadmap. A knight looks along a mountain path with three banners: January 15 VCAP VCF Administrator, February 15 VCAP VCF Operations and March 15 VCAP VKS, leading to a castle marked May 1 Final Deadline with a 47-Day Contingency. A banner reads Target Dates, Not Scheduled Exams.](images/btb-ch03-04-certification-roadmap.png "The certification roadmap. These are target dates, not scheduled exams.")](images/btb-ch03-04-certification-roadmap.png)

If everything goes to plan, that leaves 47 days between the last exam and my May 1st deadline.

One detail worth knowing if you're planning your own schedule: Broadcom's [retake policy](https://docs.broadcom.com/doc/vmw-certification-retake-policy) requires a seven calendar day wait after a failed attempt.

That doesn't sound like much, but with about a month between exams, a failed attempt costs me at least a week. That's what those 47 days are for.

And yes, I'll be rebuilding the lab while I study for the first one.

Is it a tight timeline? Absolutely!

## Certification Corner

This entire chapter is the Certification Corner, so I'll keep this short.

If you're working toward any of these exams, start with the official exam guide and go through it one objective at a time. Mark each one honestly: can do it, have seen it or brand new.

That list is your study plan.

## Let's Learn Together

That's also this week's study group topic: reading an exam guide and building a study plan.

Which exam are you working toward, and which objectives are you least comfortable with?

The study group lives in the VCP-VCF-StudyGroup channel on Discord.

The Discord community is informal and open to everyone.

I will not be hosting scheduled classes, formal training sessions or committing to teaching participants. My priority is completing my own certification journey while encouraging community collaboration.

[![Illustration titled The Knights' Roundtable. Knights in armor sit around a round table with laptops, a glowing VCF hologram in the middle and books labeled VCAP, VCF and VKS. The banner reads Study Together. Share Knowledge. Grow Together.](images/btb-ch03-05-roundtable.png "The Knights' Roundtable. Study together, share knowledge, grow together.")](images/btb-ch03-05-roundtable.png)

If you're interested in joining the study group, please reach out to me on LinkedIn.

## What's Next?

Now that the roadmap is on paper, it's time to get to work.

In the next article, I'll be tearing down my existing VMware Cloud Foundation environment. Before I do, I'll document what's there, capture what I need to keep and make sure the things that live outside of VCF stay up while everything else comes down.

Back to the lab!

Technology never stops evolving, and neither should we.

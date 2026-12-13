# Study group: Chapter 2, how would you design your VCF lab?

Week of: 2026-12-15
Goes with: Chapter 2, Back to the Lab: Building the Foundation
Status: Draft. Reading links still to be verified and added.

## This week's topic

Every VCF deployment starts long before the installer does. This week is about planning: what you have to work with, what VCF needs from it, and the decisions that are hard to change later.

## Discussion questions

1. What hardware or lab environment are you planning to use, and what is its biggest limitation?
2. Which decisions in a VCF design are easy to change after deployment, and which ones are you stuck with?
3. How are you planning storage for the management domain and for workloads, and why? Would you mix block and file storage?
4. One NSX instance shared across domains, or one per domain? What does each choice cost you?
5. What has caught you out in a deployment before that better planning would have prevented?

## Try it in your lab

Write a one page deployment plan for your own environment, whatever size it is. Include:

- hosts and what role each one plays
- networks and VLANs, with the purpose of each
- the names and addresses you will need, and where DNS and time come from
- your storage choice for each cluster and one sentence on why

A finished result is a plan someone else in the group could read and ask sensible questions about. Bring it to the call.

No lab at all yet? Do the same exercise for an imaginary four host environment. The thinking is the point.

## Recommended reading

- Official VCF design and deployment planning documentation (links to be added once verified)
- Chapter 2 of the series

## Knowledge check

Talk these through. There is no answer key, on purpose.

1. Why do name resolution and time synchronization have to be right before a deployment starts, and what tends to happen when they are not?
2. What is the purpose of separating a management domain from workload domains?
3. If you only had enough hosts for one cluster, what would you give up and what would you keep?
4. The exams are written against VCF 9.0. If your lab runs something newer, how do you keep track of what is different?

## Notes from the call

Themes and takeaways only. No names.

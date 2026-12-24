# Study group: Chapter 6, when is a new platform ready?

Week of: 2026-12-26
Goes with: Chapter 6 (VCF 9.1.2 Day 2, From Deployment to Operational Readiness)
Status: Draft.

## This week's topic

A deployment that finished and a platform you can rely on are two different things. This week is about the gap between them, and about the order you close it in.

## Discussion questions

1. What do you check first after a deployment, before you change anything?
2. Licensing, backups and directory sign-on all have to be done. Which comes first, and why?
3. Which VCF components are not covered by a file based backup, and what would you do about them?
4. How do you make sure a new sign-on setup can't lock you out?

## Try it in your lab

Write a readiness gate for an environment you know: ten checks, each with a result somebody else could verify. Then do three of them.

If you have an ESX host, test the vMotion network with a large ping that isn't allowed to fragment, and explain where the number 8972 comes from.

No lab? Draw the backup plan for one VCF instance: each component, the method, where the backup goes and what you need to restore it.

## Recommended reading

- [Component Backup and Restore of VMware Cloud Foundation](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/backup-and-restore-of-cloud-foundation.html)
- [Considerations and Prerequisites for VCF Single Sign-On](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/fleet-management/managing-identity-and-access-using-vcf-single-sign-on/what-is/points-to-consider-while-setting-up-vmware-cloud-foundation-sso.html)
- [Licensing](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/licensing.html)
- Chapter 6 of the series

## Knowledge check

Talk these through. There is no answer key, on purpose.

1. Why does an external SFTP server matter for restoring SDDC Manager?
2. What is the difference between embedded and instance mode for the identity broker?
3. Two hosts answer a normal ping but not a jumbo one. Where do you look, and in what order?

## Notes from the call

Themes and takeaways only. No names.

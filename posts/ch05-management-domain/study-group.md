# Study group: Chapter 5, deciding how much availability you really need

Week of: 2026-12-22
Goes with: Chapter 5 (Deploying VCF 9.1.2: A Fresh Management Domain Installation)
Status: Draft.

## This week's topic

The VCF Installer asks for a deployment model and a size early on, and both affect everything after them. This week is about what you gain from High Availability, what it costs in resources and how to decide between the two.

## Discussion questions

1. If you only had four hosts, would you pick Simple or High Availability, and what would change your mind?
2. Which components would you want to keep running through a host failure, and which ones can wait for vSphere HA to restart them?
3. Which default setting has caught you by surprise during a deployment, and how do you check for it now?
4. What do you verify before you open the wizard, and what do you leave for validation to catch?

## Try it in your lab

Write a one page sizing decision for an environment you know. List the hosts, the cores and the memory, pick a deployment model and a size, and explain what happens to each management component when one host fails.

If you have an ESXi host you can log in to, run `esxcfg-nics -e` and note which adapters support Enhanced Data Path.

A finished result is one page that someone else could read and either agree with or challenge.

No lab? Use the component sizes in the Chapter 5 screenshots and four hosts of your choice.

## Recommended reading

- [Deploy a New VCF Fleet or a New VCF Instance](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/deploy-a-new-vcf-fleet-or-a-new-vcf-instance.html)
- [NSX Manager and Control Plane Models](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/design/vmware-cloud-foundation-concepts/vcf-networking-management-and-control-plane.html)
- [Is my NIC supported with Enhanced Data Path (EDP) with VCF 9.0](https://williamlam.com/2025/06/is-my-nic-supported-with-enhanced-data-path-edp-with-vcf-9-0.html)
- [VCF Automation Models](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/design/vmware-cloud-foundation-concepts/vcf-automation-deployment-models.html)
- Chapter 5 of the series

## Knowledge check

Talk these through. There is no answer key, on purpose.

1. What does a three node NSX Manager cluster protect you from that a single appliance with vSphere HA does not?
2. What is the difference between centralized and distributed connectivity for a VPC, and what does each one need?
3. Why does the type of primary datastore deserve more thought than most of the other choices in the wizard?

## Notes from the call

Themes and takeaways only. No names.

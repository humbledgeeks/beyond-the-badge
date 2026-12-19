# Study group: Chapter 4, documenting an environment before you change it

Week of: 2026-12-29
Goes with: Chapter 4 (Tearing Down to Build Back Up)
Status: Draft.

## This week's topic

Before you rebuild anything, you have to know what you have. This week is about the unglamorous part: documenting, exporting and backing up an environment before changing it, and deciding what is worth keeping.

## Discussion questions

1. Think of an environment you look after. If it were gone tomorrow, which settings exist only in the running system and nowhere else?
2. What do you export or back up before a major change, and what did you learn to add to that list the hard way?
3. What has to stay up while everything around it is rebuilt, and how do you make sure it does?
4. Screenshots, exports or a written runbook: which do you actually go back to afterwards?

## Try it in your lab

Pick one system you can reach (a vCenter, a switch, a storage array, even a home router) and capture enough that you could rebuild its configuration from your notes alone. Then hand the notes to someone else, or reread them a day later, and see what is missing.

A finished result is one page that lists what you captured, where it is stored and what you found you could not export.

No lab? Use a VMware Hands-on Lab and document the environment it gives you before you touch it.

## Recommended reading

- [Preparing ESX Hosts for VCF or vSphere Foundation](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1/deployment/deploying-a-new-vmware-cloud-foundation-or-vmware-vsphere-foundation-private-cloud-/preparing-your-environment/preparing-esx-hosts-for-vmware-cloud-foundation-or-vmware-vsphere-foundation.html)
- [Remove VMFS Datastores](https://techdocs.broadcom.com/us/en/vmware-cis/vsphere/vsphere/9-1/vsphere-storage/working-with-datastores-in-vsphere-storage-environment/basic-administrative-operations-for-vsphere-datastores/remove-datastores.html)
- [Microsoft's DnsServer PowerShell module](https://learn.microsoft.com/en-us/powershell/module/dnsserver/?view=windowsserver2025-ps)
- Chapter 4 of the series

## Knowledge check

Talk these through. There is no answer key, on purpose.

1. Which VCF components keep their own backups, and where do those backups go?
2. Why does a service such as DNS or the directory need to live outside the environment it supports?
3. What is the difference between a configuration export and a backup you can restore from?

## Notes from the call

Themes and takeaways only. No names.

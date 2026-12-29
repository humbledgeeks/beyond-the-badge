# A management certificate Harvest can verify

Chapter 11. Status: applied in the lab, December 2026.

Harvest talks to the ONTAP REST API over HTTPS. Encryption alone does not tell it who is on the other end: for that it has to verify the certificate the cluster presents. Three things must be true:

1. the certificate is inside its validity period
2. it carries the address Harvest connects to as a subject alternative name (a DNS name or an IP address). A common name alone is not enough for current TLS clients
3. it is signed by a certificate authority Harvest has been told to trust (`ca_cert` in the poller)

A self-signed certificate created by ONTAP itself (`security certificate create`) has no subject alternative name, so it cannot pass. The route below has ONTAP generate a signing request with the names and addresses in it, a certificate authority you already run signs it, and ONTAP installs the result.

This changes the certificate the cluster and node management interfaces present. It does not touch data interfaces or any storage service. Anything that pinned the old certificate will see a new one.

Command reference: [security certificate generate-csr](https://docs.netapp.com/us-en/ontap-cli/security-certificate-generate-csr.html), [security certificate install](https://docs.netapp.com/us-en/ontap-cli/security-certificate-install.html), [security ssl modify](https://docs.netapp.com/us-en/ontap-cli/security-ssl-modify.html). Values in angle brackets are yours.

## 1. Look first

From any machine that reaches the management address:

```
echo | openssl s_client -connect <management address>:443 2>/dev/null | openssl x509 -noout -subject -issuer -dates -ext subjectAltName
```

On the cluster shell:

```
security ssl show
security certificate show -type server
```

Note the vserver name, the certificate authority and the serial number that `security ssl show` lists for the cluster. That is the way back.

## 2. Generate the signing request

```
security certificate generate-csr -common-name <cluster FQDN> -dns-name <cluster FQDN> -ipaddr <cluster management address>,<node 1 management address>,<node 2 management address> -security-strength 112 -hash-function SHA256
```

ONTAP prints a certificate request and a private key. Save the request to a file. Keep the private key somewhere safe until step 4 and nowhere afterwards: it never goes in a screenshot, a ticket or a repository.

## 3. Sign it

Submit the request to your certificate authority with a web server template and get the certificate back in Base64 (PEM) form, along with the authority's own certificate.

## 4. Install and activate

```
security certificate install -vserver <cluster vserver> -type server -cert-name <a name you will recognise>
```

Paste the certificate, then the private key, then answer `y` and paste the authority's certificate (and any intermediate), then `n`.

```
security certificate show -vserver <cluster vserver> -type server
security ssl modify -vserver <cluster vserver> -ca <certificate authority as shown> -serial <serial as shown> -server-enabled true
security ssl show
```

## 5. Verify from the outside

```
echo | openssl s_client -connect <management address>:443 -CAfile <authority certificate, PEM> -verify_ip <management address> 2>/dev/null | grep 'Verify return code'
```

`Verify return code: 0 (ok)` means the chain, the dates and the address all check out. That same authority certificate goes into the `ontap-ca` ConfigMap for Harvest (see values.yaml).

## The way back

```
security ssl modify -vserver <cluster vserver> -ca <previous authority> -serial <previous serial> -server-enabled true
```

# 4. Internal network

- **What is at risk:** VPN, Wi-Fi, service-to-service TLS, SSH and private certificates carry the same risks as areas 1 and 2.
- **Who moves first:** You and your network vendors
- **Action:** Now
- **NIST CSF 2.0:** PR.IR-01, PR.DS-02
- **ISO/IEC 27001:2022:** A.8.20, A.8.21, A.8.24

## Checks

- [ ] **4.1** Check your VPN, SD-WAN or SASE product for post-quantum key exchange (ML-KEM).

  **Impacted if** it is unsupported or not switched on. Ask the vendor which release adds it and whether it is on by default.

- [ ] **4.2** Check OpenSSH versions on servers and clients.

  **Impacted if** any is older than 9.0, the first release with post-quantum key exchange by default ([OpenSSH](https://www.openssh.org/pq.html)). Since 10.0 that default is ML-KEM. SSH keys of type RSA, ECDSA or Ed25519 are impacted on every version. OpenSSH 10.6 turned on a hybrid post-quantum key type, `ssh-mldsa44-ed25519`, to move to ([release announcement](https://openwall.com/lists/oss-security/2026/10/06/2)). Keys made with the experimental version in 10.4 or 10.5 must be made again.

- [ ] **4.3** Check Wi-Fi: WPA3 networks and certificate-based logins (802.1X).

  **Impacted if** you use either. WPA3's handshake relies on elliptic-curve math, and the post-quantum Wi-Fi standard is still being written ([IEEE 802.11bt](https://grouper.ieee.org/groups/802/11/Reports/tgbt_update.htm)). Keep sensitive traffic inside TLS or a VPN.

- [ ] **4.4** List internal certificate authorities and service-to-service certificates: Active Directory Certificate Services, mTLS, service mesh, Kubernetes, databases.

  **Impacted if** you run any. They issue RSA or EC certificates, and nobody else will migrate them for you. Active Directory Certificate Services can now issue ML-DSA certificates on Windows Server 2025, but only from a newly built CA ([Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/ml-dsa-overview)). Where post-quantum certificates are not possible yet, the NSA advisory says roots should use at least RSA 3072-bit or P-384, with RSA 2048 only where legacy systems need it ([NSA advisory](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)).

- [ ] **4.5** List long-lived keys: SSH host keys, deploy keys, root CA keys, API signing keys.

  **Impacted if** any has no owner and no rotation process. Those are the keys that get forgotten.

- [ ] **4.6** Check the IKEv2 settings of your IPsec tunnels, including site-to-site links to cloud providers and partners.

  **Impacted if** they use only classical Diffie-Hellman groups, as most do. Traffic recorded today could be read later. IKEv2 can add a post-quantum key exchange next to the classical one ([RFC 9370](https://www.rfc-editor.org/rfc/rfc9370.html)). The ML-KEM version of that is approved, but as of the review date not yet published as an RFC ([IETF](https://datatracker.ietf.org/doc/draft-ietf-ipsecme-ikev2-mlkem/)). Devices that cannot do this yet can mix a post-quantum preshared key into the exchange, at the cost of distributing those keys ([RFC 8784](https://www.rfc-editor.org/rfc/rfc8784.html)). Ask each vendor, including your cloud VPN gateway, which it supports.

---

Previous: [3. Login tokens and SSO](03-login-tokens-and-sso.md) · [All areas](../../README.md#impact-areas) · Next: [5. Stored data and backups](05-stored-data-and-backups.md)

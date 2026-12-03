# 1. Web traffic encryption

- **What is at risk:** Traffic recorded today could be decrypted later if the classical key exchange is broken.
- **Who moves first:** You: server, CDN or load balancer settings
- **Action:** Now
- **NIST CSF 2.0:** PR.DS-02
- **ISO/IEC 27001:2022:** A.5.14, A.8.24

## Checks

- [ ] **1.1** Open your site in Chrome, open DevTools, and read the key exchange in the Security panel (called Privacy and security in some versions).

  **Impacted if** it shows a classical group, such as X25519 or P-256. Clear if it shows a post-quantum one, such as X25519MLKEM768. Browsers offer X25519MLKEM768 ([Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)), so a server set up only for another group, such as SecP384r1MLKEM1024 for national security systems, can show a classical group here. Test that server with OpenSSL instead, and see 1.6.

- [ ] **1.2** Repeat for every public hostname: APIs, admin panels, staging, mobile backends.

  **Impacted if** any hostname bypasses your CDN or sits on an older load balancer. Some cloud load balancers need a post-quantum TLS policy chosen per listener. On AWS, existing listeners keep their classical policy until you change it, and listeners created from code default to a classical one ([AWS announcement](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls), [AWS policies](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html)).

- [ ] **1.3** If a CDN or proxy sits in front, check the connection from it to your origin server.

  **Impacted if** the origin runs a TLS library without ML-KEM, such as OpenSSL before 3.5. Cloudflare measured about 13% of origin servers supporting it in September 2026 ([Cloudflare](https://blog.cloudflare.com/automatic-key-exchange-for-origins/)).

- [ ] **1.4** Check the clients that are not browsers: mobile apps, scripts, server-to-server API calls.

  **Impacted if** they run on a runtime without ML-KEM. Both sides must support it. Cloudflare keeps a [support table](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/) by library and version.

- [ ] **1.5** Check whether any server still accepts TLS 1.2.

  **Impacted if** yes. Post-quantum key exchange exists only in TLS 1.3, and the IETF will not add it to TLS 1.2, so TLS 1.2 clients stay on classical crypto ([RFC 9851](https://www.rfc-editor.org/rfc/rfc9851.html)).

- [ ] **1.6** Confirm the post-quantum option you switch on is a hybrid at the strength you need, and roll it out in stages.

  **Clear if** it is a hybrid, at the right strength, and you tested it. A hybrid pairs a classical and a post-quantum algorithm and holds as long as either one does ([RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)). X25519MLKEM768 is the web default and fits most commercial systems. National security systems need ML-KEM-1024 under CNSA 2.0 ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). In TLS that is `SecP384r1MLKEM1024`, the only hybrid at that level, or `MLKEM1024` alone. The NSA advisory points to RFC 10024 where a hybrid is needed ([analysis](https://words.filippo.io/nsa-advisory/)). The larger handshake trips some old firewalls and servers, so test before enabling it everywhere ([Cloudflare](https://blog.cloudflare.com/automatic-key-exchange-for-origins/)).

---

Previous: [0. Inventory](00-inventory.md) · [All areas](../../README.md#impact-areas) · Next: [2. Website certificates](02-website-certificates.md)

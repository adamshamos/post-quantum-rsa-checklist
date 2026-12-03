# 2. Website certificates

- **What is at risk:** Certificates prove a site is yours using RSA or EC signatures. A break would let attackers impersonate it.
- **Who moves first:** Certificate authorities and browsers, then you
- **Action:** Prepare
- **NIST CSF 2.0:** PR.DS-02, PR.PS-01
- **ISO/IEC 27001:2022:** A.8.9, A.8.24

## Checks

- [ ] **2.1** Click the padlock on each hostname and read the certificate's public key type.

  **Impacted if** it is RSA or ECDSA. That covers practically every publicly trusted web certificate today. The NSA advisory flags "elliptic curves other than P-384 or P-521" ([NSA advisory](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF)). It names no curve, but as Filippo Valsorda notes, that covers the common P-256 ([analysis](https://words.filippo.io/nsa-advisory/)).

- [ ] **2.2** Check how certificates get renewed.

  **Impacted more if** renewal is manual. Automated renewal (ACME) lets you change key type quickly, and switch again when post-quantum certificates arrive. No public certificate authority issues them yet. Chrome plans to accept them in a new format, Merkle Tree Certificates, through a separate root store from 2027 ([Google](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/), [Cloudflare](https://blog.cloudflare.com/pq-ca-with-mtcs/)). Manual renewal is on its way out anyway: public certificates are limited to 200 days now, and to 47 days from 2029 ([CA/Browser Forum](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)).

- [ ] **2.3** Search your web and mobile apps for certificate pinning.

  **Impacted if** any app pins a certificate or public key. Pinned apps break when the server key changes, so they need an update first.

---

Previous: [1. Web traffic encryption](01-web-traffic-encryption.md) · [All areas](../../README.md#impact-areas) · Next: [3. Login tokens and SSO](03-login-tokens-and-sso.md)

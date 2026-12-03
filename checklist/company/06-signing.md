# 6. Signing: code, updates, documents

- **What is at risk:** Forged signatures would let attackers ship malicious updates or fake signed records under your name.
- **Who moves first:** You and your signing platforms
- **Action:** Prepare
- **NIST CSF 2.0:** PR.PS-02, PR.PS-06
- **ISO/IEC 27001:2022:** A.5.33, A.8.24, A.8.25

## Checks

- [ ] **6.1** List everything you sign: releases, installers, containers, packages, firmware, auto-updates.

  **Impacted if** you sign anything. Most signing uses RSA or EC today.

- [ ] **6.2** Check whether the verification key is built into products you already shipped.

  **Impacted heavily if** an update cannot change it. The NSA singles out firmware signing and hardware roots of trust because they are hard to change after purchase ([NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)).

- [ ] **6.3** List documents and records that depend on digital signatures: e-signed contracts, signed PDFs, invoices, audit logs, timestamps.

  **Impacted if** they must stay verifiable for years. If the algorithm breaks, a forged signature looks the same as a real one. Ask your e-signature provider how it will re-sign or timestamp old records.

- [ ] **6.4** List signing you depend on but do not control: app stores, package registries, operating system updates.

  **Impacted, but not yours to fix.** Track each platform's migration.

- [ ] **6.5** Choose the post-quantum algorithm each signing key from 6.1 will move to, and check that your signing system can hold it.

  **Impacted if** you have not chosen. ML-DSA is the general choice ([FIPS 204](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf)). For software and firmware, CNSA 2.0 approves the hash-based LMS and XMSS, in single-tree forms only ([NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final)) and also allows ML-DSA-87 ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). SLH-DSA is a hash-based option with much larger signatures, but not for national security systems, because CNSA 2.0 does not include it ([FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)). LMS and XMSS are stateful: reusing a one-time key breaks them, so they need a hardware module or signing service that tracks state, and backups that cannot roll it back. See [post-quantum algorithms at a glance](../algorithms.md).

---

Previous: [5. Stored data and backups](05-stored-data-and-backups.md) · [All areas](../../README.md#impact-areas) · Next: [7. Email and DNS](07-email-and-dns.md)

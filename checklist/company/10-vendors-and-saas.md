# 10. Vendors and SaaS

- **What is at risk:** Your data crosses their encryption, tokens and storage. Their gaps become yours.
- **Who moves first:** Vendors, pushed by you
- **Action:** Now
- **NIST CSF 2.0:** ID.AM-04, GV.SC-04, GV.SC-05, GV.SC-07
- **ISO/IEC 27001:2022:** A.5.19, A.5.20, A.5.21, A.5.22

## Checks

- [ ] **10.1** List vendors that store or process sensitive data: cloud, CRM, payroll, payments, support, analytics, AI tools.

  **Impacted if** any of them holds data that must stay secret for years. Start with those.

- [ ] **10.2** Ask each one two questions. Do your endpoints support post-quantum key exchange today? What is your date for post-quantum signatures?

  **Impacted if** a vendor has no answer or no date. In January 2026, CISA found that cloud and web products had largely added post-quantum key exchange but not yet post-quantum signatures ([CISA](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards)).

- [ ] **10.3** Check the API clients and SDKs you use to call them.

  **Impacted if** they run on TLS libraries without ML-KEM. A vendor's support only helps if your side can negotiate it too.

---

Previous: [9. Devices and embedded hardware](09-devices-and-embedded-hardware.md) · [All areas](../../README.md#impact-areas) · Next: [11. Crypto assets](11-crypto-assets.md)

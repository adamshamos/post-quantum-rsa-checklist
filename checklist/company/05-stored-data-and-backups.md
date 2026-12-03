# 5. Stored data and backups

- **What is at risk:** Data encrypted to an RSA or EC public key could be opened if that key breaks.
- **Who moves first:** You
- **Action:** Now
- **NIST CSF 2.0:** PR.DS-01, PR.DS-11
- **ISO/IEC 27001:2022:** A.8.13, A.8.24

## Checks

- [ ] **5.1** List data that must stay secret for years: customer records, contracts, health or financial data, source code, credentials.

  **Impacted if** any of it has crossed a network or sits in backups protected by RSA or EC. The NSA warns that adversaries are already collecting encrypted data to decrypt later ([NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)).

- [ ] **5.2** Check how backups and archives are encrypted.

  **Impacted if** they are encrypted to an RSA or EC public key, as most PGP setups are. Clear if they use AES-256 with a symmetric key kept in a key manager.

- [ ] **5.3** Check your key manager or HSM for asymmetric keys.

  **Impacted if** it holds RSA or EC keys for signing or key wrapping. Also confirm it supports ML-KEM and ML-DSA. HSM vendors are adding them through firmware ([Thales](https://cpl.thalesgroup.com/blog/encryption/luna-hsm-pqc-quantum-safe-encryption), [Entrust](https://www.entrust.com/company/newsroom/entrust-nshield-hsms-achieve-validation-from-nist-cryptographic-algorithm-validation-program)). If you need FIPS-validated cryptography, ask for the validation certificate too. Algorithm support alone is not validation.

- [ ] **5.4** Search your code for public-key encryption of fields, files or secrets: RSA-OAEP, ECIES, sealed secrets, client-side or end-to-end encryption.

  **Impacted if** you find any.

---

Previous: [4. Internal network](04-internal-network.md) · [All areas](../../README.md#impact-areas) · Next: [6. Signing: code, updates, documents](06-signing.md)

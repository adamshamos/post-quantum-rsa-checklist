# 11. Crypto assets

- **What is at risk:** Wallets are EC keys. A break would let attackers move funds, and transfers cannot be reversed.
- **Who moves first:** Each chain's developers, then every key holder
- **Action:** Track
- **NIST CSF 2.0:** ID.RA-01, PR.DS-01
- **ISO/IEC 27001:2022:** A.8.8, A.8.24

## Checks

- [ ] **11.1** Check whether the company holds crypto: treasury, payment wallets, customer custody.

  **Impacted if** yes. Wallets are EC keys, and a stolen transfer cannot be reversed.

- [ ] **11.2** Check whether any wallet reuses addresses, has spent from them before, or holds coins in Taproot addresses (starting `bc1p`).

  **Impacted more if** yes. On most Bitcoin addresses, spending reveals the public key. Taproot addresses show it from the start, with no spend needed. Sharing an extended public key (xpub) with a service also reveals public keys. An exposed public key is what an attacker needs ([BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)).

- [ ] **11.3** Ask your custodian or wallet provider for its migration plan.

  **Impacted if** it has none. Each chain must upgrade its own protocol, and holders must then move coins to new address types. Bitcoin's leading proposal, BIP-360 (Pay-to-Merkle-Root), is still a draft and does not yet add post-quantum signatures ([BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)). A second draft, BIP-361, would later restrict spending from old address types ([BIP-361](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki)).

---

Previous: [10. Vendors and SaaS](10-vendors-and-saas.md) · [All areas](../../README.md#impact-areas) · Next: [12. Compliance and contracts](12-compliance-and-contracts.md)

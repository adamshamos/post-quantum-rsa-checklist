# 12. Compliance and contracts

- **What is at risk:** Governments and standards bodies have set migration timelines, and they flow down to suppliers.
- **Who moves first:** You
- **Action:** Now
- **NIST CSF 2.0:** GV.OC-03, GV.SC-05
- **ISO/IEC 27001:2022:** A.5.31

## Checks

- [ ] **12.1** Check whether you run or supply U.S. national security systems, sell to federal agencies, or supply federal contractors.

  **Impacted if** yes. Each has its own dates: see [which deadlines apply to you](../../README.md#which-deadlines-apply-to-you). National security systems follow CNSA 2.0. From January 1, 2027, contracts must require that products used in them implement post-quantum cryptography or can be updated to ([NIAP](https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf)). Equipment that cannot support CNSA 2.0 is phased out by December 31, 2030, and CNSA 2.0 is required by December 31, 2031 unless an exception applies ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). For federal agencies, Executive Order 14412 and OMB memo M-26-15 set December 31, 2030 for post-quantum key exchange and December 31, 2031 for signatures, but only for high-value assets and high-impact systems ([White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/), [OMB](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf)). For contractors, the order calls for a rule with a December 31, 2030 date, which had not been proposed as of the review date. Read the current dates at the source.

- [ ] **12.2** If you supply national security systems, check which strength level you ship.

  **Impacted if** you only offer the web default. CNSA 2.0 asks for the highest parameter sets, ML-KEM-1024 and ML-DSA-87, which is stricter than the X25519MLKEM768 common on the web ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)).

- [ ] **12.3** Check which other regimes apply to you.

  **Impacted if** any does: the UK's [NCSC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines), the EU's [post-quantum roadmap](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography), or PCI DSS, whose requirement 12.3.3 has required an up-to-date inventory of the cipher suites and protocols in use, reviewed every year, since March 31, 2025 ([requirement text, PCI SSC slides](https://www.pcisecuritystandards.org/wp-content/uploads/2024/10/Day-1_T2_7_PCI-DSS-v4.0_FINAL.pdf)).

- [ ] **12.4** Search customer contracts and security questionnaires for cryptography clauses.

  **Impacted if** they reference NIST or FIPS standards. NIST's schedule to deprecate RSA and EC after 2030 and disallow them after 2035 then applies to you ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)).

- [ ] **12.5** Check whether customers have asked for your post-quantum plan.

  **Impacted if** you sell to other companies. You are a vendor on someone else's checklist, so have a short written answer ready.

---

Previous: [11. Crypto assets](11-crypto-assets.md) · [All areas](../../README.md#impact-areas) · Next: [13. Emergency plan](13-emergency-plan.md)

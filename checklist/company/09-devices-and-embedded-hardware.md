# 9. Devices and embedded hardware

- **What is at risk:** IoT, industrial gear, smart cards and TPMs have algorithms built in. Many can only be fixed by replacement.
- **Who moves first:** You and your hardware vendors
- **Action:** Prepare
- **NIST CSF 2.0:** ID.AM-01, ID.AM-08, PR.PS-03, PR.IR-01
- **ISO/IEC 27001:2022:** A.5.9, A.8.22, A.8.24

## Checks

- [ ] **9.1** List devices you ship or operate that hold their own keys or certificates: IoT, payment terminals, cameras, routers, industrial controllers.

  **Impacted if** you have any.

- [ ] **9.2** For each device type, check whether a remote update can change its cryptography, including the secure boot key.

  **Impacted heavily if** not. The fix is replacing the hardware, and the NSA tells operators to plan for that ([NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)).

- [ ] **9.3** Check how long each device stays in service.

  **Impacted heavily if** it will be in the field for many years. NIST will deprecate RSA and EC after 2030 and disallow them after 2035 in U.S. federal use ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)).

- [ ] **9.4** Check the TPMs and secure elements in servers, laptops and devices.

  **Impacted if** the chips predate post-quantum support. The TPM 2.0 specification added ML-KEM and ML-DSA only in March 2026, in its v185 release ([TCG](https://www.trustedcomputinggroup.org/news/new-computing-specification-implements-pqc-measures-to-protect-users-from-quantum-attacks)), so chips already in service generally predate it. Ask the manufacturer whether firmware can add them.

- [ ] **9.5** For each device from 9.2 that cannot be upgraded, set a replacement date and limit its exposure until then.

  **Impacted if** any has no replacement date. U.S. federal agencies must identify systems that cannot support post-quantum or hybrid cryptography and give them priority for replacement or decommissioning ([OMB](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf)). Until then, keep such devices off the internet and untrusted networks, and carry their traffic through a gateway or tunnel that supports post-quantum key exchange. That protects their traffic in transit, not their own keys and signatures.

---

Previous: [8. Passkeys and security keys](08-passkeys-and-security-keys.md) · [All areas](../../README.md#impact-areas) · Next: [10. Vendors and SaaS](10-vendors-and-saas.md)

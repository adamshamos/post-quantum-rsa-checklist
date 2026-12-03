# 13. Emergency plan

- **What is at risk:** If a working attack becomes public, you may need to rotate keys and switch algorithms fast.
- **Who moves first:** You
- **Action:** Now
- **NIST CSF 2.0:** ID.IM-04, RS.MA-01
- **ISO/IEC 27001:2022:** A.5.24, A.5.26, A.5.29

## Checks

- [ ] **13.1** Name who can order an emergency rotation of keys and certificates, and how to reach them.

  **Impacted if** nobody is named.

- [ ] **13.2** Time one rotation end to end: a TLS certificate, a token signing key, an SSH host key.

  **Impacted if** any of them needs a code release or a manual process nobody has practiced.

- [ ] **13.3** Check whether algorithms are set in configuration or hardcoded.

  **Impacted if** switching needs a rebuild. The group that reviewed the recent research advises building systems so schemes can be replaced quickly ([CIRG](https://cirg.org/statements/1/)).

- [ ] **13.4** Write down what you would switch off or lock down first if a working attack is published.

  **Impacted if** there is no list. Examples: force everyone to log in again, pause high-value signing, take exposed admin panels offline. One expert reading of the NSA advisory recommends planning for attacks that improve quickly ([analysis](https://words.filippo.io/nsa-advisory/)).

---

Previous: [12. Compliance and contracts](12-compliance-and-contracts.md) · [All areas](../../README.md#impact-areas) · Next: [What you can likely rule out](../not-impacted.md)

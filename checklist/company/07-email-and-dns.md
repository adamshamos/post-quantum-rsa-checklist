# 7. Email and DNS

- **What is at risk:** DKIM and DNSSEC sign with RSA or EC. Encrypted mail (S/MIME, PGP) can be recorded and read later.
- **Who moves first:** Mail and DNS providers. Post-quantum standards for encrypted mail are final, but DKIM and DNSSEC are still drafts
- **Action:** Track
- **NIST CSF 2.0:** PR.DS-02
- **ISO/IEC 27001:2022:** A.5.14, A.8.24

## Checks

- [ ] **7.1** Look up your DKIM record in DNS (`selector._domainkey.yourdomain.com`).

  **Impacted if** it shows `k=rsa`, `k=ed25519`, or no `k` tag, which means RSA ([RFC 6376](https://www.rfc-editor.org/rfc/rfc6376.html#section-3.6.1)). That covers nearly every domain. Post-quantum DKIM is still an IETF draft ([DKIM2](https://datatracker.ietf.org/doc/draft-ietf-dkim-dkim2-spec/)), so track it. If your key is 1024-bit, move to 2048-bit now ([RFC 8301](https://www.rfc-editor.org/rfc/rfc8301.html#section-3.2)).

- [ ] **7.2** Check whether your domains use DNSSEC.

  **Impacted if** yes. DNSSEC signs with RSA or elliptic-curve keys. A post-quantum algorithm, ML-DSA-44, now has a DNSSEC number and one large resolver checks it, but it is still a draft and no production-ready path exists yet ([Cloudflare](https://blog.cloudflare.com/post-quantum-dnssec-1111/), [Akamai](https://www.akamai.com/blog/security/pqc-migration-deadline-dns-estate)). Keep DNSSEC on and track it.

- [ ] **7.3** Check whether anyone uses S/MIME or PGP for encrypted mail.

  **Impacted if** yes. Encrypted mail recorded today could be opened later. Post-quantum versions of both are now standards ([RFC 9980](https://www.rfc-editor.org/info/rfc9980) for OpenPGP, [RFC 9936](https://www.rfc-editor.org/info/rfc9936) for S/MIME), so ask when your mail tools will support them.

- [ ] **7.4** Check what goes out by email that must stay secret for years: contracts, credentials, personal data.

  **Impacted if** any does. You cannot control how mail is encrypted between servers, so move the most sensitive exchanges to another channel.

---

Previous: [6. Signing: code, updates, documents](06-signing.md) · [All areas](../../README.md#impact-areas) · Next: [8. Passkeys and security keys](08-passkeys-and-security-keys.md)

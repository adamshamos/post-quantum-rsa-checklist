# Post-quantum algorithms at a glance

Post-quantum algorithms replace RSA and elliptic curves in two jobs: agreeing on keys, and signing. Symmetric encryption and hashes stay as they are ([what you can likely rule out](not-impacted.md)). Status is as of the last-reviewed date in the [README](../README.md).

## Key exchange and encryption

| Algorithm | Status | Where it fits |
| --- | --- | --- |
| ML-KEM | Standard: [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final), 2024 | The default. ML-KEM-768 inside a hybrid such as X25519MLKEM768. ML-KEM-1024 where CNSA 2.0 applies. |
| HQC | Selected by NIST in March 2025 as a backup to ML-KEM, built on different math ([NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption)). The standard is still being written, and no draft is out ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)). | Not ready to deploy. Track it. |

## Signatures

| Algorithm | Status | Where it fits |
| --- | --- | --- |
| ML-DSA | Standard: [FIPS 204](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf), 2024 | The default for certificates, tokens, code and documents. Signatures are 2.4 KB to 4.6 KB. ML-DSA-87 where CNSA 2.0 applies. |
| SLH-DSA | Standard: [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final), 2024 | Hash-based, so its security does not rest on lattices. Signatures are about 8 KB to 50 KB, which suits roots of trust and other keys that sign rarely. Not part of CNSA 2.0, so not for national security systems ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). |
| LMS and XMSS | Standard: [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final), 2020 | Hash-based and stateful. Approved by CNSA 2.0 for software and firmware signing, in their single-tree forms only: not the multi-tree HSS or XMSS^MT ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). Read the caution below first. |
| FN-DSA | Being written as FIPS 206, derived from Falcon. No draft is out ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)). | Not ready to deploy. Track it. |

**Stateful signatures need care.** Each LMS or XMSS one-time key may sign only once, and each key can make only a fixed number of signatures. A signer that reuses a one-time key, for example after restoring a backup or cloning a virtual machine, breaks the scheme's security. SP 800-208 therefore requires keys to be generated and used inside a hardware module that never exports them ([NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final)). NIST is revising that rule ([NIST](https://csrc.nist.gov/projects/stateful-hash-based-signatures)).

## Hybrids

A hybrid runs a classical and a post-quantum algorithm together and stays secure as long as either one holds ([RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)). The Cryptography Incident Review Group recommends hybrids that combine different kinds of math, at the highest security level each application can support ([CIRG](https://cirg.org/statements/1/)). Names to look for:

- **TLS:** `X25519MLKEM768`, `SecP256r1MLKEM768`, `SecP384r1MLKEM1024` ([RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)).
- **SSH:** `mlkem768x25519-sha256` and `sntrup761x25519-sha512` key exchange ([OpenSSH](https://www.openssh.org/pq.html)), and `ssh-mldsa44-ed25519` keys ([OpenSSH 10.6](https://openwall.com/lists/oss-security/2026/10/06/2)).
- **IPsec:** an additional ML-KEM key exchange in IKEv2 ([check 4.6](company/04-internal-network.md)).

## National security systems: CNSA 2.0

The NSA's suite for U.S. national security systems sets exact parameter sets: ML-KEM-1024, ML-DSA-87, single-tree LMS or XMSS for software and firmware signing, AES-256, and SHA-384 or SHA-512. ML-DSA-87 is also allowed for software and firmware signing. SLH-DSA is not in the suite ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). If you supply those systems, see [check 12.2](company/12-compliance-and-contracts.md).

## By area

| Area | Move to |
| --- | --- |
| [1. Web traffic encryption](company/01-web-traffic-encryption.md) | `X25519MLKEM768` now. `SecP384r1MLKEM1024` or `MLKEM1024` for national security systems. |
| [2. Website certificates](company/02-website-certificates.md) | Post-quantum certificates once certificate authorities and browsers support them. No public CA issues them yet. Automate renewal meanwhile. |
| [3. Login tokens and SSO](company/03-login-tokens-and-sso.md) | ML-DSA once your identity provider and token libraries support it. |
| [4. Internal network](company/04-internal-network.md) | Hybrid key exchange for TLS, SSH and IPsec now. `ssh-mldsa44-ed25519` keys on OpenSSH 10.6 or later. ML-DSA certificates from internal CAs where supported. |
| [5. Stored data and backups](company/05-stored-data-and-backups.md) | ML-KEM, in a hybrid where the tool offers one, or symmetric keys held in a key manager. |
| [6. Signing](company/06-signing.md) | ML-DSA. LMS or XMSS for firmware. SLH-DSA where signing is rare and size does not matter. |
| [7. Email and DNS](company/07-email-and-dns.md) | Post-quantum OpenPGP ([RFC 9980](https://www.rfc-editor.org/info/rfc9980)) and S/MIME ([RFC 9936](https://www.rfc-editor.org/info/rfc9936)) for encrypted mail. Track the drafts for DKIM and DNSSEC. |
| [8. Passkeys and security keys](company/08-passkeys-and-security-keys.md) | ML-DSA once authenticators support it. |

---

[Back to the overview](../README.md)

# Sources

The checklist cites its sources inline. This page collects them in one place. The build checks that the two match.

## The December 2026 announcements

- [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems, NSA, December 2, 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [Immediate Actions to Push Toward Post-Quantum, NSA advisory (PDF)](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF), read here through [Filippo Valsorda's analysis](https://words.filippo.io/nsa-advisory/)
- [Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities, ONCD, NSA and CISA, December 2, 2026](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- [Matthew Prince, Cloudflare CEO, reply on X, December 2026](https://x.com/eastdakota/status/2128333858798186982)
- [Joint statement on transition to post-quantum cryptography, eight technology companies, December 2, 2026](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- [Initial assessment of Anthropic's findings on lattice cryptography, Cryptography Incident Review Group, November 30, 2026](https://cirg.org/statements/1/)
- [Statement on recent post-quantum cryptography research, UK NCSC, December 1, 2026](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

## Standards and government timelines

- [NIST IR 8547, Transition to Post-Quantum Cryptography Standards, final, October 2026 (PDF)](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)
- [CNSA 2.0 FAQ, NSA (PDF)](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)
- [Executive Order 14412, Securing the Nation Against Advanced Cryptographic Attacks, White House, June 22, 2026](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB memo M-26-15, Execution of the Migration to Post-Quantum Cryptography, June 24, 2026 (PDF)](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf)
- [NIAP Policy Letter #33, post-quantum requirements in national security system contracts, August 2026 (PDF)](https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf)
- [Timelines for migration to post-quantum cryptography, UK NCSC](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)
- [A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography, EU Member States (NIS Cooperation Group), June 2025](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography)
- [PCI DSS requirement 12.3.3, quoted in a Swedbank case study, PCI SSC event slides, 2024 (PDF)](https://www.pcisecuritystandards.org/wp-content/uploads/2024/10/Day-1_T2_7_PCI-DSS-v4.0_FINAL.pdf)
- [Post-quantum product categories, CISA, January 2026](https://www.cisa.gov/resources-tools/resources/product-categories-technologies-use-post-quantum-cryptography-standards)

## Post-quantum algorithms

- [FIPS 203, ML-KEM, NIST](https://csrc.nist.gov/pubs/fips/203/final) and [FIPS 205, SLH-DSA, NIST](https://csrc.nist.gov/pubs/fips/205/final)
- [NIST SP 800-208, LMS and XMSS](https://csrc.nist.gov/pubs/sp/800/208/final) and [its revision in progress, NIST](https://csrc.nist.gov/projects/stateful-hash-based-signatures)
- [NIST selects HQC as a backup to ML-KEM, March 2025](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption)

## Inventory and scanning tools

- [CycloneDX cryptography bill of materials (CBOM)](https://cyclonedx.org/capabilities/cbom/), [CBOMkit](https://github.com/cbomkit/cbomkit) and [cdxgen](https://github.com/cdxgen/cdxgen)
- [testssl.sh](https://github.com/testssl/testssl.sh), [sslscan](https://github.com/rbsec/sslscan), [sslyze](https://github.com/nabla-c0d3/sslyze) and [ssh-audit](https://github.com/jtesta/ssh-audit)

## Web traffic, certificates and tokens

- [RFC 10024, X25519MLKEM768 hybrid key agreement for TLS 1.3](https://www.rfc-editor.org/rfc/rfc10024.html) and [RFC 9851, no post-quantum cryptography for TLS 1.2](https://www.rfc-editor.org/rfc/rfc9851.html)
- [Post-quantum key exchange to origin servers, Cloudflare, September 2026](https://blog.cloudflare.com/automatic-key-exchange-for-origins/) and [post-quantum support by browser and library, Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)
- [Post-quantum TLS on AWS load balancers, AWS, November 2025](https://aws.amazon.com/about-aws/whats-new/2025/11/network-load-balancers-post-quantum-key-exchange-tls) and [load balancer TLS policies, AWS](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/describe-ssl-policies.html)
- [Chrome's plan for post-quantum certificates, Google, February 2026](https://blog.google/security/cultivating-a-robust-and-efficient-quantum-safe-https/) and [a post-quantum CA with Merkle Tree Certificates, Cloudflare](https://blog.cloudflare.com/pq-ca-with-mtcs/)
- [Ballot SC-081v3, shorter certificate lifetimes, CA/Browser Forum, April 2025](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)
- [FIPS 204, ML-DSA signature standard, NIST (PDF)](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) and [RFC 6265, cookie size limits](https://www.rfc-editor.org/rfc/rfc6265.html#section-6.1)
- [Post-quantum OpenID Connect and JWT library support, OpenID Foundation, September 2026](https://openid.net/post-quantum-openid-connect/)

## Network, stored data and hardware

- [OpenSSH post-quantum page](https://www.openssh.org/pq.html) and [OpenSSH 10.6 release announcement, October 2026](https://openwall.com/lists/oss-security/2026/10/06/2)
- [RFC 9370, multiple key exchanges in IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html), [RFC 8784, post-quantum preshared keys in IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html) and [ML-KEM in IKEv2 draft, IETF](https://datatracker.ietf.org/doc/draft-ietf-ipsecme-ikev2-mlkem/)
- [IEEE 802.11bt post-quantum Wi-Fi task group](https://grouper.ieee.org/groups/802/11/Reports/tgbt_update.htm)
- [ML-DSA certificates in Active Directory Certificate Services, Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-cs/ml-dsa-overview)
- [Luna HSM post-quantum firmware, Thales](https://cpl.thalesgroup.com/blog/encryption/luna-hsm-pqc-quantum-safe-encryption) and [nShield HSM post-quantum algorithm validation, Entrust](https://www.entrust.com/company/newsroom/entrust-nshield-hsms-achieve-validation-from-nist-cryptographic-algorithm-validation-program)
- [TPM 2.0 specification adds ML-KEM and ML-DSA, Trusted Computing Group, March 2026](https://www.trustedcomputinggroup.org/news/new-computing-specification-implements-pqc-measures-to-protect-users-from-quantum-attacks)
- [YubiKey firmware overview, Yubico](https://docs.yubico.com/hardware/yubikey/yk-tech-manual/yk5-firmware-overview.html) and [post-quantum YubiKey beta, Yubico](https://www.yubico.com/pqc-beta-program)
- [Are passkeys quantum-safe?, Corbado](https://www.corbado.com/blog/are-passkeys-quantum-safe)

## Email and DNS

- [RFC 6376, DKIM key type default](https://www.rfc-editor.org/rfc/rfc6376.html#section-3.6.1) and [RFC 8301, DKIM key sizes](https://www.rfc-editor.org/rfc/rfc8301.html#section-3.2)
- [DKIM2 draft, IETF](https://datatracker.ietf.org/doc/draft-ietf-dkim-dkim2-spec/)
- [RFC 9980, post-quantum OpenPGP](https://www.rfc-editor.org/info/rfc9980) and [RFC 9936, ML-KEM in CMS for S/MIME](https://www.rfc-editor.org/info/rfc9936)
- [Post-quantum DNSSEC validation on 1.1.1.1, Cloudflare](https://blog.cloudflare.com/post-quantum-dnssec-1111/) and [DNSSEC migration status, Akamai](https://www.akamai.com/blog/security/pqc-migration-deadline-dns-estate)

## Crypto assets

- [BIP-360, Pay-to-Merkle-Root](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki) and [BIP-361, post-quantum migration and legacy signature sunset](https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki)

## Personal messaging

- [Signal PQXDH, September 2023](https://signal.org/blog/pqxdh/), [Signal SPQR, October 2025](https://signal.org/blog/spqr/) and [iMessage PQ3, Apple Security Research, February 2024](https://security.apple.com/blog/imessage-pq3/)

---

[Back to the overview](../README.md)

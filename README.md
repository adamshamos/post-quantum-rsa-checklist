# Post-Quantum Exposure Checklist: RSA and Elliptic Curves

Find where your systems depend on RSA and elliptic-curve cryptography, and what to migrate first, after the U.S. government's December 2, 2026 push toward post-quantum cryptography.

**Last reviewed:** 2026-12-04 · By [Adam Shamos](https://x.com/adamshamos) · [Changelog](CHANGELOG.md)

Written for security teams, engineers, and the AI agents they work with. Every check has a stable ID, and the full list is also available as [`checklist.json`](checklist.json).

> [!IMPORTANT]
> "Impacted" in this checklist means you have something to migrate. It does not mean you were breached. This is a self-check to help you find where to look, based on public information as of the date above. It is not a security assessment or legal advice.

## Start here

| You are | Go to |
| --- | --- |
| A company or team | [How to use it](#how-to-use-it), then the [impact areas](#impact-areas) |
| An individual | [Personal checklist](checklist/personal.md) |
| An AI agent, or about to send one | [AGENTS.md](AGENTS.md) and a [sample report](examples/sample-findings.md) |
| Choosing what to migrate to | [Post-quantum algorithms at a glance](checklist/algorithms.md) |
| Looking for what you can rule out | [What you can likely rule out](checklist/not-impacted.md) |

## What happened

On December 2, 2026, the NSA told owners, operators and vendors of U.S. national security systems to speed up the move to post-quantum cryptography ([NSA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)). The same day, the White House cyber office (ONCD), the NSA and CISA said "American SI companies" (the statement's term, short for superintelligence) "have disclosed discoveries that impact the security of some cryptography currently in use" ([joint statement](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)). Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle backed the government's guidance the same day ([industry statement](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)).

The government says the advances do not present an immediate and widespread threat. As of the review date, nobody has published an attack on RSA-2048 or elliptic curves.

No official statement says which algorithms the discoveries affect. The NSA advisory tells operators to find and flag algorithms its own suites do not approve, such as DSA, EdDSA, old Diffie-Hellman groups, pairing-based cryptography and every elliptic curve except P-384 and P-521. It does not flag RSA, and it does not say these are the algorithms the discoveries affect ([advisory](https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF), [analysis](https://words.filippo.io/nsa-advisory/)). Asked on X which systems are affected, Cloudflare's CEO, Matthew Prince, replied: "Assume anything that uses RSA or Elliptic Curve cryptography" ([X](https://x.com/eastdakota/status/2128333858798186982)).

The same week, on November 30, Anthropic published research on a theoretical quantum attack on module lattices, the math behind the post-quantum standards ML-KEM and ML-DSA. The Cryptography Incident Review Group (CIRG), 21 independent cryptographers, found the attack falls far short of compromising the NIST standards. It advised continuing the move, using hybrids that combine different kinds of math, and choosing the highest security level each application can support ([CIRG](https://cirg.org/statements/1/)). The UK's NCSC also said the research is no threat to ML-KEM or ML-DSA ([NCSC](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)).

## Threat model

The checklist covers three risks, most urgent first:

1. **Record now, decrypt later.** Anyone who records encrypted traffic or copies encrypted data today can read it once the key exchange or public-key encryption behind it is broken. That is why key exchange (areas 1, 4 and 7) and data encrypted to public keys (area 5) come first, and why urgency depends on how long the data must stay secret.
2. **Forgery after a break.** Signatures and logins (areas 2, 3, 6 and 8) are safe until a break exists, then fail at once. What makes them urgent is how long the switch takes: keys built into shipped hardware and firmware (areas 6 and 9) can take years to replace.
3. **An unknown timeline.** The December 2026 discoveries have not been described in public, so nobody outside government can say which classical algorithms are weakened, or how much. The checklist treats RSA and elliptic curves as in scope, and plans for a fast switch (area 13).

Out of scope: symmetric encryption and hashes at today's sizes ([what you can likely rule out](checklist/not-impacted.md)), and attacks that do not break cryptography, such as stolen keys.

## Which deadlines apply to you

Most deadlines bind the U.S. government and its suppliers. As of the review date, no U.S. rule sets a deadline for other companies.

| You are | What applies | Dates |
| --- | --- | --- |
| Running or supplying U.S. national security systems | CNSA 2.0, from the NSA | From January 1, 2027, new acquisitions must support CNSA 2.0 unless an exception applies ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)), and contracts must require that products used in these systems implement post-quantum cryptography or can be updated to ([NIAP](https://www.niap-ccevs.org/Policy/policy-ltr-33.pdf)). By December 31, 2030, equipment that cannot support CNSA 2.0 is phased out. By December 31, 2031, CNSA 2.0 is required unless exempted ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). |
| A U.S. federal agency, for systems other than national security systems | Executive Order 14412 and OMB memo M-26-15 | High-value assets and high-impact systems move to post-quantum key exchange by December 31, 2030, and to post-quantum signatures by December 31, 2031. Full migration is planned by 2035 ([White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/), [OMB](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf)). |
| A U.S. federal contractor | A rule the order tells the FAR Council to propose by December 19, 2026 | As ordered, covered contractors would have to meet NIST standards, including the post-quantum ones, by December 31, 2030. As of the review date, the proposed rule has not been published ([White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)). |
| Any other company | No U.S. mandate | Sector agencies and CISA are to help critical infrastructure operators plan, with no deadline ([White House](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)). Dates still reach you through contracts that cite NIST or FIPS ([check 12.4](checklist/company/12-compliance-and-contracts.md)), and through other regimes, such as PCI DSS and the UK and EU timelines ([check 12.3](checklist/company/12-compliance-and-contracts.md)). |

NIST's own schedule deprecates RSA and elliptic curves after 2030 and disallows them after 2035, for U.S. federal use ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)).

## How to use it

1. Start with [area 0, the inventory](checklist/company/00-inventory.md). Everything else depends on it.
2. Work through the areas that apply to you. Record what you found for each check, so there is a record. Copy the [findings report template](templates/findings-report.md) ([filled-in example](examples/sample-findings.md)), or paste an area page into an issue in your own tracker, where its boxes become tickable.
3. Give each area an owner and a status.
4. Rank what came out as Impacted with three questions. How long must this data or signature stay trustworthy? Can the system be reached from the internet? How long will the fix take? Long, yes and slow go first.

**Small team:** one engineer with access to your servers, DNS and identity provider can work through it. **Large estate:** use scanners for the inventory instead of checking by hand, and give each area an owner.

> [!CAUTION]
> This repository is public. Do not post your own findings, hostnames or key details in issues or pull requests here.

## Impact areas

<!-- areas:start -->
| Area | What is at risk | Who moves first | Action |
| --- | --- | --- | --- |
| [0. Inventory (start here)](checklist/company/00-inventory.md) | You cannot fix what you have not found. Every other area depends on this list. | You | Now |
| [1. Web traffic encryption](checklist/company/01-web-traffic-encryption.md) | Traffic recorded today could be decrypted later if the classical key exchange is broken. | You: server, CDN or load balancer settings | Now |
| [2. Website certificates](checklist/company/02-website-certificates.md) | Certificates prove a site is yours using RSA or EC signatures. A break would let attackers impersonate it. | Certificate authorities and browsers, then you | Prepare |
| [3. Login tokens and SSO](checklist/company/03-login-tokens-and-sso.md) | JWT, OIDC and SAML tokens signed with RSA or EC could be forged. A forged token logs in as any user. | Your identity provider, or you if you issue tokens | Prepare |
| [4. Internal network](checklist/company/04-internal-network.md) | VPN, Wi-Fi, service-to-service TLS, SSH and private certificates carry the same risks as areas 1 and 2. | You and your network vendors | Now |
| [5. Stored data and backups](checklist/company/05-stored-data-and-backups.md) | Data encrypted to an RSA or EC public key could be opened if that key breaks. | You | Now |
| [6. Signing: code, updates, documents](checklist/company/06-signing.md) | Forged signatures would let attackers ship malicious updates or fake signed records under your name. | You and your signing platforms | Prepare |
| [7. Email and DNS](checklist/company/07-email-and-dns.md) | DKIM and DNSSEC sign with RSA or EC. Encrypted mail (S/MIME, PGP) can be recorded and read later. | Mail and DNS providers. Post-quantum standards for encrypted mail are final, but DKIM and DNSSEC are still drafts | Track |
| [8. Passkeys and security keys](checklist/company/08-passkeys-and-security-keys.md) | Login hardware signs with EC keys, and most hardware keys cannot be upgraded. | Vendors, then you replace hardware | Track |
| [9. Devices and embedded hardware](checklist/company/09-devices-and-embedded-hardware.md) | IoT, industrial gear, smart cards and TPMs have algorithms built in. Many can only be fixed by replacement. | You and your hardware vendors | Prepare |
| [10. Vendors and SaaS](checklist/company/10-vendors-and-saas.md) | Your data crosses their encryption, tokens and storage. Their gaps become yours. | Vendors, pushed by you | Now |
| [11. Crypto assets](checklist/company/11-crypto-assets.md) | Wallets are EC keys. A break would let attackers move funds, and transfers cannot be reversed. | Each chain's developers, then every key holder | Track |
| [12. Compliance and contracts](checklist/company/12-compliance-and-contracts.md) | Governments and standards bodies have set migration timelines, and they flow down to suppliers. | You | Now |
| [13. Emergency plan](checklist/company/13-emergency-plan.md) | If a working attack becomes public, you may need to rotate keys and switch algorithms fast. | You | Now |
<!-- areas:end -->

### Action levels

**Now** means a fix or a concrete step is available today. **Prepare** means no full fix exists yet, so build the inventory and get ready to switch. **Track** means someone else has to move first.

## Run it with an AI agent

Open your coding agent in the repository or environment you want checked, and give it this prompt:

```text
Read https://raw.githubusercontent.com/adamshamos/post-quantum-rsa-checklist/main/AGENTS.md
and follow it to run the company checklist against this repository.
Write the report to pq-findings.md and do not change any other file.
```

The agent works read-only, cites evidence for each result, marks what it cannot see as `unknown`, and ends with the questions only a person can answer, such as vendor dates, contracts and hardware. The [sample report](examples/sample-findings.md) shows the result.

## Use the data

[`checklist.json`](checklist.json) holds every area and check, and [`checklist.schema.json`](checklist.schema.json) describes its format. Each check has a stable ID and a severity: `high`, `elevated`, `normal` or `info`, taken from its verdict wording. Each area maps to NIST CSF 2.0 subcategories and ISO/IEC 27001:2022 Annex A controls, so the work can be filed under controls you already report on. The mapping is indicative, not a certification mapping.

```sh
curl -s https://raw.githubusercontent.com/adamshamos/post-quantum-rsa-checklist/main/checklist.json \
  | jq -r '.areas[].checks[] | "\(.id)  \(.severity)  \(.check)"'
```

## Repository layout

```text
checklist/company/          One page per impact area, 00 to 13
checklist/personal.md       Personal checklist
checklist/algorithms.md     Post-quantum algorithms at a glance
checklist/not-impacted.md   What you can likely rule out
checklist/sources.md        Every source in one list
templates/                  Findings report to copy and fill in
examples/                   A filled-in sample report
AGENTS.md                   Instructions for AI agents
checklist.json              All checks as JSON (generated)
checklist.schema.json       JSON Schema for checklist.json
scripts/build.py            Builds the generated files and checks links and sources
```

The Markdown pages in `checklist/` are the source of truth. `checklist.json`, the findings template and the table above are generated from them.

## Further reading

- [Filippo Valsorda's analysis of the NSA advisory](https://words.filippo.io/nsa-advisory/)
- [CIRG's assessment of the lattice research](https://cirg.org/statements/1/)
- [NIST IR 8547, the U.S. transition plan (PDF)](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)
- [UK NCSC migration timelines](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines)

## About

Written by Adam Shamos. Researched and drafted with AI assistance. Every claim was checked against the linked sources, and the author reviews every change. Questions about your own migration: [@adamshamos](https://x.com/adamshamos) on X.

## Contributing

Corrections with a public source are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Report errors that could lead someone to a wrong security decision as described in [SECURITY.md](SECURITY.md).

## License

© 2026 Adam Shamos. Licensed under [CC BY 4.0](LICENSE): you may copy, adapt and share this checklist, including commercially, if you credit "Post-Quantum Exposure Checklist: RSA and Elliptic Curves by Adam Shamos" and link back to this repository.

# Example: post-quantum exposure findings

> [!NOTE]
> This is a made-up report for a fictional company, to show what a finished report looks like. Hostnames use the reserved `example.com` domain. The format is [templates/findings-report.md](../templates/findings-report.md). An agent following [AGENTS.md](../AGENTS.md) should produce something similar.

- **Organization or system:** Example Corp, customer web app and API (repository `example-corp/webapp`)
- **Checklist version:** 2026-12-03. Guidance may have changed since.
- **Completed by:** coding agent, reviewed by the platform team lead
- **Date:** 2026-12-04
- **Scope:** the `webapp` repository, the public hosts `www.example.com` and `api.example.com`, and the DNS zone `example.com`. Not in scope: office network, laptops, vendors' internal systems.

## Summary

Seven checks came back `impacted`. Four are worth doing this quarter: the API load balancer still negotiates classical key exchange, it still accepts TLS 1.2, customer exports are encrypted to an RSA key, and nobody owns key rotation. The rest wait on vendors or standards. Nothing suggests a breach.

## Checks

Only the checks in scope are shown. A full report lists every check, with `not-applicable` where needed.

| ID | Check | Severity | Result | Evidence | Next step |
| --- | --- | --- | --- | --- | --- |
| 0.1 | Write down where cryptography is used | normal | impacted | No inventory existed. This report is the first draft. | Platform lead owns it; add to the asset register. |
| 1.1 | Read the key exchange in Chrome | normal | clear | `www.example.com` sits behind the CDN. DevTools Security panel: `X25519MLKEM768`. | None. |
| 1.2 | Repeat for every public hostname | normal | impacted | `openssl s_client -connect api.example.com:443 -servername api.example.com -tls1_3 -groups X25519MLKEM768` printed `Negotiated TLS1.3 group: <NULL>` and `SSL alert number 40`. The API bypasses the CDN. `infra/lb.tf:18` sets `ssl_policy = "ELBSecurityPolicy-TLS13-1-2-2021-06"`. | Switch the listener to a post-quantum policy after testing. |
| 1.5 | Check whether any server still accepts TLS 1.2 | normal | impacted | Same host with `-tls1_2` printed `New, TLSv1.2, Cipher is ECDHE-RSA-AES128-GCM-SHA256`. | Check API client versions, then require TLS 1.3. |
| 2.3 | Search apps for certificate pinning | normal | clear | No matches for `CertificatePinner`, `pin-set`, `NSPinnedDomains` or `TrustKit` in the repository. | None. |
| 3.1 | Read the `alg` of an access token | normal | impacted | `src/auth/session.ts:42` signs with `algorithm: "RS256"`. Header only was decoded. | Track the identity provider's ML-DSA plans. |
| 3.4 | Check for a hardcoded algorithm or key | elevated | impacted | `src/auth/verify.ts:17` pins `algorithms: ["RS256"]` and reads the key from `config/idp-public.pem`. | Read keys from the provider's JWKS with an algorithm allowlist in config. |
| 5.4 | Search for public-key encryption of data | normal | impacted | `src/export/encrypt.ts:9` uses `crypto.publicEncrypt` with `RSA_PKCS1_OAEP_PADDING` for customer exports. | Move to a hybrid or symmetric design; exports must stay secret for 7 years. |
| 7.1 | Look up the DKIM record | normal | impacted | `dig +short TXT s1._domainkey.example.com` returned `"v=DKIM1; k=rsa; p=MIIBIjAN…"` (2048-bit). | Track DKIM2; no action today. |
| 7.2 | Check whether the domains use DNSSEC | normal | clear | `dig +short DS example.com @1.1.1.1` returned nothing. DNSSEC is off, so there is nothing to migrate. | None for this checklist. |
| 10.2 | Ask vendors about post-quantum dates | normal | unknown | Needs a person. The agent cannot contact vendors. | Send the two questions to the payments and email vendors. |
| 11.1 | Check whether the company holds crypto | normal | not-applicable | Finance confirmed no crypto holdings. | None. |
| 13.1 | Name who can order an emergency rotation | normal | impacted | No owner in `docs/runbooks/`. Confirmed by the platform lead. | Name an owner and a deputy. |

## Priority

Ranked with the three questions: how long the data must stay secret, whether the system is reachable from the internet, and how long the fix takes.

1. **5.4 Customer exports.** Seven-year confidentiality, sent over the internet, a code change of about two weeks.
2. **1.2 and 1.5 API listener.** Internet-facing, and a configuration change once clients are checked.
3. **13.1 Rotation owner.** No technical work, and it unblocks everything else.
4. **3.4 Hardcoded algorithm.** Small change that makes the later move to ML-DSA a config change.

## Open questions

- Which API clients still need TLS 1.2? Needs the client list from the partnerships team.
- When will the payments and email vendors support post-quantum key exchange and signatures?
- Does any backup outside this repository use PGP or another public-key scheme?

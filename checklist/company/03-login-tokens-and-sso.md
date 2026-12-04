# 3. Login tokens and SSO

- **What is at risk:** JWT, OIDC and SAML tokens signed with RSA or EC could be forged. A forged token logs in as any user.
- **Who moves first:** Your identity provider, or you if you issue tokens
- **Action:** Prepare
- **NIST CSF 2.0:** PR.AA-01, PR.AA-03
- **ISO/IEC 27001:2022:** A.5.17, A.8.5, A.8.24

## Checks

- [ ] **3.1** Decode the header of one of your access tokens and read the `alg` field.

  **Impacted if** it starts with RS, PS or ES, or is EdDSA, Ed25519 or Ed448. Clear if it starts with HS or ML-DSA.

- [ ] **3.2** List how users and staff sign in: Google, Microsoft, Apple, Okta, Auth0, Cognito, SAML.

  **Impacted if** you use any of them. They sign with RSA or EC. The provider migrates first, then you update libraries and settings.

- [ ] **3.3** List machine credentials that are key pairs: cloud service account keys, CI/CD federation, app and push notification keys, signed webhooks.

  **Impacted if** any is RSA or EC. Clear for plain API keys and HMAC-signed webhooks, though they still travel over TLS, so area 1 applies.

- [ ] **3.4** Check whether your code hardcodes the token algorithm or the provider's public key.

  **Impacted more if** it does. Code that reads keys from the provider's JWKS endpoint and checks an allowlist of algorithms can switch with a config change.

- [ ] **3.5** Check where tokens travel: cookies, headers, URLs.

  **Impacted if** tokens sit in cookies or pass through proxies with header limits. The smallest standard post-quantum signature, ML-DSA-44, is 2,420 bytes against 64 bytes for ES256 ([FIPS 204](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf)). That is about 3.2 KB once encoded in a token, before the header and claims, and ML-DSA-65 comes to about 4.4 KB. A cookie holds about 4 KB ([RFC 6265](https://www.rfc-editor.org/rfc/rfc6265.html#section-6.1)).

- [ ] **3.6** Check how your JWT library handles a post-quantum key in your provider's key set (JWKS).

  **Impacted if** it rejects the whole set. A write-up on the OpenID Foundation's site describes a common bug, reported by Ralph Bragg of Raidiam: a library that meets a key type it does not know, such as a post-quantum one, fails the entire key set, even with the usual RS256 key still present ([OpenID Foundation](https://openid.net/post-quantum-openid-connect/)). Logins would then break on the day your provider adds one.

---

Previous: [2. Website certificates](02-website-certificates.md) · [All areas](../../README.md#impact-areas) · Next: [4. Internal network](04-internal-network.md)

# Instructions for AI agents

You are here for one of two jobs:

- [Running the checklist](#running-the-checklist) against someone's code or systems. This is the usual case.
- [Editing this repository](#editing-this-repository).

## Files to read

| File | What it is |
| --- | --- |
| [`checklist.json`](checklist.json) | Every area and check with stable IDs and a severity. Generated from the Markdown. If they disagree, the Markdown wins. Format: [`checklist.schema.json`](checklist.schema.json). |
| [`checklist/company/`](checklist/company/) | One page per impact area, `00` to `13`. Checks are numbered `<area>.<n>`, for example `3.1`. |
| [`checklist/personal.md`](checklist/personal.md) | Checks for individuals, numbered `P1` to `P7`. |
| [`checklist/not-impacted.md`](checklist/not-impacted.md) | What you can likely rule out. Use it to avoid false positives. |
| [`checklist/algorithms.md`](checklist/algorithms.md) | The post-quantum algorithms and where each fits, for the "next step" column. |
| [`templates/findings-report.md`](templates/findings-report.md) | The report format. |
| [`examples/sample-findings.md`](examples/sample-findings.md) | A filled-in report showing the level of evidence expected. |

Raw files are served at `https://raw.githubusercontent.com/adamshamos/post-quantum-rsa-checklist/main/<path>`.

## Running the checklist

### Ground rules

1. **Read-only.** Do not change configuration, rotate keys, upgrade libraries or switch on settings. Report what you find, and let a person decide what to change.
2. **Never output secret material.** If you find a private key, token, password or seed phrase, report its location and type, never its value. Decode only the header of a JWT, never the payload or signature.
3. **Probe only what the person owns.** Run network commands only against hosts the person has said are theirs. Do not scan third parties, and do not run load or attack tools.
4. **Evidence, or `unknown`.** Every result cites evidence: a file and line, a command and its output, or a statement from the person. If you cannot tell, the result is `unknown`. Do not guess.
5. **Do not overstate.** `impacted` means there is something to migrate. It does not mean a breach. As of the last-reviewed date, nobody has publicly broken RSA-2048 or a 256-bit elliptic curve. Treat reports of a break as rumor until a result is published.
6. **State the checklist date.** Put the `last_reviewed` date from `checklist.json` in the report, and say that guidance may have changed since.
7. **Keep findings out of this repository.** Never open an issue or pull request here with the person's results.

### Workflow

1. Settle the scope with the person: company or personal checklist, which repositories, hosts and accounts are in scope, and what access you have.
2. Load `checklist.json`. Start with area 0, the inventory.
3. For each check, decide where its evidence lives. Use the [table below](#where-the-evidence-usually-is).
4. Record one result per check, with evidence. Copy the check's `severity` from `checklist.json`.
5. Write the report in the format of `templates/findings-report.md`, at the level of detail in `examples/sample-findings.md`. If you are working inside a clone of this repository, write it under `reports/`, which git ignores.
6. Rank `impacted` results with the three questions in the template.
7. End with a list of the questions only the person can answer.

### Results

| Result | Use when |
| --- | --- |
| `impacted` | The check's **Impacted if** condition is met. Note when the page says *Impacted more if* or *Impacted heavily if*, since that affects priority. |
| `clear` | The condition is not met, or a **Clear if** condition is met. |
| `not-applicable` | The check does not apply. For example, the company holds no crypto assets. |
| `unknown` | You could not determine it. Say what access or answer would settle it. |

### Where the evidence usually is

| Source | Checks |
| --- | --- |
| The codebase and its config | 0.1, 0.4, 1.4, 1.5, 2.2, 2.3, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 4.4, 4.5, 4.6, 5.2, 5.3, 5.4, 6.1, 8.3, 10.3, 13.3 |
| Commands against the person's own hosts and domains | 1.1, 1.2, 1.3, 1.5, 2.1, 4.2, 7.1, 7.2 |
| Only a person can answer | 4.1, 4.3, 4.6, 5.1, 6.2, 6.3, 6.4, 6.5, 7.3, 7.4, 8.1, 8.2, 9.1 to 9.5, 10.1, 10.2, 11.1 to 11.3, 12.1 to 12.5, 13.1, 13.2, 13.4 |

Checks 0.2, 0.3 and 1.6 are about method. Report whether they were followed.

### Search hints for a codebase

Treat a match as a lead, not a result. Read the surrounding code before deciding.

| Check | Search for |
| --- | --- |
| 0.1 | Crypto libraries in dependency manifests: `jsonwebtoken`, `jose`, `node-forge`, `pyjwt`, `cryptography`, `pycryptodome`, `bouncycastle`, `golang.org/x/crypto`, `rustls`, `ring`, `openssl` |
| 0.4 | An existing CBOM: `bom.json`, `*.cdx.json`, `cryptographicProperties`, `cbomkit`, `cdxgen`. If one exists, read it before searching the code. |
| 1.4, 1.5 | TLS settings: `ssl_protocols`, `ssl_ecdh_curve`, `MinVersion`, `CurvePreferences`, `minVersion`, `ecdhCurve`, `TLSv1.2`, `TLSv1_2`. Compare runtime and library versions in lockfiles and Dockerfiles with the [Cloudflare support table](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/). |
| 2.2 | Renewal: `certbot`, `cert-manager`, `acme`, `Certificate` resources, cloud certificate manager settings |
| 2.3 | Pinning: `CertificatePinner`, `<pin-set>` in `network_security_config.xml`, `NSPinnedDomains`, `TrustKit`, `publicKeyHash`, `pinnedCertificates` |
| 3.2 | Sign-in providers: OIDC issuer URLs, `.well-known/openid-configuration`, SAML metadata, identity provider SDKs |
| 3.1, 3.4 | Token algorithms. Impacted: `RS256` to `RS512`, `PS256` to `PS512`, `ES256` to `ES512`, `ES256K`, `EdDSA`, `Ed25519`, `Ed448`, and in encrypted tokens `RSA-OAEP`, `RSA1_5` and `ECDH-ES`. Clear: `HS256` to `HS512`, `ML-DSA-44`, `ML-DSA-65`, `ML-DSA-87`. Also `jwks_uri`, `jwks.json`, and public keys embedded in source. |
| 3.3 | Key-pair credentials: service account JSON key files, `private_key_id`, `.p8` and `.p12` files, webhook signature verification code |
| 3.5 | Where tokens are stored: `Set-Cookie`, `document.cookie`, `Authorization` headers, tokens in query strings |
| 3.6 | The JWT or OIDC library and its version. Then check its documentation for unknown key types in a JWKS, such as `AKP`. |
| 4.4, 4.5 | Keys and certificates in infrastructure code: `-----BEGIN CERTIFICATE-----`, `ssh-rsa`, `ssh-dss`, `ecdsa-sha2-nistp`, `ssh-ed25519`, `authorized_keys`, `key_algorithm`, `privateKey.algorithm` in cert-manager resources. `ssh-mldsa44-ed25519`, and its earlier experimental name `ssh-mldsa44-ed25519@openssh.com`, are post-quantum. |
| 4.5 | Private keys checked into the repository: `-----BEGIN` followed by `PRIVATE KEY-----` or `PRIVATE KEY BLOCK-----`, and `AGE-SECRET-KEY-`. Report the path only. |
| 4.6 | IPsec settings: `swanctl.conf`, `ipsec.conf`, `proposals`, `ike=`, `ke1_`, `mlkem`, `ppk`, and dh group settings in VPN resources such as `phase1_dh_group_numbers`. Classical groups alone are impacted. An added ML-KEM key exchange or a post-quantum preshared key is clear. Network appliance settings usually need a person. |
| 5.2, 5.4 | Public-key encryption: `OAEP`, `RSA/ECB`, `publicEncrypt`, `ECIES`, `crypto_box_seal`, `SealedBox`, `gpg --encrypt`, `kubeseal`, `SealedSecret`, `pgp:` or `age:` in `.sops.yaml`, and `age1` recipients. An age recipient starting `age1pq1` is post-quantum. |
| 5.3 | Key management settings: `KeySpec`, `key_spec`, `customer_master_key_spec`, `RSA_2048` to `RSA_4096`, `ECC_NIST_`, `ECC_SECG_P256K1`, `EC_SIGN_`, `RSA_SIGN_`, `RSA_DECRYPT_OAEP_`. Post-quantum: `ML_DSA_`, `ML_KEM_`, `PQ_SIGN_`. |
| 6.1 | Signing in build and release pipelines: `cosign`, `sigstore`, `notation`, `gpg --sign`, `--detach-sign`, `signtool`, `codesign`, `jarsigner`, `apksigner`, `minisign` |
| 6.5 | Signing key types in pipelines and key managers. Look for a chosen target, `ML_DSA_`, `ML-DSA`, `SLH-DSA`, `LMS`, `XMSS`, in the code or the person's plan. If none is chosen, the result is impacted. |
| 8.3 | WebAuthn settings: `pubKeyCredParams`. COSE algorithms `-7` (ES256), `-8` (EdDSA), `-257` (RS256) and the other ECDSA, EdDSA and RSA values are impacted. `-48`, `-49`, `-50` (ML-DSA) are post-quantum. |
| 13.3 | Algorithm names written in source code rather than read from configuration |

### Command hints

Run these only against hosts and domains the person owns. Replace `HOST` and `DOMAIN`.

For more than a few hosts (check 0.2), a scanner is faster than these commands. testssl.sh 3.2 or later, sslscan 2.2 or later and sslyze 7.0 or later report post-quantum TLS groups, and ssh-audit 3.3 or later reports post-quantum SSH key exchange. Nmap's `ssl-enum-ciphers` does not. Use the person's installed tools; do not install them without asking.

```sh
# 1.1, 1.2: does the server negotiate hybrid post-quantum key exchange?
# Needs OpenSSL 3.5 or later (openssl version). On older versions the command stops with
# "group 'X25519MLKEM768' cannot be set": that is a client limit, so the result is unknown.
# Yes if it prints "Negotiated TLS1.3 group: X25519MLKEM768". "<NULL>" or "alert" means no.
# For national security systems, repeat with -groups SecP384r1MLKEM1024, then -groups MLKEM1024.
openssl s_client -connect HOST:443 -servername HOST -tls1_3 -groups X25519MLKEM768 </dev/null 2>&1 \
  | grep -E "Negotiated TLS1.3 group|alert"

# 1.5: does the server still accept TLS 1.2?
# Yes if it prints "New, TLSv1.2, Cipher is" with a cipher name. "SSL alert number 70" means no.
# Any other error is unknown. Ignore the "Protocol:" line, which says TLSv1.2 even on failure.
openssl s_client -connect HOST:443 -servername HOST -tls1_2 </dev/null 2>&1 | grep -E "^New,|alert"

# 2.1: certificate key type. rsaEncryption is RSA. id-ecPublicKey with prime256v1 is P-256.
openssl s_client -connect HOST:443 -servername HOST </dev/null 2>/dev/null \
  | openssl x509 -noout -text | grep -E "Public Key Algorithm|Public-Key|ASN1 OID|NIST CURVE"
# Many servers also keep an RSA certificate for older clients. "Could not find certificate" means none.
openssl s_client -connect HOST:443 -servername HOST -sigalgs "rsa_pss_rsae_sha256:rsa_pkcs1_sha256" </dev/null 2>/dev/null \
  | openssl x509 -noout -text | grep -E "Public Key Algorithm|Public-Key"

# 4.2: OpenSSH client version, what a server negotiates, everything it offers, and its host keys.
# BatchMode stops the command from waiting at a prompt or writing to known_hosts.
ssh -V
ssh -v -o BatchMode=yes HOST exit 2>&1 | grep -E "kex: algorithm|host key algorithm"
ssh -vv -o BatchMode=yes HOST exit 2>&1 | grep -A2 "peer server KEXINIT proposal"
ssh-keyscan HOST

# 7.1: DKIM key type. Find the selector in the s= tag of a DKIM-Signature header on mail you sent.
# No k= tag means RSA.
dig +short TXT SELECTOR._domainkey.DOMAIN

# 7.2: DNSSEC. A DS record means it is on. The algorithm is the 2nd field of DS and the 3rd of DNSKEY.
# RSA: 5, 7, 8, 10. ECDSA: 13, 14. EdDSA: 15, 16. ML-DSA-44 (post-quantum): 18.
# If both return nothing, repeat with @1.1.1.1 before deciding DNSSEC is off.
dig +short DS DOMAIN
dig +short DNSKEY DOMAIN
```

These names are hybrid post-quantum key exchanges:

- TLS: `X25519MLKEM768`, `SecP256r1MLKEM768`, `SecP384r1MLKEM1024`.
- SSH: `mlkem768x25519-sha256`, `mlkem768nistp256-sha256`, `mlkem1024nistp384-sha384`, `sntrup761x25519-sha512`, `sntrup761x25519-sha512@openssh.com`.

Pure `MLKEM768` or `MLKEM1024` in TLS, and `mlkem768-sha256` or `mlkem1024-sha384` in SSH, are post-quantum but not hybrid, which matters for 1.6. The SSH host key type `ssh-mldsa44-ed25519`, or `ssh-mldsa44-ed25519@openssh.com` in earlier experimental releases, is a hybrid post-quantum signature. Anything else is classical.

## Editing this repository

1. The Markdown under `checklist/` is the source of truth. Never edit `checklist.json`, `templates/findings-report.md` or the table in `README.md` between the `areas` markers by hand.
2. After any change, run `python scripts/build.py`. Python 3.9 or later, no dependencies. It fails if a relative link is broken or `checklist/sources.md` does not match the links the pages cite. CI runs it with `--check`, which also fails on stale generated files.
3. Never renumber or reuse a check ID. Add new checks at the end of an area with the next number.
4. Every factual claim needs a public source link, primary where possible, also listed in `checklist/sources.md`.
5. Follow the page format and writing style in [CONTRIBUTING.md](CONTRIBUTING.md).
6. A content change gets a new dated entry at the top of [CHANGELOG.md](CHANGELOG.md). The build reads the version and last-reviewed date from it.

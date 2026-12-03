# What you can likely rule out

No official statement says which algorithms the December 2026 discoveries affect, so treat this page as today's best reading, not a guarantee.

Nothing public puts symmetric encryption or hashing in scope. NIST does not expect to move away from its symmetric standards as part of this migration ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)). For most organizations you can rule these out:

- AES-256 encryption of disks, databases and files, when the key itself is symmetric
- Password hashing: bcrypt, scrypt, Argon2
- HMAC-signed tokens and cookies, including HS256 JWTs and the session cookies of most web frameworks
- Random session IDs, API keys and GUIDs, which are values looked up in a database
- SHA-2 and SHA-3 hashes and checksums, but not SHA-1, which NIST disallows after 2030 for other reasons ([NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf))
- Authenticator app codes (TOTP)

Two caveats:

- **Smaller sizes are fine for NIST, but not for national security systems.** NIST accepts AES-128 and SHA-256. The NSA's suite for national security systems, CNSA 2.0, requires AES-256 and SHA-384 or SHA-512 ([NSA](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/1/CSI_CNSA_2.0_FAQ_.PDF)). If you supply those systems, AES-128, SHA-256 and HS256 are on your list too, and SHA-3 is limited to narrow uses.
- **All of these still travel over TLS,** so [area 1, web traffic encryption](company/01-web-traffic-encryption.md) applies to them in transit.

---

[Back to the overview](../README.md)

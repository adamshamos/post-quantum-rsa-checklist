# 8. Passkeys and security keys

- **What is at risk:** Login hardware signs with EC keys, and most hardware keys cannot be upgraded.
- **Who moves first:** Vendors, then you replace hardware
- **Action:** Track
- **NIST CSF 2.0:** PR.AA-01, PR.AA-03
- **ISO/IEC 27001:2022:** A.5.17, A.8.5

## Checks

- [ ] **8.1** Count the hardware security keys, smart cards and badges used for login.

  **Impacted if** you have any. Most cannot take a firmware update. YubiKeys, for example, cannot ([Yubico](https://docs.yubico.com/hardware/yubikey/yk-tech-manual/yk5-firmware-overview.html)). A key that only supports today's algorithms will need replacing. Keep using it until then. It still beats passwords and SMS codes.

- [ ] **8.2** Check planned purchases of keys, cards or badge readers.

  **Impacted if** an order is about to go out for hardware without post-quantum support. It will be in service for years. The first post-quantum security keys are only in public beta ([Yubico](https://www.yubico.com/pqc-beta-program)).

- [ ] **8.3** Check whether your product's login accepts passkeys.

  **Impacted if** yes, at low urgency. Passkeys use ES256 by default. A recorded passkey login is useless to an attacker. The risk is a leaked table of public keys used to forge logins later ([Corbado](https://www.corbado.com/blog/are-passkeys-quantum-safe)).

---

Previous: [7. Email and DNS](07-email-and-dns.md) · [All areas](../../README.md#impact-areas) · Next: [9. Devices and embedded hardware](09-devices-and-embedded-hardware.md)

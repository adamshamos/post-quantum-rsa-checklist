# Personal checklist

Most personal protection arrives through software updates, so this list is short. Changing your passwords does not help here.

## Checks

- [ ] **P1** Turn on automatic updates for your phone, computer and browser.

  Current Chrome, Edge and Firefox, and Safari on iOS 26 or macOS Tahoe 26 and later, already use post-quantum key exchange when a site supports it ([support table](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/)).

- [ ] **P2** If you hold crypto in your own wallet, do not reuse addresses, and do not keep large amounts where the public key is already visible on-chain.

  That means a Bitcoin address you have spent from, a Taproot address (starting `bc1p`), or an Ethereum account that has sent a transaction ([BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)). This is the highest personal exposure. A broken key would mean funds moved with no way to reverse it.

- [ ] **P3** Ignore urgent messages telling you to move funds to a "quantum-safe" wallet, install software or type in your seed phrase.

  Treat them as scams. A real migration will come from your wallet maker and the chain itself.

- [ ] **P4** Use a messaging app with post-quantum encryption for sensitive conversations.

  Signal ([PQXDH](https://signal.org/blog/pqxdh/), [SPQR](https://signal.org/blog/spqr/)) and [iMessage](https://security.apple.com/blog/imessage-pq3/) already have it once both people have updated. For iMessage this covers iMessage chats only, not SMS or RCS.

- [ ] **P5** Stop emailing things that must stay private for years: ID scans, medical records, passwords.

  You cannot control how email is encrypted in transit, and recorded mail could be opened later.

- [ ] **P6** Keep using your passkeys and hardware security key.

  They are still far safer than passwords and SMS codes. Replace a hardware key when your accounts support post-quantum ones.

- [ ] **P7** Check that your home router still receives updates.

  A device that no longer gets updates will never be fixed. Replace it.

---

*This is a self-check based on public information. It is not security or legal advice.*

[Back to the overview](../README.md)

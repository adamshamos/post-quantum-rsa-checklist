# Contributing

Corrections and updates are welcome. People make security decisions from this checklist, so every change needs a public source.

## What helps

- **Corrections and updates:** a check is wrong, unclear or out of date, or a standard, vendor or government changed something that affects it. Use the [correction form](https://github.com/adamshamos/post-quantum-rsa-checklist/issues/new?template=correction.yml).
- **Pull requests** that make the fix.

Out of scope: product recommendations, vendor comparisons, and questions about your own systems.

## Rules

1. **Source every claim.** Link a public source, primary where one exists: a standards body, a government advisory, or a vendor's own documentation or release notes. Commentary can add context but cannot be the only source for a fact. Add any new link to [checklist/sources.md](checklist/sources.md) too. The build fails if one is missing.
2. **Keep check IDs stable.** Agents, reports and links refer to IDs such as `3.1` and `P2`. Never renumber or reuse one. Add a new check at the end of its area with the next number. If a check must go, record its ID in the changelog.
3. **Edit the Markdown, then rebuild.** The pages under `checklist/` are the source of truth. Run `python scripts/build.py` and commit the files it writes. CI fails if they are stale.
4. **Log the change.** A content change gets a new dated entry at the top of [CHANGELOG.md](CHANGELOG.md). That date becomes the version and the last-reviewed date.
5. **Keep your own details out.** This repository is public. Do not include hostnames, findings or configuration from your organization.

## Page format

An area page looks like this. The build reads this format, so keep it exact.

```markdown
# 1. Web traffic encryption

- **What is at risk:** One or two sentences, no links.
- **Who moves first:** Who has to act before you can.
- **Action:** Now
- **NIST CSF 2.0:** PR.DS-02
- **ISO/IEC 27001:2022:** A.5.14, A.8.24

## Checks

- [ ] **1.1** One action, starting with a verb.

  **Impacted if** the condition, then the reason, with a source link.
```

`Action` is `Now`, `Prepare` or `Track`, as defined in the [README](README.md#action-levels). The framework lines list NIST CSF 2.0 subcategories and ISO/IEC 27001:2022 Annex A controls; the build checks their format. The bold verdict sets the check's severity in `checklist.json`: **Impacted heavily if** is `high`, **Impacted more if** is `elevated`, **Impacted if** and **Clear if** are `normal`, and anything else is `info`.

## Writing style

- One action per check, starting with a verb: Check, List, Search, Ask.
- The guidance under a check starts with a bold verdict: **Impacted if**, **Impacted more if**, **Impacted heavily if**, **Clear if**, or **Impacted, but not yours to fix.**
- Short sentences and plain words. Readers range from a solo founder to a security team.
- "Impacted" means there is something to migrate. Never write as if a system has been breached.
- Say "as of" for anything likely to change, and link to where the reader can find the current state.

## Checking your change

```sh
python scripts/build.py --check
npx markdownlint-cli2 "**/*.md"
```

CI runs both on every pull request. External links are checked weekly.

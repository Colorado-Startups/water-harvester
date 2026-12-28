# Security

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/Colorado-Startups/water-harvester/security/advisories/new) first, or email **paul@coloradostartups.org**. Never open a public issue for a suspected secret leak.

First reply goal: within seven days (no bug bounty).

## Controls

- GitHub secret scanning and push protection plus `gitleaks` binary (`8.30.1`, SHA-256 verified) in `.github/workflows/secret-scan.yml`.
- Required PR checks (`ci / ci-ok`, `voice-check`, `secret scan`, `DCO`) and squash-only merges on `main`.
- Full commit SHA pins on workflow `uses:` and least-privilege `contents: read` default permissions.

# GitHub access

Repository: https://github.com/Shine192/autoclient-acquisition . Local remote URL
was inspected on November 29, 2026; current account permissions were not queried.
Transfer on October 20 retained repository ID 1166990339 (historical observation).
Do not reuse the old pre-transfer branch/state claims as current status.

Development checkout, production main and encrypted `shine-delivery-state` are
separate. Production observations and local HEAD are recorded in
[PROJECT_STATUS.md](PROJECT_STATUS.md). Do not reset the delivery-state branch.

One-time hosted setup and read-only private monitoring use the owner's existing
GitHub CLI login; workflows use their scoped GitHub token and separate secrets.
An external scheduler needs its own restricted Actions-write credential, not
that CLI token. See [sending](docs/SENDING.md) and [external timer](docs/EXTERNAL-TIMER.md).

This documentation task leaves Git operations to the owner in GitHub Desktop:
no staging, commit, push, upload or deployment is authorized.

# skills (trailofbits)

**What it does:** Trail of Bits smart-contract security (building-secure-contracts): secure development workflow, token integration checks, entry-point mapping, audit prep, maturity assessment and per-chain vulnerability scanners.

| | |
|---|---|
| Source | https://github.com/trailofbits/skills |
| Commit | `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` (2026-12-10) |
| License | CC-BY-SA-4.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `secure-workflow-guide`
- `token-integration-analyzer`
- `entry-point-analyzer`
- `guidelines-advisor`
- `audit-prep-assistant`
- `code-maturity-assessor`
- `solana-vulnerability-scanner`
- `cosmos-vulnerability-scanner`
- `substrate-vulnerability-scanner`
- `cairo-vulnerability-scanner`
- `algorand-vulnerability-scanner`
- `ton-vulnerability-scanner`

## Notes
Prereqs: Slither (secure-workflow-guide), optional Echidna/Medusa (fuzzing via property-based-testing). Instruction-only, no scripts. Chain scanners (Solana, Cosmos, Substrate, Cairo, Algorand, TON) are non-overlapping; add the one for your ecosystem. guidelines-advisor/audit-prep-assistant/code-maturity-assessor overlap secure-workflow-guide partly - non-core. No EVM/Solidity-specific vuln scanner here (see kadenzipfel/scv-scan in overlaps, unlicensed).

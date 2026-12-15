# skills (trailofbits)

**What it does:** Security fuzzing and crypto test-vector skills from the Trail of Bits Testing Handbook (appsec.guide): harness design, libFuzzer, Atheris, cargo-fuzz, sanitizers, coverage, OSS-Fuzz and Wycheproof.

| | |
|---|---|
| Source | https://github.com/trailofbits/skills |
| Commit | `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` (2026-12-10) |
| License | CC-BY-SA-4.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `harness-writing`
- `libfuzzer`
- `atheris`
- `cargo-fuzz`
- `wycheproof`
- `address-sanitizer`
- `coverage-analysis`
- `fuzzing-dictionary`
- `fuzzing-obstacles`
- `aflpp`
- `libafl`
- `ossfuzz`
- `ruzzy`
- `constant-time-testing`

## Notes
Prereqs: clang/LLVM (libFuzzer, ASan), Rust nightly (cargo-fuzz), pip atheris, AFL++/LibAFL/Ruzzy as chosen. Instruction-only (no scripts inside skill folders). libafl SKILL.md shows the official rustup installer (curl https://sh.rustup.rs | sh) - known host, acceptable. Skipped: testing-handbook-generator (meta skill for generating skills). constant-time-testing overlaps constant-time-analysis (dynamic vs static) - non-core.

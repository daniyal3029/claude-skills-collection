# agent-skills (hashicorp)

**What it does:** HashiCorp's official Terraform skills: style conventions, .tftest.hcl testing, turning monoliths into modules, plus Stacks, Search/bulk import, and Terraform Policy.

| | |
|---|---|
| Source | https://github.com/hashicorp/agent-skills |
| Commit | `5e30fa5c867ba6777c37e4206babfd08049c396f` (2026-11-03) |
| License | MPL-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `terraform-style-guide`
- `terraform-test`
- `refactor-module`
- `terraform-stacks`
- `terraform-search-import`
- `terraform-policy`

## Notes
Needs Terraform CLI (Search/import needs a recent Terraform; Stacks and Policy target HCP Terraform). MPL-2.0 is file-level copyleft: redistribution is fine, but modified files stay MPL and must keep the license notice. refactor-module has a generic folder name. Skipped: the 10 provider-development skills (new-terraform-provider, provider-*, run-acceptance-tests, azure-verified-modules), which only matter to provider authors, and the 4 Packer skills (niche image builds). terraform-policy is policy-as-code governance and may also interest SECURITY. Security check: terraform-search-import/scripts/list_resources.sh runs terraform locally, no remote fetch.

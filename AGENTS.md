# Working in this repository

This repository is a plugin marketplace. Installs on Claude, ChatGPT and Codex follow its default branch, so a merge to `main` is a release.

## Releasing

- Every change merged to `main` raises `version` in both `plugins/systems-thinking/.claude-plugin/plugin.json` and `plugins/systems-thinking/.codex-plugin/plugin.json`, to the same value. Claude delivers a change only when the version differs, and the number is how anyone tells which release an install is on.
- Raise the last number for a correction, the middle one for new or changed guidance, and the first for a change to the elements or the layout.
- Keep the version in the two plugin manifests only. Do not add one to the marketplace files.
- Run `claude plugin validate .` before pushing.
- If the default branch is not `main`, keep the two at the same commit.

## Content

- `core-concepts.md` has been reviewed by the owner. Do not change it unless asked.
- The skill gives the agent a vocabulary and leaves the thinking to it. Avoid adding rules about what may be said, cited or used as an example.
- Say each thing once. `core-concepts.md` defines the terms and the elements; other files point to it.

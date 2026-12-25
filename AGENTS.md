# Working in this repository

This repository is a plugin marketplace. Installs on Claude, ChatGPT and Codex follow its default branch, so a commit there is a release.

## Releasing

- When a commit changes anything under `plugins/systems-thinking/`, raise the patch `version` in `plugins/systems-thinking/.codex-plugin/plugin.json` in the same commit. ChatGPT and Codex may keep serving their cached copy otherwise.
- Do not add a `version` to `plugins/systems-thinking/.claude-plugin/plugin.json` or to the plugin's entry in `.claude-plugin/marketplace.json`. With none set, Claude treats each commit as a new version. A fixed version would hold users on the old copy until it is raised.
- Run `claude plugin validate .` before pushing. The one expected warning is the missing version in the Claude manifest.
- Push to the default branch. If the default branch is not `main`, keep the two at the same commit.

The README's "Releasing a change" section explains the reasons and how each surface picks up an update.

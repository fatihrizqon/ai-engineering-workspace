# Client setup

Open the repository root in a trusted session. Generated files are committed. Edit instructions/engineering.md or agents/*.md, run python3 adapters/render.py in this workspace and inspect the diff. The renderer overwrites managed files. Merge manually when adopting into a separately authorized project.

- [Codex instructions](https://developers.openai.com/codex/guides/agents-md/) use AGENTS.md. Request delegation by role with [native agent TOML](https://developers.openai.com/codex/subagents/) under .codex/agents.
- [Antigravity rules](https://antigravity.google/docs/rules/) and [Cursor rules](https://cursor.com/docs/context/rules) share root AGENTS.md.
- [Claude Code](https://code.claude.com/docs/en/sub-agents) uses CLAUDE.md and project subagents in .claude/agents. Check /agents.
- [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) uses .github/copilot-instructions.md on supported surfaces.

For clients without configured native roles, name the role card in the task. Reference skills explicitly by path. No automatic skill discovery, tool restrictions or delegation parity is assumed. To smoke test each client, ask it to quote the approval rule, identify the payment workflow and explain its duplicate-event gate without editing files. Confirm referenced paths and check for local overrides.

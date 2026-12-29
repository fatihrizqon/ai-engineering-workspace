# AI engineering workspace

A repository of engineering instructions, agent definitions and project recipes. The workspace itself needs Python 3.11+ and no installed packages.

## First run

1. Run `python3 scripts/validate.py` from this directory.
2. Open the repository in your coding client and follow adapters/README.md. For a planning exercise ask “Use agents/product-architect.md and workflows/02-requirements.md to define acceptance cases for tenant-private notes. Return a matrix without editing files.”
3. For a new build start with workflows/01-initialize.md and templates/README.md. Choose supabase for managed identity or postgres for service-owned data. Add ai for streaming. Keep application dependencies in the new project.
4. Select a numbered workflow, load only the skills it links and return evidence against evaluations/README.md. Use workflows/15-weekly-release.md before workflows/14-deploy.md.

## Repository map

| Path | Contents |
|---|---|
| instructions/ | Canonical engineering policy |
| skills/<name>/SKILL.md | 19 focused procedures using the [Agent Skills format](https://agentskills.io/specification) |
| agents/ | Ten role cards with ownership and handoffs |
| workflows/ | Fifteen procedures from planning through release |
| templates/{supabase,postgres,ai}/ | Architecture recipes, SQL and streaming contract |
| integrations/ | Provider contracts, retry and reconciliation examples |
| evaluations/ | Test matrix and model evaluation cases |
| adapters/ | Platform guide and renderer |
| scripts/ | Offline validation and isolated PostgreSQL tests |
| docs/ | architecture.md and report.md |
| AGENTS.md, CLAUDE.md, .github/copilot-instructions.md | Generated repository policy |
| .codex/agents/, .claude/agents/ | Generated native roles |
| .github/workflows/ | Workspace CI |

Run `sh scripts/database.sh` with PostgreSQL server tools on PATH as a non-root user. It initializes a fresh temporary cluster with a private socket, stops it on exit and leaves synthetic files in temporary storage. No external database is required. See docs/report.md for test scope.

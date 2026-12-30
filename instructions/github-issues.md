# GitHub issue tracking

Apply only when the target project explicitly enables tracking and names its
GitHub repository. Respect any user request to skip tracking. Use the project
language for updates. Keep secrets, customer data, raw logs and private source
out of issues. Never publish to a different repository.

1. Before implementation, confirm the target's origin matches the configured
   owner/repo. Use explicit `-R OWNER/REPO` on every gh issue command.
   Check a supplied issue with `gh issue view`, or use `gh issue list --state all`
   and search by feature and outcome. Read likely matches and recent comments.
   Reuse the matching open issue across sessions and workflow steps. For a
   distinct regression link the previous closed issue. Skip completed duplicates.
2. If no match exists, use `gh issue create` with a concise outcome title,
   scope, workflow and acceptance checklist. Track one independently verifiable
   deliverable per issue. Record its URL and use its number throughout the task.
3. Use `gh issue comment` at meaningful milestones, blockers and handoffs.
   Summarize changes, checks with results, remaining work and relevant commit
   or PR links when available. Avoid repeated updates. Preserve human edits.
4. Check completed items in agent-created checklists, preserving other content.
   Leave partial or blocked work open. For PR delivery use a closing reference
   in the authorized PR and wait for merge. For local delivery use
   `gh issue close --reason completed` only after all acceptance checks pass.
   State explicitly if changes are local. Never push or open a PR solely for tracking.
5. If access fails or the target differs, continue authorized local work and
   report pending updates. After an uncertain write, re-read GitHub before
   retrying. Include the issue URL and verified state in the final response.

## Offline queue and automatic retries

Run from the project root. Add `.ai/issue-queue/` to Git and Docker ignores.
Use the [queue script](../scripts/issue_queue.py) for issue creation and progress
comments instead of direct writes. For the sibling layout, set this shell array
using the authorized project name:

```bash
queue=(python3 ../ai-engineering-workspace/scripts/issue_queue.py OWNER/REPO)
"${queue[@]}" status
"${queue[@]}" sync
```

- Run status and sync before starting development, after each enqueue and before
  the final report. Retry pending work on the next task. Respect explicit offline
  requests. Never send secrets or raw logs. Only sync trusted local entries.
- After checking for existing work, enqueue a new task once with
  `"${queue[@]}" start "Unique title" "Scope and acceptance checklist"`.
  If GitHub is unavailable, use the same stable title across sessions.
  Sync checks open issues for an exact title match before creating one.
- For known issues use `"${queue[@]}" comment '#42' "Milestone and evidence"`.
  While start is pending, use its exact title instead of '#42'. After sync use
  the returned number. Never re-enqueue a saved update on timeout. Retry sync.
- SQLite stores only pending entries locally, in order. A failed write or read
  stops sync at that entry. Check status and report the pending count and cause.
  If local saving fails, report the unsaved update explicitly. For authentication
  failures, check network access before suggesting `gh auth login`.
- Queue final evidence even offline. After sync, review pending completion notes,
  reconcile checklists and close eligible tasks per step 4. Never blindly replay
  edits or closures. No background daemon runs between agent sessions.

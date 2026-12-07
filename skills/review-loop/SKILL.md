---
name: review-loop
description: Review a code change with the same model that handled the preceding work. Use when the user asks for a review loop or a same-model review of a diff or pull request.
---

# Review loop

Use the model that handled the preceding work in this task. With no preceding model, use the model handling the request. Keep that choice for every round.

Prefer one read-only reviewer in a separate context. Use the client's documented model inheritance or select the exact model recorded for the preceding work. A default reviewer or a matching model family alone does not establish a match. If the client cannot delegate to that exact model, use the current session for a self-review only if it still uses the target model. If neither route is available, say which model or capability is missing and stop.

1. **Scope the change.** Identify what the change should do and which paths belong to it. For a PR, verify the head and use the merge base with its target branch. For a local branch, compare against its branch point with the intended base. Use `HEAD` if the request covers only uncommitted work. Include staged edits and relevant untracked files when reviewing the working tree. Keep unrelated edits intact. Run the checks that cover the change and record any existing failures.
2. **Review the first round.** Give the reviewer the intent, base, paths, current diff, and check results. Keep the files stable until the review returns. Ask the reviewer to inspect affected callers and return either approval or findings with stable IDs, file locations, and a concrete failing case. Distinguish blockers, other in-scope bugs, and optional suggestions. The reviewer only reads and reports. It must not start another reviewer.
3. **Verify and fix.** Check each finding against the code or a focused reproduction. Make the smallest fix for a confirmed bug, rerun the relevant checks, and record the result against its ID. Explain a declined finding with evidence. Add a regression test when it covers a realistic failure the existing checks miss. If the user requested review only, report the findings and leave fixes to them.
4. **Recheck the fixes.** Give the same reviewer the changes since the last round, the open IDs, and the check results. Have it inspect changed behavior and mark each finding resolved or still open. Stop on approval of the current behavior or when only optional suggestions remain. A failed or interrupted review leaves that round incomplete.
5. **Wrap up.** Allow up to three rounds by default. Extend to five if the user asks or if a concrete risk involving permissions, security, data loss, or concurrency remains open. Stop sooner if two exchanges leave the same dispute unresolved. Report the review mode, rounds, checks, fixes, and anything still open. Claim approval only when the final behavior was reviewed. Push or update a PR only when the user requested it.

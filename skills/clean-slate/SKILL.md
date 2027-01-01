---
name: clean-slate
description: Read-only architectural review of a codebase from first principles. Use when the user asks what you would build differently from scratch knowing the end goal, or invokes clean-slate by name.
---

# Clean slate

Audit the codebase as if you were rebuilding it from scratch knowing its actual end goal. Do not edit code or propose incremental lint fixes.

1. **Ground yourself in the repo.** Inspect the repository layout, largest files, recent git history, and any open PRs or in-flight branches so you do not recommend work already done.
2. **State the real goal.** Summarize in two sentences what the system actually has to accomplish and its hard constraints (platforms, security boundaries, backwards compatibility).
3. **Apply the deletion and consolidation test.** Look for duplicated state or logic across layers, parallel frontends or protocols doing the same job, brittle generated glue, god files mixing unrelated responsibilities, and missing observability or test seams. For every candidate, verify whether removing or merging it genuinely eliminates complexity instead of moving it around.
4. **Rank only high-leverage structural changes.** Return 3 to 6 concrete proposals ordered by impact. For each item, cite the exact file paths and sizes, explain what hurts today, and state the cleaner boundary or replacement. Skip style nits, speculative abstractions, and rewrites that do not pay back their cost.
5. **Name what to keep.** Briefly list the parts of the current architecture that already work well and should be left alone.

Wait for the user to pick an item before modifying any files.

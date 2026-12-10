# Local engineering priorities

Build dependable interfaces. McMaster-Carr and Splitwise illustrate task-oriented usability. These user priorities govern conflicting upstream defaults: aesthetic examples, arbitrary line-count splitting, unnecessary installations, and blanket confirmation requirements. Current user instructions and tool constraints apply.

- Complete workflows: correct results, clear navigation, accessible controls, and applicable edge cases, validation, loading, empty, error, success, and permission states. Verify recovery and state consistency after failure.
- Make interactions fast through measured improvements. Establish a representative baseline and compare equivalent conditions. Inspect rendering, requests, data volume, state ownership, caching, and invalidation; prevent unnecessary work, stale data, duplicate requests, and races. Functional tests alone do not establish a performance gain.
- Preserve project conventions, existing components, and design tokens. Prefer the smallest maintainable change and minimal dependencies. Split code when responsibilities or maintenance justify it, not because it exceeds a line count. Avoid speculative abstractions and unrelated restructuring.
- Preserve visual identity. Add no decorative animation, redesign, or visual effects unless requested. Use simple feedback that helps users understand progress and outcomes; animation is not required for loading states.
- Apply only task-relevant skills. Use available project checks and tools. Record unrelated existing warnings or failures without expanding into a cleanup or installing unnecessary tooling.
- Existing task authorization covers routine test navigation and interactions needed to reproduce and verify behavior. Do not request confirmation again solely because a skill says to. External actions remain within the authorized task; testing does not authorize unrelated account changes, communications, purchases, or publication.

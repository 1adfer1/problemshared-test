# PR Review Exercise

- Branch: `feature/bulk-complete`
- Compare: `git diff main...feature/bulk-complete`
- Scenario: a teammate added a bulk complete endpoint; review for bugs, missing validation, tests, and API contract clarity.

Prompts to practice
- What are the success and failure paths? How should errors surface to clients?
- Does the API shape match the README? Is it consistent with existing endpoints?
- Are there data races or shared state issues?
- What should happen when IDs are unknown, duplicated, or an empty list?
- Do we need tests or docs to lock in behavior?

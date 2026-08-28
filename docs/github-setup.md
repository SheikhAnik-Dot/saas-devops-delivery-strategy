# GitHub Repository Controls

After this repository is pushed to GitHub, protect the `main` branch with these controls where the account plan permits them:

1. Require a pull request before merging.
2. Require at least one approving review.
3. Dismiss stale approvals when new commits are pushed.
4. Require the `Quality and tests` and `Container build and smoke test` status checks.
5. Require conversation resolution before merge.
6. Block force pushes and branch deletion.
7. Apply the rule to administrators where appropriate.

After publication, optionally add a `.github/CODEOWNERS` file using the real GitHub username or team responsible for workflow and infrastructure changes.

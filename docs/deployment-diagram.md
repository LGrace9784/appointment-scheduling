# Deployment Workflow Diagram

The following diagram shows the planned path from source code to a verified release. Staging and production are logical target environments until a hosting provider is selected and configured.

```mermaid
flowchart TD
    A[Developer change] --> B[Pull request / push to main]
    B --> C[Code review]
    C --> D[Build frontend and prepare backend]
    D --> E[Automated tests, lint, SAST and dependency checks]
    E -->|Pass| F[Package versioned release artifact]
    E -->|Fail| X[Stop release; fix and rerun checks]
    F --> G[Deploy artifact to staging]
    G --> H[Staging functional and security verification]
    H -->|Pass| I[Release owner approval]
    H -->|Fail| X
    I --> J[Deploy same artifact to production]
    J --> K[Post-release verification and monitoring]
    K -->|Critical failure| L[Rollback to previous known-good release]
    K -->|Pass| M[Release complete]
```

**Figure 1. Secure deployment workflow.** Automated checks act as an early release gate. Staging verification and explicit production approval occur before release to production. Failed checks stop progression; a confirmed critical post-release failure invokes rollback.

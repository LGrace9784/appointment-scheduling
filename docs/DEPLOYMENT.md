# Secure Deployment Plan

## Purpose and scope
This plan describes how the Online Appointment Scheduling System moves from a developer change to a verified release. The application uses a React/Vite frontend, Python/FastAPI backend, and SQLite database. It defines a GitHub-based release process. This is a planned workflow; it does not claim that the application has already been deployed to hosted staging or production environments.

## Environments and release artifact
| Item | Purpose |
|---|---|
| Developer workstation | Code changes and local testing. |
| GitHub repository | Source control and automated workflow execution. |
| Staging | Planned pre-production environment for verification. |
| Production | Planned live environment for approved releases. |
| Release artifact | Frontend build output (`frontend/dist`) together with backend application source and its dependency manifest, identified by a Git commit SHA and release tag. |

A hosting provider and deployment target must be selected before provider-specific deployment commands can be configured.

## Deployment sequence
1. **Source:** A developer opens a pull request or pushes an approved change to `main`.
2. **Build:** The workflow checks out the selected commit, installs frontend and backend dependencies, and builds the Vite frontend.
3. **Test and security checks:** Automated tests, linting, static analysis, and dependency checks run. Failed required checks stop the release.
4. **Package:** The frontend build and backend source/dependency manifest are collected as a versioned release artifact. The source commit SHA is recorded.
5. **Deploy to staging:** The artifact is deployed using credentials held in a protected secret store, not in source code.
6. **Verify staging:** Check availability, login, appointment workflows, role restrictions, configuration, and security headers.
7. **Production approval:** The release owner reviews successful checks and staging evidence. Production requires manual approval through a protected GitHub Environment.
8. **Deploy production:** Deploy the same artifact verified in staging; do not rebuild a different artifact.
9. **Verify and monitor:** Complete the production checklist and review application logs and availability. A confirmed critical failure triggers rollback.

## Roles
| Role | Responsibility |
|---|---|
| Developer | Makes changes, runs local checks, and opens pull requests. |
| Reviewer | Reviews code and required check results before merge. |
| Release owner / maintainer | Approves production release, verifies deployment, and coordinates rollback. |
| Hosting/platform administrator | Maintains environments, permissions, backups, and deployment credentials. |

For a course or individual project, one person may perform multiple roles, but the review and approval steps should still be recorded.

## Release gates
A release must not proceed if the frontend build fails, required tests or security checks fail, a high-risk issue lacks an approved risk decision, required configuration or secrets are missing, staging verification fails, or production approval has not been recorded.

## Security risks reduced
**Unauthorized or unreviewed release:** Pull-request review, restricted production permissions, and manual approval reduce the chance that unreviewed code reaches production. This supports the application's role-based access-control requirements.

**Exposure of credentials:** Deployment credentials are stored in a protected secret store and supplied at deployment time. This reduces the risk of exposing token-signing keys, database connection details, or deployment tokens in source code, logs, or release artifacts.

**Vulnerable or broken release:** Build, test, static-analysis, and dependency checks act as release gates. Rechecking the application helps prevent regressions in security controls, including the CSP and response headers addressed during the previous milestone.

## Implementation status
This document defines the intended process. Automated checks will be implemented and demonstrated in Task 2. Staging and production deployment commands remain provider-specific and will be configured after a hosting platform is selected. No production deployment is claimed here.

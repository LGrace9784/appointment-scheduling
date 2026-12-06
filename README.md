Online Appointment Scheduling System

Project Overview

The Online Appointment Scheduling System is a proposed software made to allow users to make appointments while providing the staff with the ability to manage appointments and scheduling information.
The project emphasizes secure software development practices like data protection and authorization practices inside this program
This repository contains the project proposal, system analysis, security requirements, project backlog, and supporting documentation created for Milestone 1.

Project Goals

Provide clients with an easy way to request and manage appointments.
Allow selected staff to manage appointment schedules.
Protect client information through appropriate security measures.
Apply secure software development principles throughout the project lifecycle.
Design a system that is maintainable longterm.
Added an admin feature that allows special control

Documentation

The docs folder contains the project's milestone report, system context diagram, and supporting screenshots.

The Milestone 1 report covers:
Project proposal and secure development rationale
Stakeholder and system context analysis
Asset, trust boundary, and abuse case analysis
Security requirements and risk traceability
Societal and global security considerations
Project backlog and security implications

Security Considerations

Security is a serious consideration in the proposed system. Important areas include:

Secure user authentication
Role-based access control
Protection of client information
Input validation
Secure communication
Appropriate handling of appointment data
Protection against unauthorized access

All example data is purely artificial. No real data will be used in this program during the development stages

## Environment Configuration and Secure Setup

The application uses environment variables to separate configuration from application code. This helps prevent sensitive information from being exposed in the GitHub repository.

### Required Environment Variables

The application uses the following environment variables:

| Variable            | Location | Purpose                                        |
| ------------------- | -------- | ---------------------------------------------- |
| `VITE_API_BASE_URL` | Frontend | Specifies the backend API address.             |
| `DATABASE_URL`      | Backend  | Specifies the database connection string.      |
| `JWT_SECRET`        | Backend  | Used to sign and verify authentication tokens. |

### Local Setup

Environment files are excluded from Git and should be created locally.

1. Create a `.env` file in the `frontend` directory using `frontend/.env.example` as a template.
2. Create a `.env` file in the `backend` directory using `backend/.env.example` as a template.
3. Update the values to match the local development environment.
4. Install the frontend dependencies using `npm install` from the frontend directory.
5. Install backend dependencies using `pip install -r requirements.txt` from the backend directory.

### Secret Management

The JWT secret must be generated using a secure random value. For local development, Python can generate one with:

`python -c "import secrets; print(secrets.token_urlsafe(64))"`

The generated value should be placed in the backend environment file and never committed to Git.

Environment files are excluded through `.gitignore`. The repository contains example environment files with placeholder values so developers can configure the application without sharing actual credentials.

For production deployment, secrets should be stored in the hosting provider's protected environment-variable or secrets-management service. Access should be restricted to authorized personnel, and secrets should never appear in source code, screenshots, reports, or application logs.

Frontend environment variables beginning with `VITE_` are included in the client-side application when it is built. They must never contain passwords, private keys, or other sensitive credentials.

Project Status

Current Phase: Final Testing and Delivery

The project proposal, security analysis, and core application features have been implemented. ZAP and Bandit security testing has been completed, identified issues have been remediated, and final testing, administration, documentation, and deployment work remain.

## Project Backlog

### Completed

| ID    | Feature / Task                                                   | Status   | Notes                                                                                                    |
| ----- | ---------------------------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------- |
| US-01 | Create project proposal and system overview                      | Complete | Added to the README and milestone documentation                                                          |
| US-02 | Identify stakeholders, trust boundaries, assets, and abuse cases | Complete | Covered in the project documentation                                                                     |
| US-03 | Document security requirements and system architecture           | Complete | Context diagram, component diagram, and security documentation added                                     |
| US-04 | Create the React frontend structure                              | Complete | React and Vite application with routed pages                                                             |
| US-05 | Create the FastAPI backend structure                             | Complete | API application, database models, routes, and health endpoint                                            |
| US-06 | Allow users to register and log in                               | Complete | Registration and login routes use hashed passwords and JWT authentication                                |
| US-07 | Protect authenticated routes                                     | Complete | JWT authentication and protected frontend routes implemented                                             |
| US-08 | Implement role-based access control                              | Complete | Regular users and administrators have separate permissions                                               |
| US-09 | Schedule an appointment                                          | Complete | Authenticated users can submit appointment requests                                                      |
| US-10 | View appointments                                                | Complete | Users can view their own appointments; administrators can view all appointments                          |
| US-11 | Reschedule an appointment                                        | Complete | Appointment date updates are supported with future-date validation                                       |
| US-12 | Cancel an appointment                                            | Complete | Cancelled appointments can no longer be updated                                                          |
| US-13 | Prevent duplicate appointment times                              | Complete | Appointment updates check for an occupied time                                                           |
| US-14 | Add basic input validation                                       | Complete | Frontend fields and backend Pydantic validation added                                                    |
| US-15 | Add login rate limiting                                          | Complete | Login attempts are limited to five attempts per minute                                                   |
| US-16 | Add general error handling                                       | Complete | API and frontend error responses include user-friendly messages                                          |
| US-17 | Connect the frontend and backend                                 | Complete | API service functions use the configured backend base URL                                                |
| US-29 | Perform a security review                                        | Complete | Authentication, authorization, input handling, CORS, secrets, logging, and data protection were reviewed |
| US-35 | Run ZAP and Bandit security testing                              | Complete | Dynamic testing was performed with OWASP ZAP and static Python analysis was performed with Bandit        |
| US-36 | Remediate security testing findings                              | Complete | All issues identified as requiring remediation were fixed and the security backlog was reviewed          |

### In Progress

| ID    | Feature / Task                             | Priority | Notes                                                                                   |
| ----- | ------------------------------------------ | -------- | --------------------------------------------------------------------------------------- |
| US-18 | Build a functional administrator dashboard | High     | The route and access control exist, but appointment and user management controls remain |
| US-19 | Improve automated test coverage            | High     | Add backend and frontend tests for authentication and appointment workflows             |
| US-20 | Complete setup and run documentation       | Medium   | Add clear environment, database, backend, and frontend setup instructions               |

### Needs to Be Done

| ID    | Feature / Task                                        | Priority | Acceptance Criteria                                                                              |
| ----- | ----------------------------------------------------- | -------- | ------------------------------------------------------------------------------------------------ |
| US-21 | Add appointment confirmation and status notifications | Medium   | Users receive clear feedback when an appointment is scheduled, rescheduled, or cancelled         |
| US-22 | Implement service availability and staff scheduling   | High     | Available services and staff time slots are configurable and cannot be double-booked             |
| US-23 | Add administrator appointment management              | High     | Administrators can view, reschedule, cancel, and update the status of appointments               |
| US-24 | Add administrator user management                     | Medium   | Administrators can view users and manage permitted roles                                         |
| US-25 | Add account security enhancements                     | High     | Include password reset, stronger password rules, and account lockout or monitoring               |
| US-26 | Improve appointment search and filtering              | Medium   | Users and administrators can filter appointments by date, status, service, or customer           |
| US-27 | Add automated API tests                               | High     | Test registration, login, authorization, scheduling, rescheduling, cancellation, and validation  |
| US-28 | Add frontend component tests                          | Medium   | Test protected routes, forms, user actions, and error states                                     |
| US-30 | Improve database configuration                        | Medium   | Support environment-specific database settings and migration-based schema management             |
| US-31 | Add deployment configuration                          | Medium   | Provide production configuration for the frontend, backend, and environment variables            |
| US-32 | Add monitoring and application logging                | Medium   | Capture actionable application, authentication, and error events without exposing sensitive data |
| US-33 | Conduct final usability and accessibility review      | Medium   | Review keyboard use, labels, contrast, responsive layouts, and common user workflows             |
| US-34 | Prepare final project delivery materials              | Medium   | Update screenshots, documentation, demo instructions, and deployment evidence                    |

Engineer:
Logan Grace

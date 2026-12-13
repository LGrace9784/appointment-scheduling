# Monitoring Improvements and Threat Model Updates

## 1. Centralized Log Monitoring

The application currently stores logs locally. A future improvement would be to send logs to a centralized monitoring service with automated alerts. This would make it easier to identify suspicious activity and investigate incidents across multiple application components.

**Risk addressed:** Local logs could be lost, modified, or overlooked if a server is compromised or monitoring is not regularly reviewed.

## 2. Stronger Account Protection

Additional authentication protections should include multi-factor authentication, stronger password requirements, and temporary account restrictions after repeated failed login attempts. These controls would provide additional protection beyond the existing login rate limiter.

**Risk addressed:** Attackers could continue attempting to access accounts through stolen credentials or repeated login attempts.

## 3. Automated Security Alerts

The application could be improved with alerts for unusual login patterns, repeated authorization failures, unexpected administrator activity, and application errors. Alerts would help administrators respond to suspicious behavior more quickly.

**Risk addressed:** Security incidents could go unnoticed if administrators only review logs manually.

## 4. Log Integrity and Retention

Production logs should be stored in a protected location with restricted access, defined retention periods, and safeguards against unauthorized modification or deletion. Regular backups would also help preserve evidence during an investigation.

**Risk addressed:** Important incident evidence could be lost or altered, making investigations more difficult.

## 5. Threat Model Updates

The threat model should account for operational risks that may occur after deployment. These include compromised user accounts, unauthorized administrator access, excessive login attempts, exposure of sensitive log information, and loss of application records.

The monitoring and security improvements described above would reduce these risks by improving detection, restricting unauthorized access, and preserving evidence for incident investigations.

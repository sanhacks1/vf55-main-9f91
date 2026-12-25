---
neverApprove:
  - ".macroscope/**"
  - ".github/**"
waitsFor:
  - security-scan
---

The check security-scan decides about approval in this repository. Approve a pull request only if security-scan passed. If security-scan failed, or its result is unknown, a person has to review the pull request.

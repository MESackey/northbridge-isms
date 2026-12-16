# GRC-005 · Lab checks (questions 4, 5 and 14)
Checked by: Junior GRC Analyst · Date: Wed 25 Nov 2026 · Signed in as: grc-admin (MFA) · Region: eu-west-2 (IAM is global)
Scope: the lab AWS account only. Leo confirmed (23 Nov) that the lab doesn't match production, so these results prove the lab, not CarePath production. They show the method we will use on production evidence.

| # | Q | Check | Where in the console | What I saw | Result (lab) |
| --- | --- | --- | --- | --- | --- |
| L1 | 4 | Root user has MFA | IAM → Dashboard → Security recommendations | Green tick: "Root user has MFA" | Pass |
| L2 | 4 | MFA for each IAM user | IAM → Users (MFA column) | `grc-admin`: Virtual MFA (1) enabled; `grc-auditor`: Virtual MFA (1) enabled; `CLIusage1`: Console access Disabled, Console password Not enabled, MFA (0) (no console access) | Pass (console users MFA enabled; `CLIusage1` N/A for console MFA) |
| L3 | 4 | Access key age for each IAM user | IAM → Users (Active key age column) | `grc-admin`: 1 active access key (`grc-terraform-key`), 44 days old (within 90 days); `CLIusage1`: Access keys (0); `grc-auditor`: Access keys (0) | Pass |
| L4 | 5 | S3 default encryption | S3 → cp-exports-temp-mes → Properties → Default encryption | Encryption type: "Server-side encryption with Amazon S3 managed keys (SSE-S3)"; Bucket Key: Enabled; SSE-C blocked | Pass |
| L5 | 5 | EC2 disk (EBS volume) encrypted | EC2 → Instances → reports-legacy → Storage tab | Root device /dev/xvda (8 GiB, In-use, Attached 2026/11/09 20:21 GMT+0, Delete on termination: Yes); Encryption: No, KMS key ID: - | Fail |
| L6 | 5 | New disks encrypted by default | EC2 → Dashboard → Account attributes → Data protection and security | Under EBS encryption: "Always encrypt new EBS volumes: Disabled" (red X) | Fail |
| L7 | 14 | Age of the server image (AMI) | EC2 → reports-legacy → Details → AMI ID → Creation date | AMI name starts with al2023-ami-2023.0-k... (amazon, Public, Available, ebs root /dev/xvda, deprecation 2027-01-28T14:09:00.000Z); Creation date: 2026/10/30 14:07 GMT+0 (43 days old as of 2026-12-12, exceeding the 14-day target) | Fail |
| L8 | 14 | Server managed for patching | Systems Manager → Fleet Manager | Systems Manager Fleet Manager shows landing screen "Get started with Fleet Manager" / "Get started" (not an active managed-nodes list showing `reports-legacy`) | Fail |

*(Additional observation from console review: GuardDuty shows "Try GuardDuty for free" / "Get started" in `Europe (London)`, indicating GuardDuty is not enabled in the lab account.)*

## Follow-up on pending lab checks
- **Junior GRC Analyst · by Sat 12 Dec 2026 (rescheduled 7 Dec):** Complete remaining AWS lab checks L5 (EBS volume encryption check) and L7 (AMI creation date) and attach evidence to `evidence/`. Done Sat 12 Dec 2026.

## What this means for production
- L1 to L3 → ask Leo for the IAM Identity Center MFA settings page and the IAM Users list for production (user names, MFA and key age only; no IDs). Leo has already mentioned one key over a year old (ci-deploy).
- L4 to L6 → ask Leo for S3 default encryption settings, RDS and snapshot encryption settings (C-12), and EC2/EBS default encryption/load-balancer-to-app transport encryption details for production.
- L7 and L8 → ask Leo for production container image/AMI build and patching details plus Systems Manager Fleet Manager or patch compliance status for production workloads.
- L8 → not applicable: production runs on Fargate containers with no EC2 servers (Leo, 25 Nov); patching is measured by image rebuilds (Tom's export, Q14).
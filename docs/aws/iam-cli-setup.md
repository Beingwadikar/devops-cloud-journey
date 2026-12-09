# IAM and AWS CLI Setup

## Purpose
Move daily work off the root account and give automation a read-only identity.

## What I set up
- Console user `devops-learner` with MFA
- CLI user `cli-readonly` with `ReadOnlyAccess`
- AWS CLI v2 with profile `"readonly"` in `ap-south-1`

## Why
- Root account is for emergencies only.
- Least privilege prevents accidental changes.

## Verification
- `aws sts get-caller-identity` worked.
- `UnauthorizedOperation` was returned for a restricted action.
- Boto3 scan listed AWS resources successfully.

## Security notes
- Access keys stay in `~/.aws/credentials`.
- Keys are never committed to GitHub.
- MFA is enabled for daily use.

## Problems faced
AWS CLI installation and Git synchronization issues.

## Next
Use the `readonly` profile in Cloud Waste Guard.

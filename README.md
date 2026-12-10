# DevOps & Cloud Journey

BSc CS final-year student learning DevOps and Cloud from scratch, in public.
Goal: build 3 projects in 3 months, ending with **Cloud Waste Guard**, a tool that finds wasted spend in AWS accounts.

## Progress

| Day | Topic                                  | Status |
|-----|----------------------------------------|--------|
| 1   | Setup: GitHub, Git, Ubuntu (WSL)       | Done   |
| 2   | Linux and Git practice, networking     | Done   |
| 3   | Python basics, mock idle checker       | Done   |
| 4   | AWS account, budget alert, EC2 and SSH | Done   |
| 5   | IAM, AWS CLI and boto3 scan            | Done   |
| 6   | Terraform basics (local and S3)        | Done   |
| 7   | Week 1 review and documentation        | Done   |

## Projects
| # | Project                                  | Status |
|---|------------------------------------------|--------|
| 1 | Notes API (Docker, AWS, GitHub Actions)  |  Next  |
| 2 | Terraform and monitoring                 | Started (basics done)  |
| 3 | Cloud Waste Guard (read-only scan, savings estimate, approval before action)                                 | Planned |​‌
            

## Skills practiced so far
Linux, Git, Python, AWS (EC2, IAM, S3), AWS CLI, boto3, Terraform

## Planned design: Cloud Waste Guard
```mermaid
flowchart LR
  A[AWS account] -->|read-only role| B[Python + boto3 scanner]
  B --> C[Findings: idle EC2, unattached EBS, unused IPs]
  C --> D[Savings estimate and risk score]
  D --> E{Human approval}
  E -->|approved| F[Fix with audit log]
  E -->|rejected| G[No action]
```

## Repository layout
- `docs/`: daily notes, week reviews, runbooks, screenshots
- `python-basics/`: first Python programs
- `aws-practice/`: boto3 read-only scan
- `project-2-terraform/`: Terraform practice
- `project-1-notes-api/`: coming next
- `project-3-cloud-waste-guard/`: coming later

## Working principles
- Read-only by default, approval before any change
- Least privilege IAM, MFA on, no secrets in Git
- Every resource created for practice is destroyed the same day
- Everything is documented in English

## Contact
GitHub: Beingwadikar
LinkedIn: https://www.linkedin.com/in/shrikantwadikar/

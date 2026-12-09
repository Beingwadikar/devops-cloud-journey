```markdown
## Day 1: Environment Setup

**What I did:** Set up my GitHub profile, created the devops-cloud-journey repository, installed Git and Ubuntu (WSL), and practiced basic Linux commands.

**What I learned:**
- Git keeps a history of every change.
- WSL runs Linux inside Windows.

**Problem faced:** The command "wsl --install" only showed the help output.

**How I solved it:** Used "wsl --install -d Ubuntu" to install Ubuntu correctly.

**Next:** Linux and Git practice, networking basics.


## Day 2: Linux and Git Practice

**What I did:** Practiced Linux commands, tested networking with ping and curl, cloned the repository, and made my first Git commit and push.

**What I learned:**
- pwd shows the current directory.
- whoami shows the current user.
- grep searches text.
- chmod changes file permissions.

**Problem faced:** Git commit failed because user.name and user.email were not configured.

**How I solved it:** Configured Git identity using git config --global.

**Next:** Python basics.


## Day 3: Python Basics

**What I did:** Learned Python fundamentals and created hello.py, basics.py, idle_checker.py, and notes_cli.py.

**What I learned:**
- Variables store values.
- Loops repeat tasks.
- if/else statements make decisions.
- Functions help reuse code.
- Lists store multiple values.
- Dictionaries store key-value pairs.

**Problem faced:** Python files were executed from the wrong directory.

**How I solved it:** Navigated to the correct folder and ran the scripts again.

**Next:** AWS basics, budget alerts, EC2, and SSH.


## Day 4: AWS Account, Budget Alert and EC2

**What I did:** Created an AWS Free plan account, enabled MFA, configured a zero-spend budget, launched an EC2 instance, connected with SSH and terminated it.

**What I learned:**
- EC2 provides virtual servers in AWS.
- SSH key pairs are used for secure login.
- Security groups control network access.
- Terminating unused resources helps avoid costs.

**Problem faced:** SSH connection initially failed and instance termination was confusing.

**How I solved it:** Verified security group settings, used the correct key pair and terminated the instance from the AWS Console.

**Next:** Day 5: IAM User and AWS CLI.


## Day 5: IAM, AWS CLI and First Boto3 Scan

**What I did:** Created IAM users (devops-learner with MFA and cli-readonly), installed AWS CLI v2, configured a readonly profile, and ran my first boto3 EC2 scan.

**What I learned:**
- Root accounts should be used only for setup and emergencies.
- IAM users provide controlled access to AWS resources.
- Read-only permissions protect resources from accidental changes.
- Access keys must be stored securely and never committed to GitHub.

**Problem faced:** AWS CLI installation and Git synchronization issues.

**How I solved it:** Installed AWS CLI manually, configured the readonly profile, and fixed the Git repository state before continuing.

**Next:** Day 6: Terraform basics.


## Day 6: Terraform Basics and AWS S3 Infrastructure as Code

**What I did:** Installed Terraform on Ubuntu (WSL), updated `.gitignore` to exclude state and provider files, practiced local file workflows (`init`, `validate`, `plan`, `apply`, `destroy`), configured a least-privilege IAM user (`terraform-learner` with `AmazonS3FullAccess`) under AWS CLI profile `tf`, and provisioned and destroyed a private, versioned AWS S3 bucket (`aws_s3_bucket`, `aws_s3_bucket_public_access_block`, `aws_s3_bucket_versioning`).

**What I learned:**
- Terraform manages infrastructure declaratively using `.tf` configuration files and tracks live resources in `terraform.tfstate`.
- Always run `terraform plan` before `terraform apply` to preview changes safely.
- State files (`.tfstate`), `.terraform/` directories, and credentials must be excluded via `.gitignore` and never pushed to GitHub.
- Running `terraform destroy` cleans up all provisioned cloud resources to maintain $0.00 billing.

**Problem faced:** `terraform plan` failed with a `No valid credential sources found` error because the AWS provider block was not linked to the `tf` CLI profile.

**How I solved it:** Added `profile = "tf"` inside the `provider "aws"` block in `main.tf`, verified credentials with `aws sts get-caller-identity --profile tf`, applied the S3 resources, and destroyed them after verification.

**Next:** Day 7: Terraform variables, outputs, and EC2 provisioning.


| Day | Topic                                     | Status |
|-----|-------------------------------------------|--------|
|  1  | Setup: GitHub, Git, Ubuntu (WSL)          |  Done  |
|  2  | Linux and Git practice, networking        |  Done  |
|  3  | Python basics, mock idle checker          |  Done  |
|  4  | AWS account, budget alert, EC2 and SSH    |  Done  |
|  5  | IAM, AWS CLI and boto3 scan               |  Done  |
|  6  | Terraform basics and AWS S3 IaC           |  Done  |


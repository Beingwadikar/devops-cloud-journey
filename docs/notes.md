## Week 1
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


## Day 6: Terraform Basics

**What I did:** Installed Terraform and practiced the init, validate, plan, apply and destroy workflow, first with a local file and then with a real AWS S3 bucket. Created a separate least-privilege IAM user (S3 access only) for Terraform and destroyed all resources after testing.

**What I learned:**
- terraform plan previews changes before they happen.
- Terraform state tracks resources managed by Terraform.
- Least-privilege IAM users reduce risk and improve security.
- Terraform can detect configuration drift and recreate missing resources.

**Problem faced:** Terraform setup was initially confusing, especially configuring the AWS profile for Terraform.

**How I solved it:** Created the terraform-learner IAM user, configured the tf AWS CLI profile correctly, and verified access using aws sts get-caller-identity --profile tf.

**Next:** Week 1 review and documentation polish.

## Day 7: Week 1 Review and Documentation

**What I did:** Reviewed Days 1-6, completed a self-check, improved the README, organized project folders and prepared my first LinkedIn post.

**What I learned:**
- Documentation makes projects easier to understand and maintain.
- Terraform and Git troubleshooting are areas I need more practice with.

**Problem faced:** Repository cleanup and Git synchronization issues during the week.

**How I solved it:** Fixed the repository step by step, removed metadata files and verified all changes before pushing.

**Next:** Project 1: Notes API.


## Week 2 plan

- Day 8: Project 1 start, FastAPI or Flask, a Notes API with 3 endpoints
- Day 9: SQLite storage, test with curl
- Day 10: Dockerfile, run in a container
- Day 11: GitHub Actions: build and test on every push
- Day 12: Deploy on EC2 (create, deploy, destroy the same day)
- Day 13: Terraform for the EC2 setup
- Day 14: Week 2 review and Post 2


## Week 2

## Day 8: Notes API with FastAPI

**What I did:** Created Project 1, built a FastAPI Notes API with health, create, list and delete endpoints, tested it using curl and the Swagger UI, and wrote 5 automated tests with pytest.

**What I learned:**
- An endpoint is a specific API URL, and HTTP methods such as GET, POST and DELETE define what action is performed.
- Status codes help explain API responses. For example, 201 means created, 204 means successful with no content, 404 means not found and 422 means validation failed.
- Automated tests help verify that code still behaves correctly after changes.

**Problem faced:** Pytest initially discovered 0 tests because my test file was empty.

**How I solved it:** Added the required test cases to test_main.py and ran pytest again until all 5 tests passed.

**Next:** Day 9: Store notes in SQLite so data survives a restart.

## Day 9: Notes API with SQLite

**What I did:** Replaced in-memory note storage with SQLite and separated database operations into db.py. Verified that notes persist after restarting the API and completed 8 automated tests.

**What I learned:**
- SQLite stores data in a database file, allowing notes to survive server restarts.
- Parameterized SQL queries help prevent SQL injection.
- Temporary test databases keep tests isolated from application data.

**Problem faced:** Notes initially disappeared after restarting the server because main.py still used in-memory storage.

**How I solved it:** Updated main.py to use db.py, repeated the persistence test, and verified that all 8 automated tests passed.

**Next:** Package the Notes API using Docker.
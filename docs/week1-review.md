# Week 1 Review

## Self-check

1. What is the difference between a file path like /home/user and ~ in Linux?

/home/user is the full path to a user's home directory. ~ is a shortcut that points to the current user's home directory.

2. What does git add, git commit and git push each do?

git add prepares changes for a commit. git commit saves a snapshot of the changes locally. git push uploads local commits to GitHub.

3. In Python, what is a list and what is a dictionary? Give one example from idle_checker.py.

A list stores multiple values in order. A dictionary stores data as key-value pairs. In idle_checker.py, server details can be stored using keys such as name and CPU usage.

4. Why do we use an IAM user instead of the root account every day?

IAM users provide safer and limited access. The root account has full control and should be used only for important account-level tasks.

5. What are a key pair and a security group for in EC2?

A key pair is used for secure SSH login. A security group controls which network traffic is allowed to reach an EC2 instance.

6. Why did I terminate the EC2 instance the same day?

To avoid unnecessary costs and follow good cloud cost-management practices.

7. What does the ReadOnlyAccess policy prevent, and how did I prove it?

It prevents creating, deleting, or modifying AWS resources. I confirmed it when an AWS CLI action returned an UnauthorizedOperation error.

8. What does terraform plan show, and why read it before apply?

terraform plan shows what Terraform will create, update, or destroy before making changes. Reading it helps prevent mistakes.

9. What is the Terraform state file and why is it never committed?

The Terraform state file tracks resources managed by Terraform. It may contain sensitive information and should not be stored in GitHub.

10. What problem did I face this week and how did I solve it?

Git synchronization failed because Zone.Identifier metadata files were added accidentally. I removed the files, updated .gitignore, cleaned the repository, and pushed successfully.

## Confidence (1-5)

- Linux: 3  
- Git: 3  
- Python: 2  
- AWS basics: 3  
- IAM: 3  
- Terraform: 2

## Weak areas to revisit

- Git branching and troubleshooting
- Python fundamentals and data structures
- Terraform state management
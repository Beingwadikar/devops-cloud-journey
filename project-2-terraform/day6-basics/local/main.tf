
resource "local_file" "hello" {
  content  = "Hello from Terraform, Day 6\n"
  filename = "${path.module}/hello.txt"
}


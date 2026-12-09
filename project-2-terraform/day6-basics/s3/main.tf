terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-south-1"
  profile = "tf"
}

resource "aws_s3_bucket" "day6_demo" {
  bucket_prefix = "beingwadikar-day6-tf-"
  force_destroy = true

  tags = {
    Name        = "day6-terraform-demo"
    Environment = "learning"
    Owner       = "Shrikant"
  }
}

resource "aws_s3_bucket_public_access_block" "day6_demo" {
  bucket = aws_s3_bucket.day6_demo.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "day6_demo" {
  bucket = aws_s3_bucket.day6_demo.id

  versioning_configuration {
    status = "Enabled"
  }
}

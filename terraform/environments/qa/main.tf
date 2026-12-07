terraform {
  required_version = ">= 1.16.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-south-1"
}

module "qa_env" {
  source             = "../../modules/three-tier-env"
  env_name           = "qa"
  vpc_cidr           = "10.20.0.0/16"
  ecr_repository_url = "953744261311.dkr.ecr.ap-south-1.amazonaws.com/three-tier-backend"
  image_tag          = "qa-latest"
  desired_count      = 1
  enable_rds         = false
}

output "alb_dns_name" {
  value = module.qa_env.alb_dns_name
}

output "frontend_website_url" {
  value = module.qa_env.frontend_website_url
}

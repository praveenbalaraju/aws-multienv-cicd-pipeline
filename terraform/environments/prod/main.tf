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

module "prod_env" {
  source             = "../../modules/three-tier-env"
  env_name           = "prod"
  vpc_cidr           = "10.50.0.0/16"
  ecr_repository_url = "953744261311.dkr.ecr.ap-south-1.amazonaws.com/three-tier-backend"
  image_tag          = "prod-latest"
  desired_count      = 2
  enable_rds         = true
}

output "alb_dns_name" {
  value = module.prod_env.alb_dns_name
}

output "frontend_website_url" {
  value = module.prod_env.frontend_website_url
}

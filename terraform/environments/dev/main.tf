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

module "dev_env" {
  source             = "../../modules/three-tier-env"
  env_name           = "dev"
  vpc_cidr           = "10.10.0.0/16"
  ecr_repository_url = "953744261311.dkr.ecr.ap-south-1.amazonaws.com/three-tier-backend"
  image_tag          = "dev-latest"
  desired_count      = 1
  enable_rds         = false
}

output "alb_dns_name" {
  value = module.dev_env.alb_dns_name
}

output "frontend_bucket_name" {
  value = module.dev_env.frontend_bucket_name
}

output "frontend_website_url" {
  value = module.dev_env.frontend_website_url
}

output "ecs_cluster_name" {
  value = module.dev_env.ecs_cluster_name
}

output "ecs_service_name" {
  value = module.dev_env.ecs_service_name
}

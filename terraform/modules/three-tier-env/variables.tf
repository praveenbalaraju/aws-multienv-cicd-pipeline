variable "env_name" {
  type = string
}

variable "aws_region" {
  type    = string
  default = "ap-south-1"
}

variable "vpc_cidr" {
  type = string
}

variable "ecr_repository_url" {
  type = string
}

variable "image_tag" {
  type    = string
  default = "dev-latest"
}

variable "desired_count" {
  type    = number
  default = 1
}

variable "enable_rds" {
  type    = bool
  default = false
}

variable "db_password" {
  type      = string
  default   = "ChangeMeDev123!"
  sensitive = true
}

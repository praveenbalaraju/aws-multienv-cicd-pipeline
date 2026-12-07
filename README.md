# Multi-Environment AWS Three-Tier CI/CD Pipeline

Production-grade, three-tier cloud application and automated CI/CD promotion pipeline built with **Terraform**, **GitHub Actions (OIDC)**, **Docker**, **Amazon ECR**, **Amazon ECS Fargate**, **Application Load Balancer**, **Amazon S3**, and **Amazon RDS MySQL**.

## Architecture Overview

    [GitHub Actions CI/CD] --(AWS IAM OIDC / Keyless STS)--> [Amazon ECR: three-tier-backend]
                                                                           |
             +-------------------------------------------------------------+
             v
    [Tier 1: Amazon S3 Static Website] ---> [Tier 2: Application Load Balancer (HTTP:80)]
       (Decoupled config.js)                             |
                                                         v
                                            [Amazon ECS Fargate (Flask API :5000)]
                                                         |
                                                         v
                                            [Tier 3: Amazon RDS MySQL 8.0 (:3306)]

## Environment Matrix

| Environment | VPC CIDR | ECR Image Tag | ECS Desired Count | RDS MySQL | Deployment Trigger |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **DEV** | `10.10.0.0/16` | `dev-latest` | 1 | Disabled (Graceful Fallback) | Push to `dev` |
| **QA** | `10.20.0.0/16` | `qa-latest` | 1 | Disabled | Manual Promotion (`promote.yml`) |
| **STAGING** | `10.30.0.0/16` | `staging-latest` | 1 | Disabled | Manual Promotion (`promote.yml`) |
| **PRE-PROD** | `10.40.0.0/16` | `preprod-latest` | 2 | Enabled (`db.t4g.micro`) | Manual Promotion (`promote.yml`) |
| **PROD** | `10.50.0.0/16` | `prod-latest` | 2 | Enabled (`db.t4g.micro`) | Merge to `main` / Approval Gate |

## Key Engineering Highlights
- **Keyless AWS Authentication (OIDC):** Replaced long-lived IAM user keys in GitHub Secrets with short-lived STS tokens scoped strictly to the repository owner and repo ID (`token.actions.githubusercontent.com`).
- **Build Once, Promote Everywhere:** `ci.yml` builds and unit-tests (`pytest`) the container once on `dev`; `promote.yml` re-tags the verified ECR image manifest across `qa`, `staging`, `preprod`, and `prod` without rebuilding.
- **Reusable Terraform Module (`terraform/modules/three-tier-env`):** Parameterizes VPC CIDRs, task counts, and conditional RDS provisioning (`count = var.enable_rds ? 1 : 0`) to keep non-production costs minimal while preserving production parity.
- **Least-Privilege Network Isolation:** Security groups chain traffic strictly from `ALB (:80)` -> `ECS Fargate (:5000)` -> `RDS MySQL (:3306)`.

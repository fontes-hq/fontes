# Fontes infrastructure (Terraform)

Deploys Fontes into your own AWS account. Two parts, run in order:

| Folder | Purpose | State | Run |
|---|---|---|---|
| `bootstrap/` | Creates the S3 bucket that stores the main configuration's state | Local file | Once |
| `.` (this folder) | Everything else: DynamoDB, S3, ECR, ECS/Fargate, IAM, logs | The bootstrap bucket | Every change |

## Prerequisites

- Terraform 1.10 or later
- AWS credentials for the target account (for example `export AWS_PROFILE=<your-profile>`)

## Setup

```bash
# 1. Bootstrap (once): create the state bucket
cd terraform/bootstrap
cp terraform.tfvars.example terraform.tfvars   # set prefix and region
terraform init
terraform plan
terraform apply
terraform output -raw backend_hcl > ../backend.hcl

# 2. Main configuration
cd ..
cp terraform.tfvars.example terraform.tfvars   # set prefix, environment and region
terraform init -backend-config=backend.hcl
terraform plan
terraform apply
```

After setup, any change is `terraform plan` then `terraform apply` in this folder.

## Configuration

| Variable | Required | Default | Notes |
|---|---|---|---|
| `prefix` | yes | | Short name for your deployment, e.g. `acme`. 2–20 chars: lowercase letters, digits, hyphens |
| `region` | yes | | AWS region for all resources |
| `environment` | no | `prod` | e.g. `prod`, `staging` |
| `engine_image_tag` | no | `latest` | Engine image tag in ECR |
| `engine_cpu` / `engine_memory` | no | `512` / `1024` | Fargate task size |
| `engine_architecture` | no | `ARM64` | `ARM64` (cheaper) or `X86_64` |
| `log_retention_days` | no | `30` | |
| `tags` | no | `{}` | Extra tags on every resource |

Resources are named `<prefix>-<environment>-fontes-<purpose>`. S3 bucket names also end with your AWS account id, because bucket names are globally unique.

## Files you keep local

`terraform.tfvars`, `backend.hcl` and the bootstrap's `terraform.tfstate` are git-ignored. Back them up somewhere safe (for example a password manager); only the `*.example` files are committed.

## Notes

- The engine runs as run-and-exit Fargate tasks: no long-running services, so nothing costs compute while idle.
- The state bucket has `prevent_destroy` set; the DynamoDB table has deletion protection on.

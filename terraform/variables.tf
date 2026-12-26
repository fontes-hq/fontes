variable "prefix" {
  description = "Short name for this deployment's operator, e.g. \"acme\". Lowercase letters, digits and hyphens."
  type        = string

  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{1,19}$", var.prefix))
    error_message = "prefix must be 2-20 characters: lowercase letters, digits and hyphens, starting with a letter."
  }
}

variable "environment" {
  description = "Deployment environment, e.g. \"prod\" or \"staging\"."
  type        = string
  default     = "prod"

  validation {
    condition     = can(regex("^[a-z][a-z0-9]{1,9}$", var.environment))
    error_message = "environment must be 2-10 lowercase letters or digits, starting with a letter."
  }
}

variable "region" {
  description = "AWS region for all resources."
  type        = string
}

variable "tags" {
  description = "Extra tags applied to every resource."
  type        = map(string)
  default     = {}
}

variable "engine_image_tag" {
  description = "Tag of the engine container image in ECR."
  type        = string
  default     = "latest"
}

variable "engine_cpu" {
  description = "Fargate CPU units for an engine task (256, 512, 1024, ...)."
  type        = number
  default     = 512
}

variable "engine_memory" {
  description = "Fargate memory (MiB) for an engine task."
  type        = number
  default     = 1024
}

variable "engine_architecture" {
  description = "CPU architecture of the engine image: ARM64 (cheaper) or X86_64."
  type        = string
  default     = "ARM64"

  validation {
    condition     = contains(["ARM64", "X86_64"], var.engine_architecture)
    error_message = "engine_architecture must be ARM64 or X86_64."
  }
}

variable "log_retention_days" {
  description = "Days to keep engine logs."
  type        = number
  default     = 30
}

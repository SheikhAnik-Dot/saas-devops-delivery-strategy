variable "aws_region" {
  description = "AWS region used by the demonstration architecture."
  type        = string
  default     = "eu-west-1"
}

variable "application_name" {
  description = "Logical application name used for naming and tagging."
  type        = string
  default     = "saas-devops-demo"
}

variable "environment" {
  description = "Deployment environment."
  type        = string
  default     = "staging"

  validation {
    condition     = contains(["development", "staging", "production"], var.environment)
    error_message = "environment must be development, staging or production."
  }
}

variable "container_image" {
  description = "Immutable container image reference, ideally using a digest in production."
  type        = string
  default     = "public.ecr.aws/docker/library/python:3.12-slim"
}

variable "desired_count" {
  description = "Steady-state ECS task count."
  type        = number
  default     = 2

  validation {
    condition     = var.desired_count >= 2
    error_message = "desired_count must be at least 2 to avoid a single-task production design."
  }
}

variable "cost_centre" {
  description = "FinOps allocation tag."
  type        = string
  default     = "saas-platform"
}

variable "owner" {
  description = "Team responsible for the resource."
  type        = string
  default     = "platform-team"
}

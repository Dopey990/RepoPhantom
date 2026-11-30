# RepoPhantom infrastructure sketch. No resources are provisioned by this file.
terraform {
  required_version = ">= 1.5.0"
}

variable "project_name" {
  description = "RepoPhantom sample project name."
  type        = string
  default     = "repophantom-demo"
}

variable "api_token" {
  description = "Synthetic placeholder only; never use a real token here."
  type        = string
  sensitive   = true
  default     = "TOKEN_REPOPHANTOM_FAKE_NOT_A_CREDENTIAL"
}

output "project_name" {
  value = var.project_name
}

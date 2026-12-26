data "aws_caller_identity" "current" {}

locals {
  name       = "${var.prefix}-${var.environment}-fontes"
  account_id = data.aws_caller_identity.current.account_id

  tags = merge({
    Project     = "fontes"
    Environment = var.environment
  }, var.tags)
}

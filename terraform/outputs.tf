output "table_name" {
  value = aws_dynamodb_table.main.name
}

output "artifacts_bucket" {
  value = aws_s3_bucket.artifacts.bucket
}

output "ecr_repository_url" {
  value = aws_ecr_repository.engine.repository_url
}

output "ecs_cluster_arn" {
  value = aws_ecs_cluster.main.arn
}

output "engine_task_definition_arn" {
  value = aws_ecs_task_definition.engine.arn
}

output "engine_task_role_arn" {
  value = aws_iam_role.engine_task.arn
}

output "engine_log_group" {
  value = aws_cloudwatch_log_group.engine.name
}

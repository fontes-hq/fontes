# Engine: run-and-exit Fargate tasks. No ECS services, nothing runs while idle.

resource "aws_ecs_cluster" "main" {
  name = local.name

  setting {
    name  = "containerInsights"
    value = "disabled"
  }
}

resource "aws_cloudwatch_log_group" "engine" {
  name              = "/ecs/${local.name}-engine"
  retention_in_days = var.log_retention_days
}

data "aws_iam_policy_document" "ecs_tasks_assume" {
  statement {
    actions = ["sts:AssumeRole"]

    principals {
      type        = "Service"
      identifiers = ["ecs-tasks.amazonaws.com"]
    }
  }
}

# Execution role: lets ECS pull the image and write logs.
resource "aws_iam_role" "engine_execution" {
  name               = "${local.name}-engine-exec"
  assume_role_policy = data.aws_iam_policy_document.ecs_tasks_assume.json
}

resource "aws_iam_role_policy_attachment" "engine_execution" {
  role       = aws_iam_role.engine_execution.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AmazonECSTaskExecutionRolePolicy"
}

# Task role: what the engine code itself may do.
resource "aws_iam_role" "engine_task" {
  name               = "${local.name}-engine-task"
  assume_role_policy = data.aws_iam_policy_document.ecs_tasks_assume.json
}

data "aws_iam_policy_document" "engine_task" {
  statement {
    sid = "StateTable"
    actions = [
      "dynamodb:GetItem",
      "dynamodb:PutItem",
      "dynamodb:UpdateItem",
      "dynamodb:DeleteItem",
      "dynamodb:Query",
      "dynamodb:BatchGetItem",
      "dynamodb:BatchWriteItem",
      "dynamodb:ConditionCheckItem",
      "dynamodb:TransactWriteItems",
      "dynamodb:TransactGetItems",
    ]
    resources = [
      aws_dynamodb_table.main.arn,
      "${aws_dynamodb_table.main.arn}/index/*",
    ]
  }

  statement {
    sid       = "ArtifactsList"
    actions   = ["s3:ListBucket"]
    resources = [aws_s3_bucket.artifacts.arn]
  }

  statement {
    sid       = "ArtifactsObjects"
    actions   = ["s3:GetObject", "s3:GetObjectVersion", "s3:PutObject"]
    resources = ["${aws_s3_bucket.artifacts.arn}/*"]
  }
}

resource "aws_iam_role_policy" "engine_task" {
  name   = "engine"
  role   = aws_iam_role.engine_task.id
  policy = data.aws_iam_policy_document.engine_task.json
}

resource "aws_ecs_task_definition" "engine" {
  family                   = "${local.name}-engine"
  requires_compatibilities = ["FARGATE"]
  network_mode             = "awsvpc"
  cpu                      = var.engine_cpu
  memory                   = var.engine_memory
  execution_role_arn       = aws_iam_role.engine_execution.arn
  task_role_arn            = aws_iam_role.engine_task.arn

  runtime_platform {
    operating_system_family = "LINUX"
    cpu_architecture        = var.engine_architecture
  }

  container_definitions = jsonencode([{
    name      = "engine"
    image     = "${aws_ecr_repository.engine.repository_url}:${var.engine_image_tag}"
    essential = true

    environment = [
      { name = "FONTES_ENVIRONMENT", value = var.environment },
      { name = "FONTES_TABLE", value = aws_dynamodb_table.main.name },
      { name = "FONTES_ARTIFACTS_BUCKET", value = aws_s3_bucket.artifacts.bucket },
    ]

    logConfiguration = {
      logDriver = "awslogs"
      options = {
        awslogs-group         = aws_cloudwatch_log_group.engine.name
        awslogs-region        = var.region
        awslogs-stream-prefix = "engine"
      }
    }
  }])
}

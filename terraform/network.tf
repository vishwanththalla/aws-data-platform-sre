locals {
  subnets = {
    public-a = {
      cidr = "10.0.1.0/24"
      az   = "us-east-1a"
      tier = "public"
    }
    public-b = {
      cidr = "10.0.2.0/24"
      az   = "us-east-1b"
      tier = "public"
    }
    app-a = {
      cidr = "10.0.11.0/24"
      az   = "us-east-1a"
      tier = "app"
    }
    app-b = {
      cidr = "10.0.12.0/24"
      az   = "us-east-1b"
      tier = "app"
    }
    db-a = {
      cidr = "10.0.21.0/24"
      az   = "us-east-1a"
      tier = "database"
    }
    db-b = {
      cidr = "10.0.22.0/24"
      az   = "us-east-1b"
      tier = "database"
    }
  }
}

resource "aws_subnet" "main" {
  for_each = local.subnets

  vpc_id            = aws_vpc.main.id
  cidr_block        = each.value.cidr
  availability_zone = each.value.az

  map_public_ip_on_launch = false

  tags = {
    Name = "${var.project_name}-${each.key}"
    Tier = each.value.tier
  }
}

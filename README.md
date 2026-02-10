# Deploying a Dynamic Web Application on AWS (EC2 + RDS)

## Overview
Small end-to-end deployment of a dynamic web app on AWS: a web server on EC2 connects to a MySQL database on RDS and renders data.

## Architecture
- EC2: web server (Python app).
- RDS (MySQL): persistent database.
- Security Groups: only allow required traffic between EC2 and RDS.

> Diagram (recommended):
EC2 (App) ---> (3306) ---> RDS (MySQL)

## What I learned
- VPC/Security Groups basics for least-privilege connectivity.
- Practical DB bootstrapping (schema + table + CRUD).
- Dependency management on Linux environments.

## How to run (high level)
1) Create RDS MySQL instance + note endpoint.
2) Create EC2 instance and allow outbound to RDS; allow inbound HTTP/SSH as needed.
3) Configure app environment variables (see `.env.example`).
4) Run the app and verify it reads/writes to MySQL.

## Repo structure
- `app/` : web application code
- `db/`  : schema / migration scripts
- `docs/`: notes + screenshots

## Notes on commands
Instead of listing raw commands, I keep them as scripts:
- `scripts/ec2_setup.sh`
- `scripts/db_init.sql`

## Next improvements
- [ ] Dockerize and add `docker-compose` for local dev
- [ ] Add basic CI (lint/test)
- [ ] Add Terraform to provision EC2/RDS (optional)

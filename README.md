# FinBank — Open-Source DevSecOps Pipeline (GitHub Actions)

Companion to [finbank-aws-devsecops-pipeline](https://github.com/aba0405/finbank-aws-devsecops-pipeline).
Same FinBank scenario, same target architecture (ECS Fargate on AWS),
re-implemented with an open-source security stack on GitHub Actions to
contrast AWS-native vs. open-source DevSecOps approaches.

## Security stack
| Concern | Tool |
|---|---|
| Secrets | Gitleaks |
| SAST | Semgrep (custom rules) + SonarQube + CodeQL |
| SCA / deps | Trivy (fs) |
| Image scan | Trivy (image) |
| IaC scan | Trivy-config + Checkov |
| DAST | OWASP ZAP |
| AWS auth | GitHub OIDC (no static keys) |

## Contrast with Project 1
See [docs/contrast.md](docs/contrast.md).

## Proven security gates
_(gate-block demos land here in Phase 5)_

## Status
🚧 In progress — Phase 1 complete, starting Phase 2

## 📸 Evidence of Work

### Phase 1 — FastAPI app running
![FinBank API Swagger UI](docs/evidence/01-app-running.png)
*FastAPI FinBank app live locally with auto-generated Swagger docs.*

### Phase 2 — Terraform validated
![Terraform validate success](docs/evidence/02-terraform-validate.png)
*ECS Fargate + ALB infrastructure as Terraform — `terraform validate` passing clean.*
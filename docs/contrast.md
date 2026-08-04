# Project 1 (AWS-native) vs. Project 2 (Open-source)

| Concern | Project 1 (AWS-native) | Project 2 (open-source) |
|---|---|---|
| Orchestrator | CodePipeline V2 | GitHub Actions |
| Secrets | git-secrets | Gitleaks |
| SAST | Amazon Inspector | Semgrep (custom rules) + SonarQube + CodeQL |
| SCA / deps | Amazon Inspector | Trivy (fs/deps) |
| Image scan | Inspector (ECR) | Trivy (image) |
| IaC scan | (none native) | Trivy-config + Checkov |
| DAST | (none) | OWASP ZAP |
| Deploy target | ECS Fargate | ECS Fargate (identical) |
| Alerting | CloudWatch/SNS | GitHub summary + optional SNS |
| AWS auth | IAM roles | OIDC (no static keys) |
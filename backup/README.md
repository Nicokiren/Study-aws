# AWS Backup – Backups centralizados

O AWS Backup automatiza e centraliza backups de vários serviços: **EC2/EBS, RDS, Aurora, DynamoDB, EFS, S3, FSx** e outros.

## Conceitos

- **Backup vault**: cofre (criptografado com KMS) onde ficam os pontos de recuperação.
- **Backup plan**: regras de quando fazer o backup (cron), por quanto tempo reter e se deve copiar para outra região.
- **Seleção de recursos**: por ID ou por **tag** (`backup=true`), assim novos recursos entram sozinhos.
- **Vault Lock**: torna os backups imutáveis (proteção contra ransomware e exclusão acidental).
- **Cross-region / cross-account copy**: cópia para recuperação de desastres.

## RPO e RTO

- **RPO**: quanto de dados você aceita perder (define a frequência do backup).
- **RTO**: quanto tempo você aceita demorar para restaurar.

## Exemplo

[`template.yaml`](template.yaml) faz backup diário de recursos com a tag `backup=true`, retendo por 14 dias.

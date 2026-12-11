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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://backup/template.yaml
aws cloudformation deploy --template-file backup/template.yaml \
  --stack-name estudo-backup \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
aws backup list-backup-plans
# Marque um recurso para entrar no plano:
aws ec2 create-tags --resources vol-XXXX --tags Key=backup,Value=true
# Força um backup agora, sem esperar o agendamento:
aws backup start-backup-job --backup-vault-name NOME_DO_COFRE \
  --resource-arn ARN_DO_RECURSO --iam-role-arn ARN_ROLE_DO_BACKUP
aws backup list-backup-jobs --by-state COMPLETED
```

Para apagar a stack, o cofre precisa estar sem pontos de recuperação (`aws backup delete-recovery-point`).

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-backup
aws cloudformation wait stack-delete-complete --stack-name estudo-backup
```

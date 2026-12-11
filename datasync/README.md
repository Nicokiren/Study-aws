# DataSync – Transferência de dados em massa

Copia grandes volumes de dados entre **on-premises (NFS, SMB)**, **S3, EFS, FSx** e outras nuvens, de forma rápida, agendada e com verificação de integridade.

- Até 10× mais rápido que ferramentas manuais.
- **Agendamento**, filtros e preservação de metadados.
- Um **agente** roda no ambiente local e envia os dados criptografados.

## DataSync x Transfer Family x Snow Family

| Serviço | Uso |
|---------|-----|
| **DataSync** | Migração e sincronização online |
| **[Transfer Family](../transfer-family/)** | Parceiros enviando por SFTP/FTPS |
| **Snow Family** | Dispositivos físicos para muitos terabytes sem boa rede |

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Um agente DataSync (VM/EC2) ativado, ou origem/destino na própria AWS (S3, EFS)

**Rodar**

```bash
aws datasync create-location-s3 --s3-bucket-arn arn:aws:s3:::BUCKET_ORIGEM --s3-config BucketAccessRoleArn=ARN_ROLE
# Crie a segunda location (destino) e depois a tarefa:
aws datasync create-task --source-location-arn ARN_ORIGEM --destination-location-arn ARN_DESTINO
aws datasync start-task-execution --task-arn ARN_DA_TAREFA
```

**Validar o resultado**

```bash
aws datasync list-task-executions
aws datasync describe-task-execution --task-execution-arn ARN --query Status
```

**Limpar os recursos**

```bash
aws datasync delete-task --task-arn ARN_DA_TAREFA
aws datasync delete-location --location-arn ARN_ORIGEM
```

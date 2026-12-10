# CloudTrail – Auditoria de chamadas de API

O CloudTrail registra **quem fez o quê, quando e de onde** na sua conta: cada chamada de API (console, CLI, SDK).
Essencial para segurança, auditoria e investigação de incidentes.

## Conceitos

- **Event history**: últimos 90 dias de eventos de gerenciamento, grátis, sem configurar nada.
- **Trail**: envia os eventos para um bucket S3 (e opcionalmente CloudWatch Logs) para guardar por tempo indeterminado.
- **Management events**: operações no plano de controle (criar EC2, alterar IAM).
- **Data events**: operações de dados (`GetObject` no S3, invocações Lambda); pagos e opcionais.
- **Insights**: detecta atividade incomum de API.
- **Validação de integridade**: assinatura dos arquivos para provar que não foram alterados.

## Perguntas que ele responde

"Quem apagou esse bucket?", "Quem alterou este Security Group?". Consulte no console ou com o Athena.

## Exemplo

[`template.yaml`](template.yaml) cria um trail multi-região gravando em um bucket S3.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://cloudtrail/template.yaml
aws cloudformation deploy --template-file cloudtrail/template.yaml \
  --stack-name estudo-cloudtrail \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
aws cloudtrail describe-trails
aws cloudtrail get-trail-status --name NOME_DO_TRAIL --query IsLogging
# Gere um evento e procure (chega em alguns minutos):
aws cloudtrail lookup-events --max-results 5 --lookup-attributes AttributeKey=EventName,AttributeValue=CreateBucket
```

**Limpar os recursos**

```bash
aws s3 rm s3://NOME_DO_BUCKET_DE_LOGS --recursive
aws cloudformation delete-stack --stack-name estudo-cloudtrail
aws cloudformation wait stack-delete-complete --stack-name estudo-cloudtrail
```

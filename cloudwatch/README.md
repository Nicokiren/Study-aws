# CloudWatch

O CloudWatch é o serviço de **observabilidade** da AWS: reúne logs, métricas
e alarmes de praticamente todos os outros serviços.

## Conceitos principais

- **Logs**: organizados em *log groups* (um por aplicação/função) e
  *log streams* (um por instância/execução). Toda Lambda já envia o `print`
  para `/aws/lambda/NOME-DA-FUNCAO`.
- **Métricas**: números ao longo do tempo (CPU de uma EC2, erros de uma Lambda,
  mensagens numa fila SQS). Cada ponto tem *namespace*, *nome* e *dimensões*.
- **Alarmes**: observam uma métrica e mudam de estado (`OK`, `ALARM`,
  `INSUFFICIENT_DATA`). Podem notificar um tópico SNS.
- **Dashboards**: painéis com gráficos das métricas.
- **Logs Insights**: linguagem de consulta para pesquisar nos logs.
- **EventBridge** (antigo CloudWatch Events): agendamentos e reação a eventos.

## Retenção de logs

Por padrão, os logs **nunca expiram** e você paga pelo armazenamento.
Defina sempre uma retenção (ex.: 7 ou 30 dias).

## Exemplo de consulta no Logs Insights

```
fields @timestamp, @message
| filter @message like /ERROR/
| sort @timestamp desc
| limit 20
```

## Exemplo

O [`template.yaml`](template.yaml) cria:

- Um log group com retenção de 7 dias.
- Um tópico SNS para avisos.
- Um alarme que dispara quando a Lambda `estudo-ola` tiver erros
  (use a pasta [lambda](../lambda/) antes).

```bash
aws cloudformation deploy \
  --template-file cloudwatch/template.yaml \
  --stack-name estudo-cloudwatch \
  --parameter-overrides Email=voce@exemplo.com

# Ver logs em tempo real
aws logs tail /aws/lambda/estudo-ola --follow
```

> Dica: crie também um **alarme de cobrança** (métrica `EstimatedCharges`,
> disponível só em `us-east-1`) para não ter surpresas na fatura.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://cloudwatch/template.yaml
aws cloudformation deploy --template-file cloudwatch/template.yaml \
  --stack-name estudo-cloudwatch \
  --parameter-overrides Email=voce@exemplo.com
```

**Validar o resultado**

```bash
aws logs describe-log-groups --log-group-name-prefix /aws/lambda/estudo
aws cloudwatch describe-alarms --query 'MetricAlarms[].[AlarmName,StateValue]'
# Teste o alarme forçando a função a falhar e confirme o e-mail de assinatura do SNS
aws logs tail /aws/lambda/estudo-ola --follow
# Consulta Logs Insights
aws logs start-query --log-group-name /aws/lambda/estudo-ola \
  --start-time $(date -d '-1 hour' +%s) --end-time $(date +%s) \
  --query-string 'fields @timestamp, @message | limit 5'
```

Confirme a assinatura clicando no link do e-mail enviado pelo SNS. A função `estudo-ola` vem da pasta [lambda](../lambda/).

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-cloudwatch
aws cloudformation wait stack-delete-complete --stack-name estudo-cloudwatch
```

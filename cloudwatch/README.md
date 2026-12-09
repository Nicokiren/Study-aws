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

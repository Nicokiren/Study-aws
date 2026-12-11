# EventBridge – Barramento de eventos

O EventBridge recebe **eventos** (de serviços AWS, da sua aplicação ou de SaaS) e os encaminha para
**destinos** (Lambda, SQS, SNS, Step Functions...) conforme **regras**. É a base de arquiteturas orientadas a eventos.

## Conceitos

- **Event bus**: canal que recebe eventos. Existe um `default` com os eventos da AWS.
- **Evento**: JSON com `source`, `detail-type` e `detail`.
- **Regra**: filtro (*event pattern*) que escolhe quais eventos vão para quais destinos.
- **Schedule**: regra por horário (`rate(5 minutes)` ou `cron(...)`), substitui o antigo CloudWatch Events.
- **Pipes** e **Scheduler**: ligam origens a destinos com transformação e agendamentos pontuais.
- **Archive/Replay**: guarda eventos e permite reprocessá-los.

## EventBridge x SNS

SNS é mais simples e rápido para fan-out; EventBridge filtra por conteúdo do JSON, tem integrações com SaaS e agendamento.

## Exemplo

[`template.yaml`](template.yaml) cria uma regra que dispara uma Lambda a cada 5 minutos.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://eventbridge/template.yaml
aws cloudformation deploy --template-file eventbridge/template.yaml \
  --stack-name estudo-eventbridge \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
aws events list-rules --query 'Rules[].[Name,State,ScheduleExpression]'
# Envia um evento de teste ao barramento padrão
aws events put-events --entries '[{"Source":"estudo.app","DetailType":"teste","Detail":"{}"}]'
# Veja a execução da Lambda no CloudWatch Logs
aws logs describe-log-groups --log-group-name-prefix /aws/lambda/
```

Nome da função: `aws cloudformation list-stack-resources --stack-name estudo-eventbridge`. Regras agendadas disparam sozinhas; aguarde o intervalo.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-eventbridge
aws cloudformation wait stack-delete-complete --stack-name estudo-eventbridge
```

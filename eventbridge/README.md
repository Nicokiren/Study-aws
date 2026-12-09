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

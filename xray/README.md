# X-Ray – Rastreamento distribuído

O X-Ray acompanha uma requisição **por todos os serviços** que ela atravessa (API Gateway → Lambda → DynamoDB...), mostrando onde está a lentidão ou o erro.

## Conceitos

- **Trace**: caminho completo de uma requisição. **Segment/Subsegment**: cada etapa dentro dele.
- **Service map**: mapa visual das dependências com latência e taxa de erro.
- **Amostragem**: registra só parte das requisições para controlar custo.
- **Annotations/Metadata**: dados extras para filtrar e investigar.

## CloudWatch x X-Ray

CloudWatch mostra **métricas e logs** de cada serviço; X-Ray mostra a **jornada** de uma requisição entre eles.

## Ativar na Lambda

Marque *Active tracing* na função (ou `TracingConfig: { Mode: Active }` no CloudFormation) e instale `aws-xray-sdk` para instrumentar chamadas com boto3.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma Lambda ([lambda](../lambda/)) para ativar o rastreamento

**Rodar**

```bash
aws lambda update-function-configuration --function-name estudo-ola --tracing-config Mode=Active
aws lambda invoke --function-name estudo-ola --cli-binary-format raw-in-base64-out \
  --payload '{"nome":"Ana"}' /dev/null
```

**Validar o resultado**

```bash
aws xray get-trace-summaries --start-time $(date -d '-10 min' +%s) --end-time $(date +%s)
# Console: *CloudWatch > X-Ray traces > Trace map*
```

**Limpar os recursos**

```bash
aws lambda update-function-configuration --function-name estudo-ola --tracing-config Mode=PassThrough
```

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

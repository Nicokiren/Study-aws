# Step Functions – Orquestração de workflows

O Step Functions coordena vários serviços (Lambda, SQS, DynamoDB, ECS...) em um **fluxo visual** descrito
em JSON (linguagem **Amazon States Language**). Cada execução mostra o caminho percorrido e onde falhou.

## Tipos de state

| State | Função |
|-------|--------|
| `Task` | Executa uma ação (invoca uma Lambda, chama outro serviço) |
| `Choice` | Decisão condicional (if/else) |
| `Parallel` | Executa ramos ao mesmo tempo |
| `Map` | Repete para cada item de uma lista |
| `Wait` | Espera um tempo |
| `Pass`, `Succeed`, `Fail` | Transformar dados, terminar com sucesso ou erro |

## Standard x Express

- **Standard**: até 1 ano de duração, execução exatamente uma vez, histórico completo.
- **Express**: até 5 min, alto volume e menor custo, para streaming/IoT.

## Vantagens

Retentativas (`Retry`) e tratamento de erro (`Catch`) declarativos, sem código de controle nas Lambdas.

## Exemplo

[`template.yaml`](template.yaml) define uma máquina de estados com `Choice`, `Retry` e estados de término.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://step-functions/template.yaml
aws cloudformation deploy --template-file step-functions/template.yaml \
  --stack-name estudo-sfn \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
ARN=$(aws cloudformation describe-stacks --stack-name estudo-sfn --query "Stacks[0].Outputs[?OutputKey=='MaquinaArn'].OutputValue" --output text)
aws stepfunctions start-execution --state-machine-arn $ARN --input '{"pedido":1}'
aws stepfunctions list-executions --state-machine-arn $ARN
aws stepfunctions describe-execution --execution-arn ARN_DA_EXECUCAO --query '[status,output]'
```

O console mostra o grafo da execução com cada estado colorido: ótimo para depurar.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-sfn
aws cloudformation wait stack-delete-complete --stack-name estudo-sfn
```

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

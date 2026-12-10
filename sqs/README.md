# SQS – Simple Queue Service

O SQS é um serviço de **filas de mensagens**. Um sistema (produtor) coloca
mensagens na fila e outro (consumidor) as processa no seu próprio ritmo.
Isso **desacopla** os serviços: se o consumidor cair, as mensagens esperam na fila.

## Tipos de fila

| Tipo | Ordem | Entrega | Uso |
|------|-------|---------|-----|
| **Standard** | Melhor esforço | Pelo menos uma vez (pode duplicar) | Alto volume, maioria dos casos |
| **FIFO** | Garantida | Exatamente uma vez | Quando a ordem importa (ex.: pagamentos) |

## Ciclo de vida de uma mensagem

1. O produtor envia a mensagem (`SendMessage`).
2. O consumidor lê (`ReceiveMessage`). A mensagem fica **invisível** para os
   outros consumidores durante o **visibility timeout**.
3. Se o processamento der certo, o consumidor **apaga** a mensagem (`DeleteMessage`).
4. Se não apagar a tempo, ela volta a ficar visível e é processada de novo.

## Conceitos importantes

- **Visibility timeout**: tempo que a mensagem fica "reservada" (padrão 30 s).
- **Retenção**: quanto tempo a mensagem fica na fila (1 min a 14 dias; padrão 4 dias).
- **Long polling**: espera até 20 s por mensagens, economizando requisições.
- **Dead-letter queue (DLQ)**: fila para onde vão mensagens que falharam
  várias vezes, para análise posterior.
- **Integração com Lambda**: a Lambda pode consumir a fila automaticamente.

## Exemplo

- [`template.yaml`](template.yaml): fila principal com DLQ (após 3 falhas).
- [`exemplo.py`](exemplo.py): produtor e consumidor com boto3.

```bash
aws cloudformation deploy --template-file sqs/template.yaml --stack-name estudo-sqs
python sqs/exemplo.py
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)

**Rodar**

```bash
aws cloudformation deploy --template-file sqs/template.yaml --stack-name estudo-sqs
python sqs/exemplo.py
```

**Validar o resultado**

```bash
URL=$(aws sqs get-queue-url --queue-name estudo-pedidos --query QueueUrl --output text)
aws sqs get-queue-attributes --queue-url $URL --attribute-names ApproximateNumberOfMessages
```

Para testar a DLQ, receba uma mensagem várias vezes sem apagá-la: ela migra para `estudo-pedidos-dlq`.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-sqs
```

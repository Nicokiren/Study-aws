# Lambda

O Lambda executa seu código **sem servidor para gerenciar** (serverless).
Você envia a função, define o gatilho e paga apenas pelo tempo de execução.

## Conceitos principais

- **Função**: o código + configuração (runtime, memória, timeout).
- **Handler**: a função de entrada, ex.: `app.handler` = função `handler` do arquivo `app.py`.
- **Evento (event)**: o JSON que chega na função. O formato depende do gatilho.
- **Contexto (context)**: informações da execução (tempo restante, request id...).
- **Gatilhos (triggers)**: API Gateway, S3, SQS, SNS, EventBridge (agendamento), DynamoDB Streams...
- **Role de execução**: a role IAM que define o que a função pode acessar.

## Limites importantes

| Item | Limite |
|------|--------|
| Timeout máximo | 15 minutos |
| Memória | 128 MB a 10 GB (CPU cresce junto com a memória) |
| Pacote (zip) | 50 MB compactado / 250 MB descompactado |
| Armazenamento `/tmp` | 512 MB a 10 GB |

## Cold start

Na primeira chamada (ou após um tempo parada), a AWS precisa criar o ambiente:
isso é o **cold start**. Dicas para reduzir:

- Inicialize clientes (boto3, conexões) **fora** do handler, para reaproveitar.
- Mantenha o pacote pequeno.
- Use **Provisioned Concurrency** se a latência for crítica.

## Exemplo

- [`app.py`](app.py): função Python que recebe um nome e devolve uma saudação.
- [`template.yaml`](template.yaml): cria a função e a role de execução.

```bash
aws cloudformation deploy \
  --template-file lambda/template.yaml \
  --stack-name estudo-lambda \
  --capabilities CAPABILITY_IAM

# Invocar a função pela CLI
aws lambda invoke \
  --function-name estudo-ola \
  --cli-binary-format raw-in-base64-out \
  --payload '{"nome": "Ana"}' \
  resposta.json && cat resposta.json
```

Os logs (`print`) aparecem no CloudWatch Logs, no grupo `/aws/lambda/estudo-ola`.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://lambda/template.yaml
aws cloudformation deploy --template-file lambda/template.yaml \
  --stack-name estudo-lambda \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
aws lambda invoke --function-name estudo-ola \
  --cli-binary-format raw-in-base64-out --payload '{"nome":"Ana"}' saida.json
cat saida.json
aws logs tail /aws/lambda/estudo-ola --since 5m
```

Teste o handler localmente, sem AWS: dentro da pasta `lambda/`, rode `python -c "import app; print(app.handler({'nome':'Ana'}, None))"` (ajuste ao formato de evento que o handler espera).

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-lambda
aws cloudformation wait stack-delete-complete --stack-name estudo-lambda
```

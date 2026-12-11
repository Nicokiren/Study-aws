# API Gateway

O API Gateway cria **APIs HTTP** gerenciadas que ficam na frente de Lambdas,
outros serviços AWS ou servidores. Ele cuida de rotas, autenticação, CORS,
limites de requisição (throttling) e escala automática.

## Tipos de API

| Tipo | Quando usar |
|------|-------------|
| **HTTP API** | Mais simples e barata. Ideal para APIs com Lambda. |
| **REST API** | Mais recursos: API keys, planos de uso, validação, cache. |
| **WebSocket API** | Comunicação em tempo real (chats, jogos). |

Para estudo e para a maioria dos projetos novos, comece pela **HTTP API**.

## Conceitos principais

- **Rota**: método + caminho, ex.: `GET /ola` ou `POST /pedidos/{id}`.
- **Integração**: para onde a requisição vai (Lambda, URL HTTP, serviço AWS).
- **Stage**: ambiente da API (`dev`, `prod`). `$default` publica automaticamente.
- **Authorizer**: valida quem chama a API (JWT do Cognito, Lambda, IAM).
- **CORS**: libera chamadas vindas de um site em outro domínio.

## Fluxo de uma requisição

```
Cliente -> API Gateway -> (Authorizer) -> Lambda -> resposta -> Cliente
```

## Exemplo

O [`template.yaml`](template.yaml) cria uma HTTP API com a rota `GET /ola`
integrada a uma Lambda.

```bash
aws cloudformation deploy \
  --template-file api-gateway/template.yaml \
  --stack-name estudo-api \
  --capabilities CAPABILITY_IAM

# Pegar a URL da API nos outputs da stack
aws cloudformation describe-stacks --stack-name estudo-api \
  --query "Stacks[0].Outputs[?OutputKey=='UrlApi'].OutputValue" --output text

curl "https://SUA-URL/ola?nome=Ana"
```

Veja também a pasta [cognito](../cognito/) para proteger esta API com login.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://api-gateway/template.yaml
aws cloudformation deploy --template-file api-gateway/template.yaml \
  --stack-name estudo-api \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
URL=$(aws cloudformation describe-stacks --stack-name estudo-api --query "Stacks[0].Outputs[?OutputKey=='UrlApi'].OutputValue" --output text)
curl "$URL/ola?nome=Ana"
# Esperado: JSON com a saudação da Lambda
aws logs tail /aws/lambda/NOME_DA_FUNCAO --since 5m
```

Se vier `403`/`401`, a rota está protegida por authorizer: envie o header `Authorization: Bearer <token>` (veja [cognito](../cognito/)).

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-api
aws cloudformation wait stack-delete-complete --stack-name estudo-api
```

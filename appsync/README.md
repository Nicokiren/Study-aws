# AppSync – GraphQL gerenciado

O AppSync cria APIs **GraphQL** (e *pub/sub* em tempo real) conectadas a DynamoDB, Lambda, RDS, OpenSearch e HTTP.

## Conceitos

- **Schema**: define tipos, `Query` (leitura), `Mutation` (escrita) e `Subscription` (tempo real via WebSocket).
- **Data source**: de onde vêm os dados (tabela DynamoDB, função Lambda...).
- **Resolver**: liga um campo do schema a um data source. Pode ser JavaScript (APPSYNC_JS) ou VTL.
- **Pipeline resolver**: executa várias funções em sequência.
- **Autorização**: API key, Cognito ([cognito](../cognito/)), IAM, OIDC ou Lambda.
- **Cache** e **filtros** em subscriptions.

## AppSync x API Gateway

GraphQL deixa o cliente pedir **exatamente os campos** de que precisa (sem over/under-fetching) e junta
várias fontes numa só chamada. REST no [API Gateway](../api-gateway/) é mais simples para APIs pequenas.

## Exemplo

[`schema.graphql`](schema.graphql) define uma API de tarefas, pronta para ligar a uma tabela DynamoDB.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma tabela [DynamoDB](../dynamodb/) para ligar como fonte de dados

**Rodar**

```bash
aws appsync create-graphql-api --name estudo-tarefas --authentication-type API_KEY
# Use o ID retornado (apiId) nos próximos comandos
aws appsync start-schema-creation --api-id API_ID --definition fileb://appsync/schema.graphql
aws appsync create-api-key --api-id API_ID
# No console, crie a fonte de dados DynamoDB e os resolvers das queries/mutations.
```

**Validar o resultado**

```bash
aws appsync get-schema-creation-status --api-id API_ID   # status SUCCESS
# Teste com uma query no console (aba Queries) ou via HTTP:
curl -X POST URL_GRAPHQL -H "x-api-key: CHAVE" -H "Content-Type: application/json" \
  -d '{"query":"{ __typename }"}'
```

**Limpar os recursos**

```bash
aws appsync delete-graphql-api --api-id API_ID
```

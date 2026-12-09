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

# OpenSearch Service – Busca e análise de logs

Serviço gerenciado do **OpenSearch** (sucessor do Elasticsearch) para **busca de texto completo** e **análise de logs**.

## Usos

- Busca em sites e catálogos (relevância, sinônimos, autocompletar).
- Análise de logs e observabilidade, com **OpenSearch Dashboards** (parecido com o Kibana).
- Busca vetorial para aplicações de IA (RAG).

## Conceitos

- **Domínio**: cluster gerenciado. **Índice**: coleção de documentos JSON. **Shard**: parte do índice.
- **OpenSearch Serverless**: sem gerenciar nós.

## Exemplo de busca

```json
GET produtos/_search
{ "query": { "match": { "descricao": "tênis de corrida" } } }
```
Para chaves exatas, o [DynamoDB](../dynamodb/) é melhor; para buscar por texto, use o OpenSearch.

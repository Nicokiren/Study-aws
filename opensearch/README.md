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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Domínio de poucos nós (`t3.small.search`) **cobra por hora**

**Rodar**

```bash
aws opensearch create-domain --domain-name estudo-os --engine-version OpenSearch_2.13 \
  --cluster-config InstanceType=t3.small.search,InstanceCount=1 \
  --ebs-options EBSEnabled=true,VolumeType=gp3,VolumeSize=10
```

**Validar o resultado**

```bash
aws opensearch describe-domain --domain-name estudo-os --query 'DomainStatus.[Processing,Endpoint]'
# Quando Processing=false, indexe um documento com requisição assinada ou pelo Dashboards.
```

**Limpar os recursos**

```bash
aws opensearch delete-domain --domain-name estudo-os
```

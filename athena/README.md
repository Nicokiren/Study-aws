# Athena – SQL direto no S3

O Athena executa **consultas SQL em arquivos no S3** (CSV, JSON, Parquet), sem servidor para gerenciar.
Você paga **por dados lidos** (~US$ 5 por TB).

## Como funciona

1. Os arquivos ficam no S3.
2. Uma tabela externa (criada manualmente ou pelo Glue Crawler) descreve o esquema no **Glue Data Catalog**.
3. Você roda SQL no console, CLI ou SDK; o resultado vai para um bucket S3.

## Como reduzir custo e tempo

- Use formatos colunares (**Parquet/ORC**) e compactação.
- **Particione** por colunas usadas nos filtros (`ano`, `mes`).
- Selecione só as colunas necessárias (evite `SELECT *`).

## Casos de uso

Análise de logs (ALB, CloudTrail, CloudFront), data lakes e relatórios ad hoc.

## Exemplo

[`consulta.sql`](consulta.sql) cria uma tabela sobre CSVs e faz uma agregação.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Um bucket [S3](../s3/) com CSVs de vendas (ex.: `s3://SEU-BUCKET/vendas/`) e outro para resultados

**Rodar**

```bash
# Ajuste o LOCATION dentro de consulta.sql para o seu bucket, depois rode cada instrução:
aws athena start-query-execution --query-string "$(cat athena/consulta.sql)" \
  --result-configuration OutputLocation=s3://SEU-BUCKET-RESULTADOS/
```

**Validar o resultado**

```bash
aws athena get-query-execution --query-execution-id ID --query QueryExecution.Status.State   # SUCCEEDED
aws athena get-query-results --query-execution-id ID
```

O arquivo tem vários comandos SQL e o `start-query-execution` roda um por vez: execute cada instrução separadamente ou cole tudo no editor do console do Athena.

**Limpar os recursos**

```bash
aws athena start-query-execution --query-string 'DROP TABLE estudo.vendas' \
  --result-configuration OutputLocation=s3://SEU-BUCKET-RESULTADOS/
aws s3 rm s3://SEU-BUCKET-RESULTADOS/ --recursive
```

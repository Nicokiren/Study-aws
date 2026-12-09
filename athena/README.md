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

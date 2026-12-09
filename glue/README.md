# Glue – ETL e catálogo de dados

O Glue é um serviço **serverless de integração de dados**: descobre, cataloga e transforma dados
(ETL) entre S3, bancos e data warehouses.

## Componentes

- **Data Catalog**: catálogo central de bancos e tabelas (metadados). Athena, Redshift Spectrum e EMR o usam.
- **Crawler**: varre o S3, infere o esquema dos arquivos e cria as tabelas no catálogo.
- **Job ETL**: script Spark (Python/Scala) ou Python shell que transforma os dados.
- **Workflows e Triggers**: encadeiam e agendam crawlers e jobs.
- **Glue Studio / DataBrew**: criação visual de jobs e limpeza de dados sem código.

## Fluxo típico (data lake)

1. Arquivos CSV chegam em `s3://bucket/raw/`.
2. O **crawler** cataloga a tabela.
3. O **job** converte para **Parquet** particionado em `s3://bucket/curated/`.
4. O **Athena** consulta com SQL.

## Exemplo

[`job.py`](job.py) é um job Glue que converte CSV em Parquet.

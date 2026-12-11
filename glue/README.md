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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Bucket S3 com CSVs de origem e outro para o destino
- Uma role IAM para o Glue (`AWSGlueServiceRole`)

**Rodar**

```bash
aws s3 cp glue/job.py s3://SEU-BUCKET/scripts/job.py
aws glue create-job --name estudo-job --role ARN_DA_ROLE \
  --command Name=glueetl,ScriptLocation=s3://SEU-BUCKET/scripts/job.py,PythonVersion=3 \
  --glue-version 4.0 --number-of-workers 2 --worker-type G.1X
aws glue start-job-run --job-name estudo-job \
  --arguments '{"--ORIGEM":"s3://SEU-BUCKET/entrada/","--DESTINO":"s3://SEU-BUCKET/saida/"}'
```

**Validar o resultado**

```bash
aws glue get-job-runs --job-name estudo-job --query 'JobRuns[0].JobRunState'
aws s3 ls s3://SEU-BUCKET/saida/
```

**Limpar os recursos**

```bash
aws glue delete-job --job-name estudo-job
```

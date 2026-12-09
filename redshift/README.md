# Redshift – Data warehouse

O Redshift é o **data warehouse** da AWS: banco colunar e massivamente paralelo (MPP) para analisar
terabytes/petabytes com SQL. É voltado a **OLAP** (relatórios), não a transações (OLTP).

## Conceitos

- **Cluster** com um *leader node* e *compute nodes*, ou **Redshift Serverless** (paga por uso, em RPUs).
- **Armazenamento colunar**: lê só as colunas da consulta e comprime muito.
- **Distribution key / Sort key**: definem como as linhas se espalham e ordenam, afetando o desempenho.
- **COPY**: carga em massa a partir do S3 (a forma mais rápida de inserir dados).
- **Spectrum**: consulta tabelas do S3 sem carregá-las.
- **Data API**: executa SQL por HTTPS, sem conexão JDBC (ótimo para Lambda).

## Redshift x Athena

Athena: ad hoc e sem infraestrutura. Redshift: consultas frequentes, muitos usuários e joins pesados.

## Exemplo

[`exemplo.sql`](exemplo.sql) cria uma tabela e carrega dados do S3 com `COPY`.

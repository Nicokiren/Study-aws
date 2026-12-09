# QuickSight – BI e dashboards

Ferramenta de **Business Intelligence** serverless para criar painéis interativos e relatórios.

## Conceitos

- **Fontes de dados**: [Athena](../athena/), [Redshift](../redshift/), [RDS](../rds/), S3, Salesforce e outras.
- **SPICE**: motor em memória que acelera consultas.
- **Analysis** (criação) e **Dashboard** (publicação para os leitores).
- **Preço por usuário**, com leitores de baixo custo.
- **Q**: perguntas em linguagem natural sobre os dados.

Fluxo comum: S3 → Glue → Athena → QuickSight.

# QuickSight – BI e dashboards

Ferramenta de **Business Intelligence** serverless para criar painéis interativos e relatórios.

## Conceitos

- **Fontes de dados**: [Athena](../athena/), [Redshift](../redshift/), [RDS](../rds/), S3, Salesforce e outras.
- **SPICE**: motor em memória que acelera consultas.
- **Analysis** (criação) e **Dashboard** (publicação para os leitores).
- **Preço por usuário**, com leitores de baixo custo.
- **Q**: perguntas em linguagem natural sobre os dados.

Fluxo comum: S3 → Glue → Athena → QuickSight.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Assinatura do QuickSight (teste gratuito de 30 dias) e um conjunto de dados, ex.: tabela do [Athena](../athena/)

**Rodar**

```bash
# Principalmente pelo console: QuickSight > Datasets > New dataset > Athena
aws quicksight list-data-sets --aws-account-id $(aws sts get-caller-identity --query Account --output text)
```

**Validar o resultado**

```bash
aws quicksight list-dashboards --aws-account-id ID_DA_CONTA
# Abra a análise no console e confira os gráficos
```

**Limpar os recursos**

```bash
# Cancele a assinatura em *Manage QuickSight > Account settings* para parar a cobrança.
```

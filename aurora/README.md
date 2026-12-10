# Aurora

O Aurora é um banco relacional **compatível com MySQL e PostgreSQL**, criado pela AWS para ser mais rápido
e disponível que o RDS comum. Faz parte da família RDS.

## Arquitetura

- Os dados ficam num **volume compartilhado** que se replica em **6 cópias em 3 AZs**.
- Um cluster tem **1 instância writer** e até **15 readers** que leem o mesmo volume (lag de milissegundos).
- O **endpoint do cluster** sempre aponta para o writer; o **reader endpoint** balanceia entre os readers.
- O armazenamento cresce sozinho até 128 TB.

## Variações

| Opção | Característica |
|-------|----------------|
| **Aurora Serverless v2** | Escala a capacidade (ACUs) automaticamente conforme a carga |
| **Aurora Global Database** | Replicação entre regiões com latência baixa (DR) |
| **Aurora I/O-Optimized** | Preço fixo de I/O, bom para cargas muito intensas |

## Aurora x RDS

Aurora costuma ser mais cara, porém com failover em ~30 s, mais réplicas e melhor desempenho.
Para estudos pequenos, o RDS comum (pasta [rds](../rds/)) é mais barato.

## Exemplo

[`template.yaml`](template.yaml) cria um cluster Aurora PostgreSQL Serverless v2 que escala até 1 ACU.
Apague a stack ao terminar.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://aurora/template.yaml
aws cloudformation deploy --template-file aurora/template.yaml \
  --stack-name estudo-aurora
```

**Validar o resultado**

```bash
aws rds describe-db-clusters --query 'DBClusters[].[DBClusterIdentifier,Status,Endpoint]'
aws cloudformation describe-stacks --stack-name estudo-aurora --query "Stacks[0].Outputs[?OutputKey=='EndpointEscrita'].OutputValue" --output text
# A senha fica no Secrets Manager (ManageMasterUserPassword)
aws rds describe-db-clusters --query 'DBClusters[0].MasterUserSecret.SecretArn'
```

Conecte com `psql -h ENDPOINT -U admin_estudo -d postgres` a partir de uma máquina dentro da mesma VPC. O cluster Serverless v2 cobra por ACU/hora mesmo ocioso: apague ao terminar.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-aurora
aws cloudformation wait stack-delete-complete --stack-name estudo-aurora
```

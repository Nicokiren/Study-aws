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

# DMS – Database Migration Service

Migra bancos de dados **para a AWS** (ou entre bancos) com pouca ou nenhuma parada.

## Tipos de migração

- **Homogênea**: mesmo motor (ex.: MySQL → RDS MySQL).
- **Heterogênea**: motores diferentes (ex.: Oracle → Aurora PostgreSQL), usando a **Schema Conversion Tool (SCT)** para converter esquema e código.

## Modos de replicação

| Modo | Função |
|------|--------|
| **Full load** | Copia os dados existentes |
| **CDC** (Change Data Capture) | Replica as mudanças contínuas |
| **Full load + CDC** | Copia tudo e mantém sincronizado até o corte |

## Componentes

**Replication instance** (executa a tarefa), **endpoints** de origem e destino e **migration task**.

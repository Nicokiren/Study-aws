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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Um banco de origem e outro de destino acessíveis pela rede
- Instância de replicação e dois endpoints criados (console: *DMS > Endpoints*)

**Rodar**

```bash
aws dms create-replication-task --replication-task-identifier estudo-migracao \
  --source-endpoint-arn ARN_ORIGEM --target-endpoint-arn ARN_DESTINO \
  --replication-instance-arn ARN_INSTANCIA --migration-type full-load-and-cdc \
  --table-mappings file://mapeamento.json
aws dms start-replication-task --replication-task-arn ARN_TAREFA --start-replication-task-type start-replication
```

**Validar o resultado**

```bash
aws dms describe-replication-tasks --query 'ReplicationTasks[].[ReplicationTaskIdentifier,Status]'
aws dms describe-table-statistics --replication-task-arn ARN_TAREFA
```

**Limpar os recursos**

```bash
aws dms stop-replication-task --replication-task-arn ARN_TAREFA
aws dms delete-replication-task --replication-task-arn ARN_TAREFA
aws dms delete-replication-instance --replication-instance-arn ARN_INSTANCIA
```

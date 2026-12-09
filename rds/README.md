# RDS – Relational Database Service

O RDS é um **banco relacional gerenciado**: a AWS cuida de instalação, backups, patches e failover.
Engines: MySQL, PostgreSQL, MariaDB, Oracle, SQL Server (e Aurora, veja a pasta [aurora](../aurora/)).

## Conceitos

- **DB instance**: o servidor do banco (classe, ex.: `db.t4g.micro`, e armazenamento).
- **Multi-AZ**: réplica síncrona em outra AZ para **alta disponibilidade** (failover automático).
- **Read replica**: cópia assíncrona só para leitura, para **escalar consultas**.
- **Backups automáticos**: retenção de 0 a 35 dias, com restauração *point-in-time*.
- **Snapshots**: backups manuais que ficam até você apagar.
- **Subnet group**: subnets (privadas) onde o banco pode rodar.
- **RDS Proxy**: pool de conexões, muito útil para Lambda.

## RDS x DynamoDB

Use RDS quando precisa de SQL, joins e transações complexas; DynamoDB quando precisa de escala massiva e acesso por chave.

## Exemplo

[`template.yaml`](template.yaml) cria um PostgreSQL pequeno com a senha gerada pela própria AWS.

```bash
aws cloudformation deploy --template-file rds/template.yaml --stack-name estudo-rds
```
Atenção: apague a stack depois para não gerar custo.

# ElastiCache – Cache em memória

O ElastiCache oferece **Redis/Valkey** e **Memcached** gerenciados. Os dados ficam em memória,
com respostas em microssegundos. Serve para aliviar o banco de dados.

## Casos de uso

- **Cache** de consultas caras (padrão *cache-aside*).
- **Sessões** de usuários.
- **Rankings** e contadores (estruturas do Redis, como sorted sets).
- **Filas leves** e pub/sub.

## Redis x Memcached

| | Redis/Valkey | Memcached |
|---|---|---|
| Estruturas de dados | Listas, sets, hashes... | Só chave/valor |
| Persistência / réplicas | Sim | Não |
| Multi-AZ e failover | Sim | Não |
| Multi-thread | Limitado | Sim |

## Padrão cache-aside

1. A aplicação consulta o cache.
2. Se achou (*hit*), retorna.
3. Se não (*miss*), lê do banco, grava no cache com **TTL** e retorna.

## Exemplo

[`exemplo.py`](exemplo.py) mostra o padrão cache-aside com a biblioteca `redis`
(`pip install redis`). Ajuste o endpoint do seu cluster.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e `pip install redis`
- Um cluster ElastiCache for Redis/Valkey em uma sub-rede de uma VPC
- Rodar o script **de dentro da mesma VPC** (ex.: EC2); o ElastiCache não tem IP público

**Rodar**

```bash
# Troque o host em exemplo.py pelo endpoint do cluster
aws elasticache describe-cache-clusters --show-cache-node-info --query 'CacheClusters[].CacheNodes[].Endpoint'
python elasticache/exemplo.py
```

**Validar o resultado**

```bash
# A 1ª chamada busca no banco; a 2ª deve vir do cache (mais rápida)
redis-cli -h ENDPOINT keys '*'
```

**Limpar os recursos**

```bash
aws elasticache delete-cache-cluster --cache-cluster-id NOME_DO_CLUSTER
```

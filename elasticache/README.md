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

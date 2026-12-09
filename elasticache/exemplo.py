"""Padrão cache-aside com Redis (ElastiCache)."""
import json
import time

import redis

# Troque pelo endpoint do seu cluster (acessível só de dentro da VPC)
cache = redis.Redis(host="meu-cluster.xxxxxx.cache.amazonaws.com", port=6379, decode_responses=True)


def buscar_no_banco(user_id):
    time.sleep(1)  # simula uma consulta lenta
    return {"id": user_id, "nome": "Maria"}


def obter_usuario(user_id):
    chave = f"usuario:{user_id}"
    valor = cache.get(chave)
    if valor:  # cache hit
        return json.loads(valor)
    usuario = buscar_no_banco(user_id)  # cache miss
    cache.set(chave, json.dumps(usuario), ex=60)  # expira em 60 s
    return usuario


print(obter_usuario(1))  # lento (miss)
print(obter_usuario(1))  # rápido (hit)

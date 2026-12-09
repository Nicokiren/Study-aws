"""Operações básicas no DynamoDB com boto3 (tabela estudo-pedidos)."""
from decimal import Decimal

import boto3
from boto3.dynamodb.conditions import Key

tabela = boto3.resource("dynamodb").Table("estudo-pedidos")

# 1. Inserir itens (put_item substitui o item se a chave já existir)
tabela.put_item(Item={"usuarioId": "u1", "dataPedido": "2024-01-10", "total": Decimal("59.90")})
tabela.put_item(Item={"usuarioId": "u1", "dataPedido": "2024-02-05", "total": Decimal("120")})
tabela.put_item(Item={"usuarioId": "u2", "dataPedido": "2024-02-07", "total": Decimal("15")})

# 2. Buscar um item específico pela chave completa
item = tabela.get_item(Key={"usuarioId": "u1", "dataPedido": "2024-01-10"})
print("Item:", item.get("Item"))

# 3. Query: todos os pedidos do u1 a partir de fevereiro
resposta = tabela.query(
    KeyConditionExpression=Key("usuarioId").eq("u1") & Key("dataPedido").gte("2024-02-01")
)
print("Pedidos de u1 desde fevereiro:", resposta["Items"])

# 4. Atualizar só um atributo
tabela.update_item(
    Key={"usuarioId": "u2", "dataPedido": "2024-02-07"},
    UpdateExpression="SET pago = :p",
    ExpressionAttributeValues={":p": True},
)

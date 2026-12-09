"""Função Lambda simples: recebe um nome e devolve uma saudação."""
import json
import os

# Código fora do handler roda só no cold start e é reaproveitado
SAUDACAO = os.environ.get("SAUDACAO", "Olá")


def handler(event, context):
    # Quando chamada pelo API Gateway, o corpo vem como string em event["body"]
    if isinstance(event.get("body"), str):
        event = json.loads(event["body"] or "{}")

    nome = event.get("nome", "mundo")
    print(f"Recebido pedido para {nome}")  # vai para o CloudWatch Logs

    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"mensagem": f"{SAUDACAO}, {nome}!"}),
    }

"""Produtor e consumidor simples para a fila estudo-pedidos."""
import json

import boto3

sqs = boto3.client("sqs")
url = sqs.get_queue_url(QueueName="estudo-pedidos")["QueueUrl"]

# Produtor: envia 3 mensagens
for i in range(1, 4):
    sqs.send_message(QueueUrl=url, MessageBody=json.dumps({"pedido": i}))
print("Mensagens enviadas")

# Consumidor: lê até 10 mensagens, esperando até 5 s (long polling)
resposta = sqs.receive_message(QueueUrl=url, MaxNumberOfMessages=10, WaitTimeSeconds=5)
for msg in resposta.get("Messages", []):
    corpo = json.loads(msg["Body"])
    print("Processando pedido", corpo["pedido"])
    # Só apaga depois de processar com sucesso
    sqs.delete_message(QueueUrl=url, ReceiptHandle=msg["ReceiptHandle"])

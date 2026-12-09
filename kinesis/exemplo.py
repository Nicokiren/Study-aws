"""Produtor e consumidor simples do Kinesis Data Streams."""
import json

import boto3

kinesis = boto3.client("kinesis")
NOME = "estudo-cliques"

kinesis.create_stream(StreamName=NOME, StreamModeDetails={"StreamMode": "ON_DEMAND"})
kinesis.get_waiter("stream_exists").wait(StreamName=NOME)

# Produtor: a mesma partition key mantém a ordem dos eventos do usuário
for i in range(3):
    kinesis.put_record(
        StreamName=NOME,
        Data=json.dumps({"usuario": "ana", "clique": i}).encode(),
        PartitionKey="ana",
    )

# Consumidor: lê a partir do início do primeiro shard
shard = kinesis.list_shards(StreamName=NOME)["Shards"][0]["ShardId"]
it = kinesis.get_shard_iterator(StreamName=NOME, ShardId=shard, ShardIteratorType="TRIM_HORIZON")
for r in kinesis.get_records(ShardIterator=it["ShardIterator"])["Records"]:
    print(json.loads(r["Data"]))

# kinesis.delete_stream(StreamName=NOME)  # apague ao terminar

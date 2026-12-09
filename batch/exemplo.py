"""Envia um array job para o AWS Batch."""
import boto3

batch = boto3.client("batch")

resposta = batch.submit_job(
    jobName="estudo-processar-lotes",
    jobQueue="estudo-fila",           # criada antes no console ou via IaC
    jobDefinition="estudo-processador",
    arrayProperties={"size": 10},     # 10 cópias, índices 0 a 9
    containerOverrides={
        "environment": [{"name": "BUCKET", "value": "meu-bucket"}],
    },
)
print("Job enviado:", resposta["jobId"])
# Dentro do container, cada cópia lê AWS_BATCH_JOB_ARRAY_INDEX para saber qual pedaço processar

"""Conversa com um modelo do Bedrock usando a Converse API."""
import boto3

bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")

# Troque pelo ID de um modelo que você habilitou na sua conta
MODELO = "amazon.nova-lite-v1:0"

resposta = bedrock.converse(
    modelId=MODELO,
    messages=[{"role": "user", "content": [{"text": "Explique o S3 em duas frases."}]}],
    inferenceConfig={"maxTokens": 200, "temperature": 0.3},
)

print(resposta["output"]["message"]["content"][0]["text"])
print("Uso:", resposta["usage"])

"""Detecta objetos em uma imagem que está no S3."""
import boto3

rek = boto3.client("rekognition")

resposta = rek.detect_labels(
    Image={"S3Object": {"Bucket": "SEU-BUCKET", "Name": "foto.jpg"}},
    MaxLabels=10,
    MinConfidence=80,  # ignora resultados pouco confiáveis
)

for rotulo in resposta["Labels"]:
    print(f'{rotulo["Name"]}: {rotulo["Confidence"]:.1f}%')

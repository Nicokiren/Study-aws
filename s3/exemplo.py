"""Operações básicas no S3 com boto3.

Uso: python exemplo.py NOME-DO-BUCKET
"""
import sys

import boto3

s3 = boto3.client("s3")
bucket = sys.argv[1]

# 1. Upload de um conteúdo direto da memória
s3.put_object(Bucket=bucket, Key="notas/ola.txt", Body=b"Ola, S3!")

# 2. Listar objetos com um prefixo (equivalente a uma "pasta")
resposta = s3.list_objects_v2(Bucket=bucket, Prefix="notas/")
for obj in resposta.get("Contents", []):
    print(obj["Key"], obj["Size"], "bytes")

# 3. Ler o objeto de volta
conteudo = s3.get_object(Bucket=bucket, Key="notas/ola.txt")["Body"].read()
print("Conteúdo:", conteudo.decode())

# 4. Gerar uma URL temporária (5 minutos) para baixar o arquivo
url = s3.generate_presigned_url(
    "get_object",
    Params={"Bucket": bucket, "Key": "notas/ola.txt"},
    ExpiresIn=300,
)
print("URL pré-assinada:", url)

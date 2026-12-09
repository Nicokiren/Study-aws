"""Grava e lê parâmetros no SSM Parameter Store."""
import boto3

ssm = boto3.client("ssm")

# Configuração comum
ssm.put_parameter(Name="/estudo/app/ambiente", Value="dev", Type="String", Overwrite=True)

# Valor sensível: SecureString é criptografado com KMS
ssm.put_parameter(Name="/estudo/app/chave", Value="abc123", Type="SecureString", Overwrite=True)

# Lê todos os parâmetros do caminho, já descriptografados
resposta = ssm.get_parameters_by_path(Path="/estudo/app", WithDecryption=True)
for p in resposta["Parameters"]:
    print(p["Name"], "=", p["Value"])

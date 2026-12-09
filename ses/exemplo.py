"""Envia um e-mail com o SES."""
import boto3

ses = boto3.client("sesv2")

ses.send_email(
    FromEmailAddress="voce@seudominio.com",  # identidade verificada
    Destination={"ToAddresses": ["destino@exemplo.com"]},
    Content={
        "Simple": {
            "Subject": {"Data": "Olá do SES", "Charset": "UTF-8"},
            "Body": {
                "Text": {"Data": "Mensagem em texto puro.", "Charset": "UTF-8"},
                "Html": {"Data": "<h1>Olá!</h1><p>Mensagem em HTML.</p>", "Charset": "UTF-8"},
            },
        }
    },
)
print("E-mail enviado")

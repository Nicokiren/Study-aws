# Rekognition – Visão computacional

O Rekognition analisa **imagens e vídeos** com modelos prontos, sem precisar treinar nada.

## O que ele faz

- **Detecção de objetos e cenas** (`DetectLabels`).
- **Detecção e comparação de rostos** (`DetectFaces`, `CompareFaces`, `SearchFacesByImage`).
- **Texto em imagens** (`DetectText`) e **moderação de conteúdo** (`DetectModerationLabels`).
- **Celebridades** e equipamentos de proteção (EPI).
- **Custom Labels**: treina um modelo com suas próprias imagens.

## Padrão serverless comum

Upload no S3 → evento aciona uma Lambda → Lambda chama o Rekognition → resultado vai para o DynamoDB.

## Outros serviços de IA prontos

Textract (extrai texto de documentos), Comprehend (análise de texto), Transcribe (fala para texto),
Polly (texto para fala), Translate (tradução).

## Exemplo

[`exemplo.py`](exemplo.py) detecta rótulos em uma imagem do S3.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)
- Uma imagem no [S3](../s3/); ajuste bucket e nome do arquivo em `exemplo.py`

**Rodar**

```bash
aws s3 cp foto.jpg s3://SEU-BUCKET/foto.jpg
python rekognition/exemplo.py
```

**Validar o resultado**

```bash
# Esperado: linhas como `Dog: 98.7%`
aws rekognition detect-labels --image 'S3Object={Bucket=SEU-BUCKET,Name=foto.jpg}' --max-labels 5
```

**Limpar os recursos**

```bash
aws s3 rm s3://SEU-BUCKET/foto.jpg
```

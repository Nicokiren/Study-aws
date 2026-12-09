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

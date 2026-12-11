# Textract – Extração de texto de documentos

Extrai **texto, tabelas e formulários** de PDFs e imagens digitalizadas, indo além do OCR simples.

## Operações principais

| API | Retorna |
|-----|---------|
| `DetectDocumentText` | Linhas e palavras de texto |
| `AnalyzeDocument` | Tabelas, formulários (chave/valor) e assinaturas |
| `AnalyzeExpense` | Dados de notas fiscais e recibos |
| `AnalyzeID` | Dados de documentos de identidade |

## Exemplo

```python
import boto3

textract = boto3.client("textract")
r = textract.detect_document_text(
    Document={"S3Object": {"Bucket": "SEU-BUCKET", "Name": "nota.png"}}
)
for bloco in r["Blocks"]:
    if bloco["BlockType"] == "LINE":
        print(bloco["Text"])
```
Para PDFs de várias páginas, use as versões assíncronas (`StartDocumentTextDetection`).

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Imagem/PDF com texto no [S3](../s3/)

**Rodar**

```bash
aws s3 cp documento.png s3://SEU-BUCKET/documento.png
aws textract detect-document-text \
  --document 'S3Object={Bucket=SEU-BUCKET,Name=documento.png}' \
  --query 'Blocks[?BlockType==`LINE`].Text'
```

**Validar o resultado**

```bash
# Esperado: lista com as linhas de texto do documento
```

**Limpar os recursos**

```bash
aws s3 rm s3://SEU-BUCKET/documento.png
```

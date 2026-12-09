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

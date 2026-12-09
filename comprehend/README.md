# Comprehend – Análise de texto (NLP)

Extrai informações de textos sem treinar modelos.

| Recurso | O que faz |
|---------|-----------|
| **Sentimento** | Positivo, negativo, neutro ou misto |
| **Entidades** | Pessoas, lugares, organizações, datas |
| **Frases-chave** | Principais assuntos do texto |
| **Idioma** | Identifica a língua |
| **PII** | Detecta e oculta dados pessoais |
| **Classificação/entidades customizadas** | Modelos treinados com seus dados |

## Exemplo

```python
import boto3

c = boto3.client("comprehend")
r = c.detect_sentiment(Text="Adorei o atendimento, foi muito rápido!", LanguageCode="pt")
print(r["Sentiment"], r["SentimentScore"])
```
Usos: análise de avaliações, triagem de tickets e moderação de textos.

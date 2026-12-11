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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws comprehend detect-sentiment --language-code pt --text 'Adorei o atendimento, foi excelente!'
aws comprehend detect-entities --language-code pt --text 'A Maria viajou para São Paulo em janeiro.'
```

**Validar o resultado**

```bash
# Esperado: Sentiment POSITIVE e entidades PERSON/LOCATION/DATE
```

**Limpar os recursos**

```bash
# Sem recursos persistentes; cobra por unidade de texto analisada.
```

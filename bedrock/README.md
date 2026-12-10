# Amazon Bedrock – IA generativa

O Bedrock dá acesso por API a **modelos de fundação** (Meta, Amazon Nova, Mistral, Cohere e outros)
sem gerenciar servidores. Seus dados não são usados para treinar os modelos base.

## Recursos

- **Converse API**: interface única para conversar com diferentes modelos.
- **Knowledge Bases**: RAG gerenciado (busca em seus documentos do S3 e respostas com contexto).
- **Agents**: agentes que chamam APIs/Lambdas para executar tarefas.
- **Guardrails**: filtros de conteúdo, tópicos proibidos e remoção de dados pessoais.
- **Fine-tuning** e **Batch inference**: personalizar e processar em lote.

## Cuidados

- É preciso **habilitar o acesso ao modelo** no console (Model access) em cada região.
- O preço é por tokens de entrada e saída: limite `maxTokens`.
- Dê à Lambda/role só `bedrock:InvokeModel` nos modelos necessários.

## Exemplo

[`exemplo.py`](exemplo.py) usa a Converse API com boto3.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`) recente
- Acesso ao modelo `amazon.nova-lite-v1:0` liberado no console (*Bedrock > Model access*) na região `us-east-1`

**Rodar**

```bash
python bedrock/exemplo.py
```

**Validar o resultado**

```bash
# Esperado: a resposta do modelo impressa no terminal
aws bedrock list-foundation-models --region us-east-1 --query 'modelSummaries[?contains(modelId,`nova`)].modelId'
```

**Limpar os recursos**

```bash
# Não há recursos persistentes; a cobrança é por tokens. Nada a apagar.
```

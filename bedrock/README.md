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

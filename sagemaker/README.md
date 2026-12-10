# SageMaker – Machine Learning

O SageMaker cobre o ciclo completo de ML: preparar dados, treinar, ajustar, implantar e monitorar modelos.

## Principais recursos

| Recurso | Função |
|---------|--------|
| **Studio / Notebooks** | Ambiente (JupyterLab) para explorar dados e criar modelos |
| **Training jobs** | Treinam o modelo em instâncias que existem só durante o treino |
| **Endpoints (real-time)** | Modelo online com baixa latência (cobrado por hora ligado) |
| **Serverless / Async / Batch** | Inferência sob demanda, filas ou em lote |
| **Pipelines** | Automatiza etapas de ML (MLOps) |
| **JumpStart** | Modelos pré-treinados e soluções prontas |
| **Autopilot / Canvas** | AutoML e criação de modelos sem código |
| **Model Registry** | Versiona modelos e controla aprovação |

## Fluxo

1. Dados no S3 → 2. Treino → 3. Modelo salvo no S3 → 4. Deploy em endpoint → 5. Monitoramento.

## Custos

Endpoints e notebooks ligados cobram continuamente. **Exclua endpoints** e pare notebooks ao terminar.

## Exemplo

[`exemplo.py`](exemplo.py) treina um XGBoost e cria um endpoint com o SageMaker Python SDK.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Executar dentro do SageMaker Studio/notebook (usa `get_execution_role()`)
- `pip install sagemaker`
- Dados de treino CSV no S3 (veja o script)

**Rodar**

```bash
python sagemaker/exemplo.py   # treina e cria um endpoint em ml.t2.medium
```

**Validar o resultado**

```bash
aws sagemaker list-training-jobs --max-results 3
aws sagemaker list-endpoints
```

Endpoint ativo cobra por hora: apague sempre ao terminar.

**Limpar os recursos**

```bash
aws sagemaker delete-endpoint --endpoint-name NOME_DO_ENDPOINT
# Ou, no script: preditor.delete_endpoint()
```

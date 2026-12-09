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

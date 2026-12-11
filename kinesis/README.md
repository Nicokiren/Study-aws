# Kinesis – Dados em streaming

O Kinesis processa **fluxos contínuos de dados** em tempo real: logs, cliques, telemetria de IoT, transações.

## Serviços da família

| Serviço | Função |
|---------|--------|
| **Data Streams** | Fluxo durável e ordenado; você gerencia shards e consumidores |
| **Data Firehose** | Entrega dados prontos em S3, Redshift, OpenSearch (sem código, com buffer) |
| **Managed Service for Apache Flink** | Análise com SQL/Flink sobre o fluxo |

## Conceitos do Data Streams

- **Shard**: unidade de capacidade (1 MB/s ou 1000 registros/s de escrita; 2 MB/s de leitura).
- **Partition key**: define em qual shard cai o registro; mesma chave = mesma ordem.
- **Retenção**: 24 h por padrão, até 365 dias.
- Modo **on-demand** escala os shards automaticamente.

## Kinesis x SQS

SQS apaga a mensagem após consumir, tem um consumidor por mensagem. Kinesis guarda o fluxo e permite
**vários consumidores lerem o mesmo dado** e reprocessar.

## Exemplo

[`exemplo.py`](exemplo.py) cria um stream on-demand, envia registros e lê de volta.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)

**Rodar**

```bash
aws kinesis create-stream --stream-name estudo-cliques --shard-count 1
aws kinesis wait stream-exists --stream-name estudo-cliques
python kinesis/exemplo.py
```

**Validar o resultado**

```bash
aws kinesis describe-stream-summary --stream-name estudo-cliques
# O script imprime os registros lidos do shard
```

O stream cobra por shard-hora; apague logo após o teste.

**Limpar os recursos**

```bash
aws kinesis delete-stream --stream-name estudo-cliques
```

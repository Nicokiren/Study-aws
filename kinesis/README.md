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

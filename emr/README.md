# EMR – Big data com Spark e Hadoop

Executa **Apache Spark, Hadoop, Hive, Presto, Flink** e outros frameworks em clusters gerenciados, para processar volumes grandes de dados.

## Modelos

| Modelo | Característica |
|--------|----------------|
| **EMR on EC2** | Você controla nós e configurações |
| **EMR Serverless** | Envia o job e paga por uso, sem cluster |
| **EMR on EKS** | Roda jobs Spark em Kubernetes |

## EMR x Glue

Glue é ETL serverless mais simples. EMR dá mais controle, bibliotecas e ajustes de desempenho (e Spot para economizar).

Os dados ficam no **S3** (desacoplando armazenamento e computação), e o cluster pode ser temporário.

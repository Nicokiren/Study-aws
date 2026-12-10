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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Bucket S3 para logs e scripts
- Cluster EMR **cobra por hora**; use poucas instâncias

**Rodar**

```bash
aws emr create-cluster --name estudo-emr --release-label emr-7.1.0 \
  --applications Name=Spark --instance-type m5.xlarge --instance-count 2 \
  --use-default-roles --log-uri s3://SEU-BUCKET/logs/ --auto-terminate \
  --steps Type=Spark,Name=pi,Args=[--class,org.apache.spark.examples.SparkPi,/usr/lib/spark/examples/jars/spark-examples.jar,10]
```

**Validar o resultado**

```bash
aws emr list-clusters --active
aws emr describe-cluster --cluster-id j-XXXX --query Cluster.Status.State
aws s3 ls s3://SEU-BUCKET/logs/ --recursive | head
```

**Limpar os recursos**

```bash
aws emr terminate-clusters --cluster-ids j-XXXX
```

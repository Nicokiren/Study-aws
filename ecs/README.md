# ECS e Fargate – Containers

O **ECS (Elastic Container Service)** orquestra containers Docker. O **Fargate** é o modo *serverless*:
você define CPU/memória e a AWS cuida dos servidores. A alternativa é rodar em instâncias EC2 suas.

## Conceitos

| Termo | Significado |
|-------|-------------|
| **Cluster** | Agrupamento lógico onde as tarefas rodam |
| **Task definition** | "Receita" do container: imagem, CPU, memória, portas, variáveis |
| **Task** | Execução de uma task definition (um ou mais containers) |
| **Service** | Mantém N tasks rodando, substitui as que caem e integra com o load balancer |
| **Task role** | Permissões IAM que o **código** do container recebe |
| **Execution role** | Permissões para o ECS puxar a imagem do ECR e enviar logs |

## Fargate x EC2

- **Fargate**: sem gerenciar servidores, paga por vCPU/memória/segundo. Melhor para começar.
- **EC2**: mais barato em escala e permite GPU, mas você cuida das instâncias.

## Exemplo

[`template.yaml`](template.yaml) cria um cluster e um service Fargate rodando nginx.
Informe uma subnet pública da sua VPC e rode:

```bash
aws cloudformation deploy --template-file ecs/template.yaml --stack-name estudo-ecs \
  --capabilities CAPABILITY_IAM --parameter-overrides SubnetId=subnet-xxxx
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma VPC com sub-redes: use a padrão (`aws ec2 describe-subnets --filters Name=default-for-az,Values=true`) ou a stack da pasta [vpc](../vpc/)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://ecs/template.yaml
aws cloudformation deploy --template-file ecs/template.yaml \
  --stack-name estudo-ecs \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides SubnetId=subnet-XXXX
```

**Validar o resultado**

```bash
aws ecs list-clusters
aws ecs describe-services --cluster NOME_DO_CLUSTER --services NOME_DO_SERVICO --query 'services[0].[status,runningCount,desiredCount]'
aws ecs list-tasks --cluster NOME_DO_CLUSTER   # e `describe-tasks` para achar o IP público
```

Nomes reais: `aws cloudformation list-stack-resources --stack-name estudo-ecs`. A sub-rede precisa ter saída para a internet para baixar a imagem.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-ecs
aws cloudformation wait stack-delete-complete --stack-name estudo-ecs
```

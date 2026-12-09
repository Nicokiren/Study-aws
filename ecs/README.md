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

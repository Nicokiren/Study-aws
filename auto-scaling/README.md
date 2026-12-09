# Auto Scaling

O EC2 Auto Scaling mantém o **número certo de instâncias**: cria novas quando a carga sobe, remove quando cai
e substitui instâncias com problemas. Combinado ao [ELB](../elb/), forma a base de uma aplicação resiliente.

## Conceitos

- **Launch template**: modelo da instância (AMI, tipo, security group, user data).
- **Auto Scaling group (ASG)**: define mínimo, desejado e máximo, e as subnets/AZs.
- **Políticas de escala**:
  - *Target tracking*: mantém uma métrica no alvo (ex.: CPU média em 50%). A mais simples e recomendada.
  - *Step / simple*: reage a alarmes do CloudWatch.
  - *Scheduled*: horários conhecidos (ex.: sobe às 8h).
  - *Predictive*: prevê a demanda com machine learning.
- **Health checks** do EC2 e do ELB; **instance refresh** para atualizar a AMI sem parada.

## Outros serviços que escalam

ECS Service Auto Scaling, DynamoDB, Aurora e Lambda concurrency usam o **Application Auto Scaling**.

## Exemplo

[`template.yaml`](template.yaml) cria um ASG com política de CPU em 50%.

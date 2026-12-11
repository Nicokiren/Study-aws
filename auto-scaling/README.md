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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma VPC com sub-redes: use a padrão (`aws ec2 describe-subnets --filters Name=default-for-az,Values=true`) ou a stack da pasta [vpc](../vpc/)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://auto-scaling/template.yaml
aws cloudformation deploy --template-file auto-scaling/template.yaml \
  --stack-name estudo-asg \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides Subnets=subnet-aaa,subnet-bbb
```

**Validar o resultado**

```bash
aws autoscaling describe-auto-scaling-groups --query 'AutoScalingGroups[].[AutoScalingGroupName,DesiredCapacity,Instances[].InstanceId]'
aws autoscaling describe-scaling-activities --max-items 5
# Gere carga de CPU em uma instância (via SSM Session Manager) e veja o grupo crescer
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-asg
aws cloudformation wait stack-delete-complete --stack-name estudo-asg
```

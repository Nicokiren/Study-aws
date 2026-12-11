# EC2 – Elastic Compute Cloud

O EC2 oferece **máquinas virtuais** (instâncias) na nuvem. Você escolhe o
sistema operacional, o tamanho e tem controle total do servidor.

## Conceitos principais

- **AMI**: a "imagem" (sistema operacional + software) usada para criar a instância.
- **Tipo de instância**: define CPU e memória. Ex.: `t3.micro` (2 vCPU, 1 GB),
  `m5.large`, `c5.xlarge`. A letra indica a família (t = uso geral/burst,
  c = CPU, r = memória).
- **Key pair**: par de chaves para acesso SSH.
- **Security group**: firewall virtual da instância (portas liberadas).
- **EBS**: disco da instância, que persiste mesmo se ela for parada.
- **VPC / Subnet**: a rede onde a instância vive.
- **User data**: script executado na primeira inicialização.
- **IAM Instance Profile**: role anexada à instância (nunca guarde chaves nela).

## Modelos de compra

| Modelo | Característica |
|--------|----------------|
| **On-demand** | Paga por segundo, sem compromisso |
| **Reserved / Savings Plans** | Desconto de até ~70% com compromisso de 1 a 3 anos |
| **Spot** | Até ~90% mais barato, mas pode ser interrompida |

## Estados da instância

`pending` -> `running` -> `stopping` -> `stopped` -> `terminated`.
Parada (`stopped`) não cobra computação, mas o disco EBS continua cobrando.
`terminated` apaga a instância.

## Auto Scaling e Load Balancer

Em produção, use um **Auto Scaling Group** para criar/remover instâncias
conforme a carga e um **Application Load Balancer** para distribuí-la.

## EC2 x Lambda

Use EC2 quando precisar de processos longos, software específico ou
controle do sistema. Use Lambda para tarefas curtas e orientadas a eventos.

## Exemplo

O [`template.yaml`](template.yaml) cria uma `t3.micro` com Amazon Linux e
um servidor web simples, sem SSH aberto (acesso via SSM Session Manager).

```bash
aws cloudformation deploy \
  --template-file ec2/template.yaml \
  --stack-name estudo-ec2 \
  --capabilities CAPABILITY_IAM

# IP público (nos outputs da stack) -> abra no navegador

# Acessar o terminal sem SSH
aws ssm start-session --target ID_DA_INSTANCIA
```

> **Atenção:** apague a stack ao terminar para não gerar custos.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://ec2/template.yaml
aws cloudformation deploy --template-file ec2/template.yaml \
  --stack-name estudo-ec2 \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
ID=$(aws cloudformation describe-stacks --stack-name estudo-ec2 --query "Stacks[0].Outputs[?OutputKey=='IdInstancia'].OutputValue" --output text)
aws ec2 describe-instances --instance-ids $ID --query 'Reservations[].Instances[].State.Name'
aws cloudformation describe-stacks --stack-name estudo-ec2 --query "Stacks[0].Outputs[?OutputKey=='IpPublico'].OutputValue" --output text
# Acesso sem chave SSH, pelo Systems Manager:
aws ssm start-session --target $ID
```

`start-session` exige o plugin do Session Manager para a CLI. Instâncias fora do free tier cobram por hora.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-ec2
aws cloudformation wait stack-delete-complete --stack-name estudo-ec2
```

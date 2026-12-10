# VPC – Virtual Private Cloud

A VPC é a **rede privada virtual** onde ficam os seus recursos (EC2, RDS, Lambda em VPC etc.).
Você define a faixa de IPs e como o tráfego entra e sai.

## Componentes

| Componente | Função |
|------------|--------|
| **CIDR** | Faixa de IPs da VPC (ex.: `10.0.0.0/16`) |
| **Subnet pública** | Tem rota para o Internet Gateway; recursos podem ter IP público |
| **Subnet privada** | Sem acesso direto da internet; ideal para bancos e aplicações |
| **Internet Gateway (IGW)** | Porta de entrada/saída para a internet |
| **NAT Gateway** | Permite que subnets privadas **saiam** para a internet (cobrado por hora!) |
| **Route Table** | Tabelas de rotas associadas às subnets |
| **Security Group** | Firewall **com estado** no nível da instância (só regras de permissão) |
| **Network ACL** | Firewall **sem estado** no nível da subnet (permite e nega) |
| **VPC Endpoint** | Acessa serviços AWS (S3, DynamoDB) sem passar pela internet |

## Boas práticas

- Use pelo menos 2 Availability Zones para alta disponibilidade.
- Coloque bancos de dados em subnets privadas.
- Prefira VPC Endpoints (gateway é gratuito para S3/DynamoDB) a NAT Gateway.

## Exemplo

[`template.yaml`](template.yaml) cria uma VPC com uma subnet pública, Internet Gateway e rota padrão
(sem NAT Gateway, para não gerar custo).

```bash
aws cloudformation deploy --template-file vpc/template.yaml --stack-name estudo-vpc
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://vpc/template.yaml
aws cloudformation deploy --template-file vpc/template.yaml \
  --stack-name estudo-vpc
```

**Validar o resultado**

```bash
aws cloudformation describe-stacks --stack-name estudo-vpc --query "Stacks[0].Outputs[?OutputKey=='VpcId'].OutputValue" --output text
aws ec2 describe-subnets --filters Name=vpc-id,Values=VPC_ID \
  --query 'Subnets[].[SubnetId,CidrBlock,AvailabilityZone]'
aws ec2 describe-route-tables --filters Name=vpc-id,Values=VPC_ID
```

VPC, sub-redes e Internet Gateway são gratuitos; NAT Gateway (se adicionar) cobra por hora.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-vpc
aws cloudformation wait stack-delete-complete --stack-name estudo-vpc
```

# ELB – Elastic Load Balancing

O ELB distribui o tráfego entre vários destinos (EC2, containers, IPs, Lambda) em várias AZs,
verificando a saúde de cada um e enviando requisições só aos saudáveis.

## Tipos

| Tipo | Camada | Uso |
|------|--------|-----|
| **ALB** (Application) | 7 (HTTP/HTTPS) | Roteamento por caminho/host, WebSocket, gRPC, autenticação Cognito, WAF |
| **NLB** (Network) | 4 (TCP/UDP/TLS) | Altíssimo desempenho, IP estático, baixa latência |
| **GWLB** (Gateway) | 3 | Appliances de segurança de terceiros (firewalls) |

## Conceitos do ALB

- **Listener**: porta/protocolo que escuta (80, 443).
- **Rule**: condição (`/api/*`, cabeçalho) e ação (encaminhar, redirecionar, resposta fixa).
- **Target group**: conjunto de destinos com **health check**.
- **Certificado TLS** gratuito pelo ACM; **sticky sessions** opcionais.

## Exemplo

[`template.yaml`](template.yaml) cria um ALB com listener HTTP e target group.
Informe duas subnets públicas (de AZs diferentes) e o security group.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma VPC com 2 sub-redes públicas em zonas diferentes (veja [vpc](../vpc/))

**Rodar**

```bash
aws cloudformation validate-template --template-body file://elb/template.yaml
aws cloudformation deploy --template-file elb/template.yaml \
  --stack-name estudo-elb \
  --parameter-overrides VpcId=vpc-XXXX Subnets=subnet-aaa,subnet-bbb SecurityGroupId=sg-XXXX
```

**Validar o resultado**

```bash
DNS=$(aws cloudformation describe-stacks --stack-name estudo-elb --query "Stacks[0].Outputs[?OutputKey=='Dns'].OutputValue" --output text)
curl -i http://$DNS/
aws elbv2 describe-target-health --target-group-arn ARN_DO_TARGET_GROUP
```

Sem alvos registrados o ALB responde `503`; registre uma instância [EC2](../ec2/) no target group para ver `200`.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-elb
aws cloudformation wait stack-delete-complete --stack-name estudo-elb
```

# PrivateLink e VPC Endpoints

Acessa serviços **sem passar pela internet pública**, mantendo o tráfego dentro da rede AWS.

| Tipo | Serviços | Custo |
|------|----------|-------|
| **Gateway endpoint** | S3 e DynamoDB (via tabela de rotas) | **Gratuito** |
| **Interface endpoint** (PrivateLink) | A maioria dos serviços AWS e serviços de terceiros (ENI na sua subnet) | Por hora e por GB |

## Para publicar o seu serviço

O **endpoint service** expõe um NLB para outras VPCs/contas como se fosse local, sem peering e sem expor toda a rede.

## Exemplo (gateway endpoint para S3)

```yaml
EndpointS3:
  Type: AWS::EC2::VPCEndpoint
  Properties:
    VpcId: !Ref Vpc
    ServiceName: !Sub com.amazonaws.${AWS::Region}.s3
    RouteTableIds: [!Ref TabelaRotasPrivada]
```
Subnets privadas passam a acessar o S3 sem NAT Gateway, economizando custo.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma VPC (veja [vpc](../vpc/)) e um security group que libere a porta 443

**Rodar**

```bash
# Endpoint de interface para o SQS, sem sair para a internet
aws ec2 create-vpc-endpoint --vpc-id vpc-XXXX --vpc-endpoint-type Interface \
  --service-name com.amazonaws.us-east-1.sqs \
  --subnet-ids subnet-XXXX --security-group-ids sg-XXXX
```

**Validar o resultado**

```bash
aws ec2 describe-vpc-endpoints --query 'VpcEndpoints[].[VpcEndpointId,State]'
# De uma EC2 na VPC, o nome do serviço deve resolver para IP privado:
nslookup sqs.us-east-1.amazonaws.com
```

Endpoints de interface cobram por hora e por GB.

**Limpar os recursos**

```bash
aws ec2 delete-vpc-endpoints --vpc-endpoint-ids vpce-XXXX
```

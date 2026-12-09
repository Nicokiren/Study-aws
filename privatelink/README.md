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

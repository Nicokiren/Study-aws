# Transit Gateway – Hub de redes

Conecta **muitas VPCs e redes on-premises** em um único ponto central (modelo *hub-and-spoke*), em vez de dezenas de conexões ponto a ponto.

## VPC Peering x Transit Gateway

| | VPC Peering | Transit Gateway |
|---|---|---|
| Topologia | 1 a 1 (malha) | Hub central |
| Transitividade | Não | Sim |
| Escala | Cresce de forma quadrática | Milhares de conexões |
| Custo | Só tráfego | Por anexo e por GB |

## Conceitos

**Attachment** (VPC, VPN, Direct Connect), **route table** do TGW (segmenta redes) e **peering entre TGWs** de regiões diferentes. Os CIDRs das VPCs não podem se sobrepor.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Duas ou mais VPCs (veja [vpc](../vpc/)); anexos **cobram por hora**

**Rodar**

```bash
aws ec2 create-transit-gateway --description estudo-tgw
aws ec2 create-transit-gateway-vpc-attachment --transit-gateway-id tgw-XXXX \
  --vpc-id vpc-XXXX --subnet-ids subnet-XXXX
```

**Validar o resultado**

```bash
aws ec2 describe-transit-gateway-attachments --query 'TransitGatewayAttachments[].[TransitGatewayAttachmentId,State]'
# Adicione rotas nas tabelas das VPCs e faça ping entre instâncias
```

**Limpar os recursos**

```bash
aws ec2 delete-transit-gateway-vpc-attachment --transit-gateway-attachment-id tgw-attach-XXXX
aws ec2 delete-transit-gateway --transit-gateway-id tgw-XXXX
```

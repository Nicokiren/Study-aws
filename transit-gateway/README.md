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

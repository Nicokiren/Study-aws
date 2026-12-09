# Direct Connect e VPN

Duas formas de ligar o seu data center (ou escritório) à AWS.

| | **Site-to-Site VPN** | **Direct Connect** |
|---|---|---|
| Caminho | Internet, criptografado (IPsec) | Link físico dedicado |
| Setup | Minutos | Semanas |
| Largura de banda | Até ~1,25 Gbps por túnel | 1, 10 ou 100 Gbps |
| Latência | Variável | Consistente e baixa |
| Custo | Baixo | Mais alto (porta + parceiro) |

## Boas práticas

- Use **VPN como backup** do Direct Connect.
- **Virtual interfaces**: privada (para VPCs), pública (para serviços AWS) e de trânsito (para Transit Gateway).
- **Client VPN**: acesso remoto de pessoas às VPCs.
- **Global Accelerator**: melhora o caminho de usuários até a AWS pela rede global.

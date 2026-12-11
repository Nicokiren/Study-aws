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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Conceito de rede física: exige contrato com uma operadora/parceiro. **Não há como testar de graça**

**Rodar**

```bash
# Apenas para inspecionar a conta (somente leitura):
aws directconnect describe-locations
aws directconnect describe-connections
```

**Validar o resultado**

```bash
aws directconnect describe-virtual-interfaces
# Em produção, valide o estado BGP `up` da interface virtual.
```

**Limpar os recursos**

```bash
# Sem conexões criadas, nada a apagar. Conexões reais cobram por hora de porta.
```

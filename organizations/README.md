# Organizations – Várias contas AWS

O Organizations agrupa várias contas AWS sob uma **conta de gerenciamento**, com cobrança consolidada e políticas centrais.

## Conceitos

- **Organization**: a estrutura inteira. **Root**: topo da hierarquia.
- **OU (Organizational Unit)**: agrupa contas (ex.: `Producao`, `Desenvolvimento`, `Sandbox`).
- **SCP (Service Control Policy)**: define o **máximo** de permissões que as contas podem ter; não concede nada,
  apenas limita (inclusive o usuário root das contas-membro).
- **Cobrança consolidada**: uma fatura só e descontos por volume somados.
- **Integrações**: CloudTrail, Config, GuardDuty, IAM Identity Center e Control Tower em toda a organização.

## Por que várias contas?

A conta é a melhor barreira de isolamento da AWS: separar produção de desenvolvimento limita o estrago
de erros e vazamentos, além de facilitar o controle de custos.

## Exemplo

[`scp.json`](scp.json) é uma SCP que impede o uso de regiões fora de `us-east-1` e `sa-east-1`.

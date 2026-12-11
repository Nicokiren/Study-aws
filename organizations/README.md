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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Executar na conta de gerenciamento da organização
- Teste a política numa OU de estudo, nunca na raiz

**Rodar**

```bash
aws organizations create-policy --name estudo-regioes --type SERVICE_CONTROL_POLICY \
  --description 'Nega regioes nao aprovadas' --content file://organizations/scp.json
aws organizations attach-policy --policy-id p-XXXX --target-id ID_DA_OU
```

**Validar o resultado**

```bash
aws organizations list-policies --filter SERVICE_CONTROL_POLICY
# Numa conta da OU, uma ação em região negada deve retornar AccessDenied
```

Ajuste a lista de regiões permitidas em `scp.json` antes de aplicar, para não bloquear a sua própria.

**Limpar os recursos**

```bash
aws organizations detach-policy --policy-id p-XXXX --target-id ID_DA_OU
aws organizations delete-policy --policy-id p-XXXX
```

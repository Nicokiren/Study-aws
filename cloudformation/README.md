# CloudFormation – Infraestrutura como código

O CloudFormation cria e gerencia recursos AWS a partir de **templates** (YAML/JSON). Todos os exemplos
deste repositório usam ele. Cada template vira uma **stack**: criar, atualizar e apagar é feito em conjunto.

## Seções de um template

| Seção | Função |
|-------|--------|
| `Parameters` | Valores informados no deploy |
| `Mappings` / `Conditions` | Tabelas de consulta e lógica condicional |
| `Resources` | **Obrigatória**: os recursos a criar |
| `Outputs` | Valores de saída (URLs, ARNs), exportáveis para outras stacks |

## Funções intrínsecas

`!Ref` (referência), `!GetAtt` (atributo), `!Sub` (texto com variáveis), `!Join`, `!If`, `!ImportValue`.

## Conceitos úteis

- **Change set**: pré-visualiza o que vai mudar antes de aplicar.
- **Drift detection**: detecta mudanças feitas manualmente fora do template.
- **Rollback automático**: se a criação falha, tudo é desfeito.
- **DeletionPolicy / UpdateReplacePolicy**: protegem recursos (`Retain`, `Snapshot`).
- **Nested stacks / StackSets**: reutilização e implantação em várias contas/regiões.

## Comandos

```bash
aws cloudformation validate-template --template-body file://vpc/template.yaml
aws cloudformation deploy --template-file vpc/template.yaml --stack-name estudo-vpc
aws cloudformation describe-stack-events --stack-name estudo-vpc
aws cloudformation delete-stack --stack-name estudo-vpc
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Qualquer `template.yaml` das outras pastas serve de exemplo

**Rodar**

```bash
aws cloudformation validate-template --template-body file://vpc/template.yaml
aws cloudformation deploy --template-file vpc/template.yaml --stack-name estudo-vpc
# Para ver o que mudaria antes de aplicar:
aws cloudformation deploy --template-file vpc/template.yaml --stack-name estudo-vpc --no-execute-changeset
```

**Validar o resultado**

```bash
aws cloudformation describe-stacks --stack-name estudo-vpc --query 'Stacks[0].StackStatus'
aws cloudformation describe-stack-events --stack-name estudo-vpc --max-items 10
aws cloudformation list-stack-resources --stack-name estudo-vpc
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-vpc
aws cloudformation wait stack-delete-complete --stack-name estudo-vpc
```

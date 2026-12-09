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

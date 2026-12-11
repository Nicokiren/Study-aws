# AWS Config – Conformidade e histórico de configuração

O Config registra a **configuração dos recursos ao longo do tempo** e avalia se ela segue as regras definidas.
Enquanto o CloudTrail diz *quem fez a chamada*, o Config diz *como o recurso ficou*.

## Conceitos

- **Configuration recorder**: grava mudanças de cada recurso (linha do tempo).
- **Config rules**: avaliam conformidade. Há regras gerenciadas, como `s3-bucket-public-read-prohibited`,
  `encrypted-volumes`, `restricted-ssh`, e regras customizadas com Lambda.
- **Remediação**: ações automáticas via SSM Automation para corrigir recursos não conformes.
- **Conformance packs**: conjuntos de regras (CIS, PCI, HIPAA).
- **Aggregator**: visão de várias contas e regiões.

## Exemplo

[`template.yaml`](template.yaml) cria uma regra gerenciada que acusa buckets S3 sem criptografia.
Pré-requisito: o recorder do Config precisa estar habilitado na conta (Config > Set up).

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://config/template.yaml
aws cloudformation deploy --template-file config/template.yaml \
  --stack-name estudo-config \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
aws configservice describe-config-rules --config-rule-names s3-criptografado
aws configservice get-compliance-details-by-config-rule --config-rule-name s3-criptografado
```

O AWS Config precisa de um *recorder* ligado na conta/região (console: *Config > Get started*), senão a regra não avalia nada.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-config
aws cloudformation wait stack-delete-complete --stack-name estudo-config
```

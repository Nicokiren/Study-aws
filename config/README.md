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

# GuardDuty – Detecção de ameaças

O GuardDuty analisa continuamente **CloudTrail, VPC Flow Logs e logs de DNS** (sem agentes) para achar
atividade suspeita usando inteligência de ameaças e machine learning.

## Exemplos de achados (findings)

- Instância EC2 comunicando com servidor de malware ou minerando criptomoeda.
- Chamadas de API de IP malicioso ou de local incomum.
- Bucket S3 com acesso anômalo (proteção opcional para S3).
- Tentativas de força bruta em SSH/RDP.

## Como usar

- Habilite com um clique; há 30 dias grátis. Em organizações, delegue um administrador.
- Cada finding tem **severidade** (baixa, média, alta) e vai para o **EventBridge**,
  onde você pode acionar Lambda, SNS ou Slack ([eventbridge](../eventbridge/)).
- Proteções opcionais: S3, EKS, Lambda, RDS e Malware Protection para EBS.

## Exemplo

[`template.yaml`](template.yaml) habilita o GuardDuty na conta/região.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://guardduty/template.yaml
aws cloudformation deploy --template-file guardduty/template.yaml \
  --stack-name estudo-guardduty
```

**Validar o resultado**

```bash
aws guardduty list-detectors
# Gera achados de exemplo para ver o formato:
aws guardduty create-sample-findings --detector-id DETECTOR_ID --finding-types Recon:EC2/PortProbeUnprotectedPort
aws guardduty list-findings --detector-id DETECTOR_ID
```

Só um detector por região: se já existe, a stack falha. Há 30 dias de teste grátis.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-guardduty
aws cloudformation wait stack-delete-complete --stack-name estudo-guardduty
```

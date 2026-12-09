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

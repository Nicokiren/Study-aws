# Well-Architected Framework

O **AWS Well-Architected Framework** é o guia oficial de boas práticas para desenhar e revisar arquiteturas
na nuvem. Ele se organiza em **6 pilares**. Fonte:
[The pillars of the framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/the-pillars-of-the-framework.html).

| Pilar | Pergunta central | Serviços e práticas deste repositório |
|-------|------------------|----------------------------------------|
| **1. Excelência operacional** | Como operar e melhorar continuamente? | [CloudWatch](../cloudwatch/), [X-Ray](../xray/), [CloudFormation](../cloudformation/), [CDK](../cdk/), [CodePipeline](../codepipeline/), [SSM](../ssm/) |
| **2. Segurança** | Como proteger dados e sistemas? | [IAM](../iam/), [Cognito](../cognito/), [KMS](../kms/), [WAF](../waf/), [Shield](../shield/), [GuardDuty](../guardduty/), [CloudTrail](../cloudtrail/), [Config](../config/) |
| **3. Confiabilidade** | Como se recuperar de falhas? | Multi-AZ ([RDS](../rds/), [ELB](../elb/)), [Auto Scaling](../auto-scaling/), [SQS](../sqs/) com DLQ, [Backup](../backup/), [Route 53](../route53/) |
| **4. Eficiência de desempenho** | Como usar bem os recursos? | [CloudFront](../cloudfront/), [ElastiCache](../elasticache/), [DynamoDB](../dynamodb/), [Lambda](../lambda/), tipos de instância do [EC2](../ec2/) |
| **5. Otimização de custos** | Como evitar gastos desnecessários? | Spot e Savings Plans, [Auto Scaling](../auto-scaling/), classes de armazenamento do [S3](../s3/), Fargate/Lambda (paga por uso), alarmes de cobrança |
| **6. Sustentabilidade** | Como reduzir o impacto ambiental? | Serverless, dimensionar sem exagero, processadores Graviton, apagar o que não usa |

## Princípios gerais

- **Pare de adivinhar capacidade**: use escala automática.
- **Automatize** tudo com infraestrutura como código.
- **Projete para falhar**: assuma que componentes vão quebrar.
- **Teste em produção-like** e faça *game days*.
- **Evolua a arquitetura** com mudanças pequenas e reversíveis.

## Como usar

O **AWS Well-Architected Tool** (console) guia uma revisão por perguntas e gera uma lista de riscos
priorizados. Use as *lentes* (Serverless, SaaS, IA generativa) para cargas específicas.

## Checklist rápido para os exemplos deste repositório

- [ ] Nenhum usuário IAM com chaves fixas; use roles e SSO ([identity-center](../identity-center/)).
- [ ] Dados criptografados (S3, EBS, RDS) e HTTPS em tudo.
- [ ] Filas com DLQ e *retries*; bancos em mais de uma AZ.
- [ ] Logs, métricas e alarmes no CloudWatch.
- [ ] Tags de custo e alarme de cobrança.
- [ ] Recursos de estudo apagados ao terminar.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Conceito/guia: a prática é uma revisão, não um deploy

**Rodar**

```bash
aws wellarchitected create-workload --workload-name estudo \
  --description 'Revisao de estudo' --environment PREPRODUCTION \
  --review-owner voce@exemplo.com --lenses wellarchitected \
  --aws-regions us-east-1
```

**Validar o resultado**

```bash
aws wellarchitected list-workloads
aws wellarchitected list-answers --workload-id ID --lens-alias wellarchitected --pillar-id security
```

**Limpar os recursos**

```bash
aws wellarchitected delete-workload --workload-id ID --client-request-token $(uuidgen)
```

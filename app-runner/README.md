# App Runner

Publica **aplicações web em container ou código-fonte** com o mínimo de configuração: a AWS faz build, deploy, HTTPS, balanceamento e escala (inclusive para zero requisições).

## Quando usar

| Opção | Ideal para |
|-------|-----------|
| **App Runner** | APIs e sites simples, equipe pequena, sem infraestrutura para gerenciar |
| **ECS/Fargate** | Mais controle de rede, vários containers por tarefa |
| **EKS** | Quem já usa Kubernetes |
| **Lambda** | Código orientado a eventos |

## Como funciona

1. Aponte para uma imagem do [ECR](../ecr/) ou para um repositório GitHub.
2. Defina CPU, memória e a porta.
3. Receba uma URL HTTPS pronta e deploy automático a cada novo commit/imagem.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma imagem no [ECR](../ecr/) (ou repositório Git) que escuta em uma porta HTTP

**Rodar**

```bash
aws apprunner create-service --service-name estudo-app \
  --source-configuration '{"ImageRepository":{"ImageIdentifier":"CONTA.dkr.ecr.REGIAO.amazonaws.com/estudo-app:latest","ImageRepositoryType":"ECR","ImageConfiguration":{"Port":"8080"}},"AuthenticationConfiguration":{"AccessRoleArn":"ARN_ROLE_ECR"}}'
```

**Validar o resultado**

```bash
aws apprunner list-services
aws apprunner describe-service --service-arn ARN_DO_SERVICO --query Service.[Status,ServiceUrl]
curl https://URL_DO_SERVICO
```

**Limpar os recursos**

```bash
aws apprunner delete-service --service-arn ARN_DO_SERVICO
```

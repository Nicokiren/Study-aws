# CodePipeline – Entrega contínua (CI/CD)

Orquestra as etapas do caminho do código até a produção, disparando a cada mudança.

## Estrutura

| Etapa (stage) | Exemplo de ação |
|---------------|-----------------|
| **Source** | Repositório GitHub, CodeCommit ou imagem no ECR |
| **Build** | [CodeBuild](../codebuild/) compila e testa |
| **Approval** | Aprovação manual antes de produzir |
| **Deploy** | [CodeDeploy](../codedeploy/), CloudFormation, ECS, S3, Beanstalk |

Cada ação passa **artefatos** para a seguinte pelo S3. Se uma etapa falha, o pipeline para.

## CodePipeline x GitHub Actions

GitHub Actions roda dentro do GitHub; CodePipeline é nativo da AWS, com IAM e integração direta aos serviços de deploy.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Repositório de origem, um projeto [CodeBuild](../codebuild/) e uma role de serviço
- Um arquivo `pipeline.json` com os estágios Source, Build e Deploy (modelo: `aws codepipeline get-pipeline --name EXISTENTE`)

**Rodar**

```bash
aws codepipeline create-pipeline --cli-input-json file://pipeline.json
aws codepipeline start-pipeline-execution --name estudo-pipeline
```

**Validar o resultado**

```bash
aws codepipeline get-pipeline-state --name estudo-pipeline --query 'stageStates[].[stageName,latestExecution.status]'
```

**Limpar os recursos**

```bash
aws codepipeline delete-pipeline --name estudo-pipeline
```

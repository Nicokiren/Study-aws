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

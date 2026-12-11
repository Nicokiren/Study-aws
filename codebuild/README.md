# CodeBuild – Build e testes gerenciados

O CodeBuild compila código, roda testes e gera artefatos em containers temporários, **sem servidor de CI para manter**. Paga-se por minuto de build.

## Conceitos

- **Projeto**: origem (GitHub, S3, CodeCommit), imagem de build, tipo de computação e role IAM.
- **`buildspec.yml`**: define as fases do build.
- **Artefatos** vão para o S3; **logs** vão para o CloudWatch; **cache** acelera dependências.

## Exemplo de `buildspec.yml`

```yaml
version: 0.2
phases:
  install:
    runtime-versions: { python: "3.12" }
  pre_build:
    commands:
      - pip install -r requirements.txt
  build:
    commands:
      - pytest
artifacts:
  files:
    - "**/*"
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Um repositório com `requirements.txt`, testes e um `buildspec.yml` na raiz (copie o exemplo acima)
- Uma role de serviço para o CodeBuild

**Rodar**

```bash
aws codebuild create-project --name estudo-build \
  --source type=GITHUB,location=https://github.com/USUARIO/REPO \
  --artifacts type=NO_ARTIFACTS \
  --environment type=LINUX_CONTAINER,image=aws/codebuild/standard:7.0,computeType=BUILD_GENERAL1_SMALL \
  --service-role ARN_DA_ROLE
aws codebuild start-build --project-name estudo-build
```

**Validar o resultado**

```bash
aws codebuild batch-get-builds --ids BUILD_ID --query 'builds[0].buildStatus'
aws logs tail /aws/codebuild/estudo-build --follow
```

**Limpar os recursos**

```bash
aws codebuild delete-project --name estudo-build
```

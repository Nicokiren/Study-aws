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

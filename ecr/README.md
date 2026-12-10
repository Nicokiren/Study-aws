# ECR – Elastic Container Registry

O ECR é o **registro de imagens Docker** da AWS (equivalente ao Docker Hub, porém privado e integrado ao IAM).
ECS, EKS, Lambda e App Runner puxam as imagens daqui.

## Conceitos

- **Repositório**: guarda as versões (tags) de uma imagem.
- **Scan de vulnerabilidades**: analisa as imagens ao enviar (básico gratuito).
- **Lifecycle policy**: apaga imagens antigas automaticamente (economiza armazenamento).
- **Tag immutability**: impede sobrescrever uma tag já publicada.

## Fluxo básico

```bash
REGIAO=us-east-1
CONTA=$(aws sts get-caller-identity --query Account --output text)

# 1. Autentica o Docker no ECR
aws ecr get-login-password --region $REGIAO | \
  docker login --username AWS --password-stdin $CONTA.dkr.ecr.$REGIAO.amazonaws.com

# 2. Build, tag e push
docker build -t estudo-app .
docker tag estudo-app:latest $CONTA.dkr.ecr.$REGIAO.amazonaws.com/estudo-app:latest
docker push $CONTA.dkr.ecr.$REGIAO.amazonaws.com/estudo-app:latest
```

## Exemplo

[`template.yaml`](template.yaml) cria o repositório com scan ao enviar e limpeza das imagens antigas.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Docker instalado e um `Dockerfile` qualquer

**Rodar**

```bash
aws cloudformation validate-template --template-body file://ecr/template.yaml
aws cloudformation deploy --template-file ecr/template.yaml \
  --stack-name estudo-ecr
```

**Validar o resultado**

```bash
URI=$(aws cloudformation describe-stacks --stack-name estudo-ecr --query "Stacks[0].Outputs[?OutputKey=='UriRepositorio'].OutputValue" --output text)
aws ecr get-login-password | docker login --username AWS --password-stdin ${URI%%/*}
docker build -t estudo-app . && docker tag estudo-app:latest $URI:latest
docker push $URI:latest
aws ecr describe-images --repository-name estudo-app
```

**Limpar os recursos**

```bash
aws ecr batch-delete-image --repository-name estudo-app --image-ids imageTag=latest
aws cloudformation delete-stack --stack-name estudo-ecr
aws cloudformation wait stack-delete-complete --stack-name estudo-ecr
```

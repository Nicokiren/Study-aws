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

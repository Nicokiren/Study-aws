# AWS CLI

A **AWS CLI** controla todos os serviços da AWS pelo terminal. É a base para automação e scripts.

## Instalação e configuração

```bash
aws --version
aws configure                 # chaves, região e formato (modo simples)
aws configure sso             # recomendado: login único (Identity Center)
aws sts get-caller-identity   # confirma quem você é
```

## Perfis e regiões

```bash
aws s3 ls --profile estudo --region us-east-1
export AWS_PROFILE=estudo     # usa o perfil em todos os comandos
```

## Padrão dos comandos: `aws <serviço> <operação> [opções]`

```bash
aws s3 ls
aws lambda list-functions
aws dynamodb scan --table-name pedidos --max-items 5
aws sqs send-message --queue-url URL --message-body '{"id":1}'
aws logs tail /aws/lambda/minha-funcao --follow
```

## Filtrar saída

```bash
# --query usa JMESPath; --output muda o formato (json, table, text, yaml)
aws ec2 describe-instances \
  --query 'Reservations[].Instances[].{Id:InstanceId,Estado:State.Name}' \
  --output table
```

## Dicas

- `aws <serviço> help` e `--dry-run` (em vários comandos EC2) evitam erros.
- `aws cloudformation deploy` e `aws cloudformation delete-stack` são usados em todo o repositório.
- Use `aws configure list-profiles` para ver os perfis salvos.
- CLI x CDK: a CLI executa ações; o [CDK](../cdk/) descreve a infraestrutura desejada.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- Pacote da AWS CLI v2 instalado (veja a seção de instalação acima)

**Rodar**

```bash
aws --version
aws configure sso      # recomendado
aws sts get-caller-identity
```

**Validar o resultado**

```bash
aws s3 ls
aws ec2 describe-regions --query 'Regions[].RegionName' --output table
aws lambda list-functions --query 'Functions[].FunctionName'
```

**Limpar os recursos**

```bash
# Nada a apagar. Para desfazer a configuração local, remova o perfil da pasta ~/.aws.
```

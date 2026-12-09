# Study-aws

Repositório de estudos sobre os serviços mais usados da AWS (Amazon Web Services).
Cada pasta contém uma explicação em português e um exemplo simples para praticar.

## Estrutura

| Pasta | Serviço | Para que serve |
|-------|---------|----------------|
| [iam](iam/) | IAM | Usuários, papéis (roles) e permissões |
| [s3](s3/) | S3 | Armazenamento de arquivos (objetos) |
| [lambda](lambda/) | Lambda | Executar código sem gerenciar servidores |
| [api-gateway](api-gateway/) | API Gateway | Criar APIs HTTP/REST na frente de serviços |
| [dynamodb](dynamodb/) | DynamoDB | Banco de dados NoSQL gerenciado |
| [cognito](cognito/) | Cognito | Cadastro, login e autenticação de usuários |
| [sqs](sqs/) | SQS | Filas de mensagens |
| [sns](sns/) | SNS | Notificações e publish/subscribe |
| [cloudwatch](cloudwatch/) | CloudWatch | Logs, métricas e alarmes |
| [ec2](ec2/) | EC2 | Máquinas virtuais na nuvem |

## Ordem sugerida de estudo

1. **IAM** – tudo na AWS depende de permissões, então comece por aqui.
2. **S3** – o serviço mais simples para começar a usar na prática.
3. **Lambda** – a base da arquitetura serverless.
4. **API Gateway** – expõe as funções Lambda como uma API.
5. **DynamoDB** – onde a API guarda os dados.
6. **Cognito** – protege a API com login de usuários.
7. **SQS e SNS** – comunicação assíncrona entre serviços.
8. **CloudWatch** – observabilidade de tudo o que foi criado.
9. **EC2** – servidores tradicionais, para comparar com o modelo serverless.

## Pré-requisitos

- Uma conta AWS (o [Free Tier](https://aws.amazon.com/free/) cobre quase todos os exemplos).
- [AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) instalada e configurada:

```bash
aws configure
# AWS Access Key ID: ...
# AWS Secret Access Key: ...
# Default region name: us-east-1
```

- Para os exemplos em CloudFormation, basta a AWS CLI.
- Para os exemplos em Python, Python 3.12+ e `pip install boto3`.

## Como fazer o deploy dos exemplos (CloudFormation)

A maioria das pastas tem um arquivo `template.yaml`. Para criar os recursos:

```bash
aws cloudformation deploy \
  --template-file s3/template.yaml \
  --stack-name estudo-s3 \
  --capabilities CAPABILITY_NAMED_IAM
```

Para apagar tudo depois (e evitar custos):

```bash
aws cloudformation delete-stack --stack-name estudo-s3
```

## Dicas para não gastar dinheiro

- Sempre apague as stacks depois de estudar.
- Crie um **alarme de cobrança** (Billing Alarm) no CloudWatch logo no início.
- Use a região `us-east-1`, que costuma ter todos os serviços disponíveis.
- Desligue instâncias EC2 que não estiver usando.

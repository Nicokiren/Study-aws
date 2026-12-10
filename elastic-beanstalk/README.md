# Elastic Beanstalk – PaaS

O Elastic Beanstalk publica aplicações web **sem você montar a infraestrutura**: você envia o código
(Python, Node.js, Java, .NET, PHP, Ruby, Go ou Docker) e ele cria EC2, Auto Scaling, load balancer e monitoramento.

## Conceitos

- **Application**: pasta lógica. **Environment**: instalação rodando uma versão (dev, prod).
- **Application version**: pacote do código (zip) no S3.
- **Web server environment** (HTTP) e **Worker environment** (consome fila SQS).
- **Platform**: runtime pronto (ex.: Python 3.12 on Amazon Linux 2023).
- **`.ebextensions` / `.platform`**: personalizam pacotes, variáveis e configurações.
- Estratégias de deploy: *all at once*, *rolling*, *immutable*, *blue/green*.

## Quando usar

Bom para times que querem velocidade e pouca administração. Para mais controle, use ECS/EKS; para
serverless, Lambda. Você paga apenas pelos recursos criados (EC2, ALB...).

## Exemplo com EB CLI

```bash
pip install awsebcli
eb init estudo-app --platform python-3.12 --region us-east-1
eb create estudo-env --single   # ambiente sem load balancer (mais barato)
eb open                         # abre a aplicação no navegador
eb deploy                       # envia uma nova versão
eb terminate estudo-env         # remove o ambiente
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- EB CLI: `pip install awsebcli`
- Uma aplicação simples (ex.: Flask com `application.py` e `requirements.txt`)

**Rodar**

```bash
eb init -p python-3.12 estudo-app --region us-east-1
eb create estudo-env --single   # ambiente de instância única (mais barato)
eb deploy                      # após alterar o código
```

**Validar o resultado**

```bash
eb status
eb open        # abre a URL no navegador
eb logs
```

**Limpar os recursos**

```bash
eb terminate estudo-env
```

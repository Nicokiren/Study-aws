# CDK – Cloud Development Kit

O CDK permite definir a infraestrutura em **linguagens de programação** (TypeScript, Python, Java, C#, Go)
e gera templates CloudFormation. Você usa variáveis, laços e funções em vez de YAML.

## Conceitos

- **App** > **Stack** > **Construct**: a hierarquia do código.
- **L1** (`CfnBucket`): mapeamento 1:1 do CloudFormation. **L2** (`Bucket`): padrões sensatos e métodos
  úteis (`bucket.grant_read(funcao)` cria a política IAM sozinha). **L3**: padrões completos de arquitetura.

## Comandos

```bash
npm install -g aws-cdk
cdk init app --language python   # cria o projeto
cdk bootstrap                    # prepara a conta/região (uma vez)
cdk synth                        # gera o template CloudFormation
cdk diff                         # compara com o que está implantado
cdk deploy                       # implanta
cdk destroy                      # remove a stack
```

## Exemplo

[`app.py`](app.py) cria um bucket S3 e uma Lambda que recebe permissão de leitura.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Node.js 18+, `npm install -g aws-cdk` e Python 3.9+
- `pip install aws-cdk-lib constructs`
- Um projeto CDK: `cdk init app --language python` e use o `app.py` desta pasta como base (ajuste o caminho do código da Lambda)

**Rodar**

```bash
cdk bootstrap        # uma vez por conta/região
cdk synth            # gera o template, sem criar nada
cdk diff
cdk deploy
```

**Validar o resultado**

```bash
aws cloudformation describe-stacks --query 'Stacks[].StackName'
aws s3 ls
aws lambda list-functions --query 'Functions[].FunctionName'
```

**Limpar os recursos**

```bash
cdk destroy
```

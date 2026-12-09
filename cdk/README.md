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

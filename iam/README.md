# IAM – Identity and Access Management

O IAM controla **quem** pode fazer **o quê** em **quais recursos** da sua conta AWS.
Ele é global (não depende de região) e não tem custo.

## Conceitos principais

- **Usuário (User)**: uma pessoa ou aplicação com credenciais permanentes.
  Evite usar usuários para aplicações; prefira roles.
- **Grupo (Group)**: conjunto de usuários que recebem as mesmas permissões.
- **Role (Papel)**: identidade "emprestada" temporariamente por um serviço
  (ex.: uma Lambda) ou por um usuário. Não tem senha nem chave fixa.
- **Policy (Política)**: documento JSON que descreve permissões.

## Anatomia de uma policy

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": ["s3:GetObject"],
      "Resource": "arn:aws:s3:::meu-bucket/*"
    }
  ]
}
```

- `Effect`: `Allow` (permitir) ou `Deny` (negar). Um `Deny` explícito sempre vence.
- `Action`: as operações da API, no formato `servico:Operacao`.
- `Resource`: o ARN (identificador único) do recurso.
- `Condition` (opcional): regras extras, como IP de origem ou MFA.

## Boas práticas

1. **Nunca use o usuário root** no dia a dia. Ative MFA nele e guarde.
2. **Princípio do menor privilégio**: dê só as permissões necessárias.
3. Use **roles** para serviços em vez de chaves de acesso no código.
4. Ative **MFA** para todos os usuários humanos.
5. Revise permissões com o **IAM Access Analyzer**.

## Exemplo

O arquivo [`template.yaml`](template.yaml) cria:

- Uma policy gerenciada que permite apenas leitura em um bucket S3.
- Uma role que pode ser assumida por funções Lambda, usando essa policy.

```bash
aws cloudformation deploy \
  --template-file iam/template.yaml \
  --stack-name estudo-iam \
  --capabilities CAPABILITY_NAMED_IAM
```

## Para praticar

- Abra o **IAM Policy Simulator** e teste se a role consegue fazer `s3:PutObject` (não deve).
- Crie um usuário sem permissões e tente listar buckets pela CLI.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://iam/template.yaml
aws cloudformation deploy --template-file iam/template.yaml \
  --stack-name estudo-iam \
  --capabilities CAPABILITY_IAM \
  --parameter-overrides NomeBucket=meu-bucket-de-estudo
```

**Validar o resultado**

```bash
ROLE=$(aws cloudformation describe-stacks --stack-name estudo-iam --query "Stacks[0].Outputs[?OutputKey=='RoleArn'].OutputValue" --output text)
aws iam get-role --role-name NOME_DA_ROLE
aws iam list-attached-role-policies --role-name NOME_DA_ROLE
# Simula se a política permite uma ação, sem executá-la
aws iam simulate-principal-policy --policy-source-arn $ROLE \
  --action-names s3:GetObject --resource-arns arn:aws:s3:::meu-bucket-de-estudo/x
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-iam
aws cloudformation wait stack-delete-complete --stack-name estudo-iam
```

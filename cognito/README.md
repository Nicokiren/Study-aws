# Cognito

O Cognito cuida de **cadastro, login e autenticação** de usuários das suas aplicações
(web e mobile), sem você precisar guardar senhas.

## As duas partes do Cognito

- **User Pool**: o diretório de usuários. Faz cadastro, login, confirmação por
  e-mail, recuperação de senha, MFA e login social (Google, Facebook, Apple).
  Após o login, devolve **tokens JWT**.
- **Identity Pool**: troca um login (do User Pool ou de outro provedor) por
  **credenciais AWS temporárias**, para o app acessar serviços como S3 diretamente.

Na maioria das APIs, só o **User Pool** é necessário.

## Os tokens

| Token | Para que serve | Validade padrão |
|-------|----------------|-----------------|
| **ID token** | Dados do usuário (e-mail, nome) | 1 hora |
| **Access token** | Autorizar chamadas à API | 1 hora |
| **Refresh token** | Obter novos tokens sem logar de novo | 30 dias |

## Integração com API Gateway

A HTTP API pode usar um **JWT authorizer** apontando para o User Pool.
O API Gateway valida o token sozinho e só chama a Lambda se ele for válido:

```
Login no Cognito -> recebe token -> chama API com header
Authorization: Bearer <token> -> API Gateway valida -> Lambda
```

## Exemplo

O [`template.yaml`](template.yaml) cria um User Pool (login por e-mail)
e um App Client.

```bash
aws cloudformation deploy --template-file cognito/template.yaml --stack-name estudo-cognito

# Cadastrar um usuário (use o ClientId dos outputs da stack)
aws cognito-idp sign-up --client-id CLIENT_ID \
  --username voce@exemplo.com --password 'SenhaForte123!'

# Confirmar sem precisar do código de e-mail (apenas para estudo)
aws cognito-idp admin-confirm-sign-up --user-pool-id POOL_ID --username voce@exemplo.com

# Fazer login e receber os tokens
aws cognito-idp initiate-auth --client-id CLIENT_ID \
  --auth-flow USER_PASSWORD_AUTH \
  --auth-parameters USERNAME=voce@exemplo.com,PASSWORD='SenhaForte123!'
```

Cole o `IdToken` em [jwt.io](https://jwt.io) para ver o que tem dentro.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://cognito/template.yaml
aws cloudformation deploy --template-file cognito/template.yaml \
  --stack-name estudo-cognito
```

**Validar o resultado**

```bash
POOL=$(aws cloudformation describe-stacks --stack-name estudo-cognito --query "Stacks[0].Outputs[?OutputKey=='PoolId'].OutputValue" --output text)
CLIENT=$(aws cloudformation describe-stacks --stack-name estudo-cognito --query "Stacks[0].Outputs[?OutputKey=='ClientId'].OutputValue" --output text)
# Cria um usuário de teste com senha definitiva
aws cognito-idp admin-create-user --user-pool-id $POOL --username teste@exemplo.com --message-action SUPPRESS
aws cognito-idp admin-set-user-password --user-pool-id $POOL --username teste@exemplo.com \
  --password 'SenhaForte#123' --permanent
# Faz login e recebe os tokens JWT (o fluxo precisa estar habilitado no client)
aws cognito-idp initiate-auth --client-id $CLIENT --auth-flow USER_PASSWORD_AUTH \
  --auth-parameters USERNAME=teste@exemplo.com,PASSWORD='SenhaForte#123'
```

Se o `initiate-auth` reclamar do fluxo, habilite `USER_PASSWORD_AUTH` em `ExplicitAuthFlows` do client. Cole o `IdToken` em jwt.io para ver as claims. Use um usuário só de teste.

**Limpar os recursos**

```bash
aws cognito-idp admin-delete-user --user-pool-id $POOL --username teste@exemplo.com
aws cloudformation delete-stack --stack-name estudo-cognito
aws cloudformation wait stack-delete-complete --stack-name estudo-cognito
```

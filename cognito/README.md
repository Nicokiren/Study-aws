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

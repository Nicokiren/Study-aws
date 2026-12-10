# Clientes: Next.js, Expo e Maestro

Exemplos de **front-ends** que consomem o backend criado neste repositório
([Cognito](../cognito/) para login e [API Gateway](../api-gateway/) + [Lambda](../lambda/) para os dados).

| Pasta | Tecnologia | Função |
|-------|------------|--------|
| [nextjs](nextjs/) | React (Next.js) | Aplicação web com login e chamada à API |
| [expo](expo/) | React Native (Expo) | Aplicativo mobile com o mesmo login |
| [maestro](maestro/) | Maestro | Testes end-to-end do app mobile |

## Fluxo de autenticação

1. O app autentica o usuário no **Cognito** (User Pool) e recebe o **ID token** (JWT).
2. Cada requisição à API envia `Authorization: Bearer <token>`.
3. O **API Gateway** valida o token com um *Cognito authorizer* antes de chamar a Lambda.

Nunca guarde chaves AWS no cliente: o app só conhece o `userPoolId`, o `clientId` e a URL da API (valores públicos).

## Variáveis de ambiente

| Variável | De onde vem |
|----------|-------------|
| `USER_POOL_ID` | Output do template do Cognito |
| `USER_POOL_CLIENT_ID` | Output do template do Cognito |
| `API_URL` | URL do stage do API Gateway |

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Backend pronto: stacks [cognito](../cognito/), [lambda](../lambda/) e [api-gateway](../api-gateway/) implantadas

**Rodar**

```bash
# Coleta os valores públicos usados pelos três clientes
aws cloudformation describe-stacks --stack-name estudo-cognito --query 'Stacks[0].Outputs'
aws cloudformation describe-stacks --stack-name estudo-api --query 'Stacks[0].Outputs'
```

**Validar o resultado**

```bash
# Cada cliente tem o seu passo a passo:
#   nextjs/  -> npm run dev   (http://localhost:3000)
#   expo/    -> npx expo start
#   maestro/ -> maestro test login.yaml
```

**Limpar os recursos**

```bash
# Apague as stacks do backend (veja cada pasta) e o usuário de teste do Cognito.
```

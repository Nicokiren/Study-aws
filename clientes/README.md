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

# Next.js + Cognito + API Gateway

Aplicação web com **Next.js (App Router)** e a biblioteca `aws-amplify` (v6) usada **somente para autenticação**.

```bash
npx create-next-app@latest web
cd web && npm install aws-amplify
```

Crie `.env.local` com `NEXT_PUBLIC_USER_POOL_ID`, `NEXT_PUBLIC_USER_POOL_CLIENT_ID` e `NEXT_PUBLIC_API_URL`.

## Arquivos de exemplo

- [`amplify.ts`](amplify.ts): configura o Cognito.
- [`page.tsx`](page.tsx): tela com login e chamada autenticada à API.

Copie `amplify.ts` para `app/amplify.ts` e `page.tsx` para `app/page.tsx`.

## Hospedagem

Publique com o [Amplify Hosting](../../amplify/) ou use o [CloudFront](../../cloudfront/) na frente do build.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Node.js 18+
- Backend de [cognito](../../cognito/) e [api-gateway](../../api-gateway/) implantado

**Rodar**

```bash
npx create-next-app@latest web && cd web && npm install aws-amplify
cp ../amplify.ts app/amplify.ts && cp ../page.tsx app/page.tsx
# Crie o arquivo de variáveis locais do Next.js com as três variáveis NEXT_PUBLIC_* citadas acima
npm run dev
```

**Validar o resultado**

```bash
# Abra http://localhost:3000, entre com um usuário de teste do Cognito
# e clique no botão que chama a API: a resposta da Lambda deve aparecer na tela.
npm run build   # confirma que compila (tipos e imports)
```

**Limpar os recursos**

```bash
# Pare o servidor (Ctrl+C) e apague a pasta `web`. Remova o usuário de teste do Cognito.
```

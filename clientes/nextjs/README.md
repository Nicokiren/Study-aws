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

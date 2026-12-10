# Amplify – Apps web e mobile

O Amplify reúne ferramentas para construir e publicar aplicações **full-stack** rapidamente.

## Partes

| Parte | Função |
|-------|--------|
| **Amplify Hosting** | Deploy contínuo a partir do GitHub (build, CDN, HTTPS, previews por PR) |
| **Amplify Gen 2** | Backend definido em TypeScript: autenticação (Cognito), dados (AppSync + DynamoDB), storage (S3), funções (Lambda) |
| **Bibliotecas** (JS, Swift, Android, Flutter) | Chamam o backend com poucas linhas |
| **Amplify Studio** | Interface visual para dados e componentes |

## Fluxo com Hosting

1. Conecte o repositório e a branch no console.
2. A cada `git push`, o Amplify faz o build conforme o `amplify.yml`, publica e invalida o cache.
3. Pull requests geram ambientes de **preview**.

## Quando usar

Protótipos e apps de front-end (React, Next.js, Vue, Angular) sem montar a infraestrutura à mão.

## Exemplo

[`amplify.yml`](amplify.yml) é o arquivo de build de um app React/Vite.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Node.js 18+ e um app React/Vite com `npm run build` funcionando
- Repositório Git conectado ao Amplify Hosting (console: *Create new app*)

**Rodar**

```bash
# Teste o build localmente, igual ao do amplify.yml
npm ci && npm run build

# Copie o amplify.yml para a raiz do repositório e faça push;
# o Amplify detecta o arquivo e inicia o build sozinho.
```

**Validar o resultado**

```bash
aws amplify list-apps
aws amplify list-jobs --app-id APP_ID --branch-name main --query 'jobSummaries[0].status'
# Abra a URL da branch (https://main.APP_ID.amplifyapp.com)
```

**Limpar os recursos**

```bash
aws amplify delete-app --app-id APP_ID
```

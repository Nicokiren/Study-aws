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

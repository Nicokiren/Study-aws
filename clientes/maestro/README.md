# Maestro – Testes end-to-end do app

O **Maestro** testa apps mobile (Expo/React Native, Android e iOS) com fluxos escritos em **YAML**, sem código.
Ele interage como um usuário: toca, digita e confere o que aparece na tela.

## Instalação e execução

```bash
curl -fsSL "https://get.maestro.mobile.dev" | bash
maestro test login.yaml        # com emulador ou aparelho aberto
maestro studio                 # inspetor visual para montar os fluxos
```

## Exemplo

[`login.yaml`](login.yaml) abre o app, faz login e chama a API.
Crie antes um usuário de teste no Cognito (`aws cognito-idp admin-create-user`), nunca use um usuário real.

## Boas práticas

- Use `testID` nos componentes e selecione por `id`, não por texto.
- Crie um fluxo por jornada (login, listagem, logout).
- Rode no CI, por exemplo no [CodeBuild](../../codebuild/) ou no Maestro Cloud.

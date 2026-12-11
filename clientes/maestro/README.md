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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Maestro instalado (`curl -fsSL "https://get.maestro.mobile.dev" | bash`) e Java 17+
- App [Expo](../expo/) rodando em emulador ou aparelho
- Usuário de teste criado no Cognito (`admin-create-user`)

**Rodar**

```bash
# Dentro da pasta clientes/maestro
maestro test login.yaml
```

**Validar o resultado**

```bash
# Esperado: cada passo do fluxo marcado como COMPLETED e `Flow Passed`.
maestro studio   # inspeciona a tela e descobre os `id` dos elementos
```

**Limpar os recursos**

```bash
# Nada a apagar; remova o usuário de teste do Cognito:
aws cognito-idp admin-delete-user --user-pool-id POOL --username teste@exemplo.com
```

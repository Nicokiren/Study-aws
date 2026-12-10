# Expo (React Native) + Cognito + API Gateway

Aplicativo mobile com **Expo** que usa o mesmo User Pool do Cognito e a mesma API da versão web.

```bash
npx create-expo-app app
cd app
npm install aws-amplify @aws-amplify/react-native @react-native-async-storage/async-storage react-native-get-random-values
npx expo start
```

## Arquivo de exemplo

[`App.tsx`](App.tsx) tem login e chamada autenticada à API.

## Pontos de atenção

- Importe `react-native-get-random-values` **antes** de `aws-amplify` (polyfill de criptografia).
- O `AsyncStorage` guarda a sessão entre aberturas do app.
- No emulador Android, `localhost` é `10.0.2.2`; para a API na AWS use a URL do API Gateway.
- Os `testID` dos componentes permitem os testes com [Maestro](../maestro/).

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Node.js 18+, Expo Go no celular ou um emulador Android/iOS
- Backend de [cognito](../../cognito/) e [api-gateway](../../api-gateway/) implantado

**Rodar**

```bash
npx create-expo-app app && cd app
npm install aws-amplify @aws-amplify/react-native @react-native-async-storage/async-storage react-native-get-random-values
cp ../App.tsx App.tsx   # ajuste userPoolId, clientId e a URL da API
npx expo start
```

**Validar o resultado**

```bash
# Escaneie o QR code com o Expo Go (ou pressione `a`/`i` para o emulador),
# faça login e chame a API: a resposta deve aparecer no app.
```

**Limpar os recursos**

```bash
# Pare o servidor (Ctrl+C) e apague a pasta `app`. Remova o usuário de teste do Cognito.
```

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

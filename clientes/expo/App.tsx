import "react-native-get-random-values";
import { useState } from "react";
import { Button, Text, TextInput, View } from "react-native";
import { Amplify } from "aws-amplify";
import { fetchAuthSession, signIn } from "aws-amplify/auth";

Amplify.configure({
  Auth: {
    Cognito: {
      userPoolId: process.env.EXPO_PUBLIC_USER_POOL_ID!,
      userPoolClientId: process.env.EXPO_PUBLIC_USER_POOL_CLIENT_ID!,
    },
  },
});

export default function App() {
  const [email, setEmail] = useState("");
  const [senha, setSenha] = useState("");
  const [resposta, setResposta] = useState("");

  async function entrar() {
    await signIn({ username: email, password: senha });
    setResposta("Login feito!");
  }

  async function chamarApi() {
    const { tokens } = await fetchAuthSession();
    const res = await fetch(`${process.env.EXPO_PUBLIC_API_URL}/itens`, {
      headers: { Authorization: `Bearer ${tokens?.idToken?.toString()}` },
    });
    setResposta(JSON.stringify(await res.json()));
  }

  return (
    <View style={{ padding: 24, gap: 8, marginTop: 48 }}>
      <TextInput testID="email" placeholder="e-mail" value={email} onChangeText={setEmail} autoCapitalize="none" />
      <TextInput testID="senha" placeholder="senha" value={senha} onChangeText={setSenha} secureTextEntry />
      <Button title="Entrar" onPress={entrar} />
      <Button title="Chamar API" onPress={chamarApi} />
      <Text testID="resposta">{resposta}</Text>
    </View>
  );
}

"use client";
import "./amplify";
import { useState } from "react";
import { fetchAuthSession, signIn, signOut } from "aws-amplify/auth";

export default function Home() {
  const [email, setEmail] = useState("");
  const [senha, setSenha] = useState("");
  const [resposta, setResposta] = useState("");

  async function entrar() {
    await signIn({ username: email, password: senha });
    setResposta("Login feito!");
  }

  async function chamarApi() {
    // O ID token (JWT) vai no cabeçalho; o API Gateway valida com o Cognito
    const { tokens } = await fetchAuthSession();
    const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/itens`, {
      headers: { Authorization: `Bearer ${tokens?.idToken?.toString()}` },
    });
    setResposta(JSON.stringify(await res.json()));
  }

  return (
    <main>
      <input placeholder="e-mail" value={email} onChange={(e) => setEmail(e.target.value)} />
      <input type="password" placeholder="senha" value={senha} onChange={(e) => setSenha(e.target.value)} />
      <button onClick={entrar}>Entrar</button>
      <button onClick={chamarApi}>Chamar API</button>
      <button onClick={() => signOut()}>Sair</button>
      <pre>{resposta}</pre>
    </main>
  );
}

# CloudTrail – Auditoria de chamadas de API

O CloudTrail registra **quem fez o quê, quando e de onde** na sua conta: cada chamada de API (console, CLI, SDK).
Essencial para segurança, auditoria e investigação de incidentes.

## Conceitos

- **Event history**: últimos 90 dias de eventos de gerenciamento, grátis, sem configurar nada.
- **Trail**: envia os eventos para um bucket S3 (e opcionalmente CloudWatch Logs) para guardar por tempo indeterminado.
- **Management events**: operações no plano de controle (criar EC2, alterar IAM).
- **Data events**: operações de dados (`GetObject` no S3, invocações Lambda); pagos e opcionais.
- **Insights**: detecta atividade incomum de API.
- **Validação de integridade**: assinatura dos arquivos para provar que não foram alterados.

## Perguntas que ele responde

"Quem apagou esse bucket?", "Quem alterou este Security Group?". Consulte no console ou com o Athena.

## Exemplo

[`template.yaml`](template.yaml) cria um trail multi-região gravando em um bucket S3.

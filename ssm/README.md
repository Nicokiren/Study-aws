# Systems Manager (SSM)

Conjunto de ferramentas para **operar** a infraestrutura. As mais usadas nos estudos:

| Recurso | Para que serve |
|---------|----------------|
| **Parameter Store** | Guarda configurações simples (hierarquia `/app/prod/db`) |
| **Session Manager** | Acesso shell a instâncias **sem SSH e sem abrir portas** |
| **Run Command** | Executa comandos em várias instâncias ao mesmo tempo |
| **Patch Manager** | Aplica atualizações de segurança automaticamente |
| **State Manager** | Mantém a configuração desejada das instâncias |
| **Automation** | Runbooks para tarefas operacionais |

Os parâmetros públicos (como a AMI mais recente do Amazon Linux usada na pasta [ec2](../ec2/))
também vêm do Parameter Store.

## Tipos de parâmetro

- `String`, `StringList` e `SecureString` (criptografado com KMS).
- Camadas **Standard** (gratuita, até 4 KB) e **Advanced** (até 8 KB, paga).

## Exemplo

[`exemplo.py`](exemplo.py) grava e lê parâmetros com boto3.

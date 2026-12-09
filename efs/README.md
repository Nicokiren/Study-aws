# EFS – Elastic File System

O EFS é um **sistema de arquivos de rede (NFS)** elástico e compartilhado: cresce e encolhe sozinho e
pode ser montado por **várias instâncias EC2, containers ECS/EKS e funções Lambda** ao mesmo tempo, em várias AZs.

## Conceitos

- **File system** + **mount targets** (um por AZ, dentro da VPC) + **security group** liberando a porta 2049 (NFS).
- **Classes de armazenamento**: Standard, Infrequent Access e Archive, com *lifecycle management* automático.
- **Modos de throughput**: Elastic (recomendado), Provisioned e Bursting.
- **Access points**: pontos de entrada com usuário e diretório raiz fixos (bom para Lambda e containers).
- Criptografia em repouso e em trânsito (KMS/TLS).

## Armazenamento: quando usar cada um

| Serviço | Tipo | Compartilhado? |
|---------|------|----------------|
| S3 | Objetos | Sim (via API) |
| EBS | Bloco (disco) | Não (uma instância, em geral) |
| EFS | Arquivos (NFS, Linux) | Sim |

## Exemplo

[`template.yaml`](template.yaml) cria um file system criptografado com limpeza automática para IA.

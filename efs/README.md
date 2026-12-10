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

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma VPC com sub-redes: use a padrão (`aws ec2 describe-subnets --filters Name=default-for-az,Values=true`) ou a stack da pasta [vpc](../vpc/)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://efs/template.yaml
aws cloudformation deploy --template-file efs/template.yaml \
  --stack-name estudo-efs \
  --parameter-overrides SubnetId=subnet-XXXX SecurityGroupId=sg-XXXX
```

**Validar o resultado**

```bash
aws efs describe-file-systems --query 'FileSystems[].[FileSystemId,LifeCycleState]'
# Em uma EC2 da mesma VPC (porta 2049 liberada no security group):
#   sudo yum install -y amazon-efs-utils
#   sudo mount -t efs ID_DO_SISTEMA:/ /mnt/efs && echo ok > /mnt/efs/teste.txt
```

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-efs
aws cloudformation wait stack-delete-complete --stack-name estudo-efs
```

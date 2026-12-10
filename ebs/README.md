# EBS – Elastic Block Store

O EBS fornece **discos (volumes de bloco)** para instâncias EC2. O volume persiste independentemente da instância
e fica numa única AZ.

## Tipos de volume

| Tipo | Uso |
|------|-----|
| **gp3** (SSD) | Padrão geral; IOPS e throughput ajustáveis, mais barato que gp2 |
| **io2 / io2 Block Express** (SSD) | Alto desempenho e baixa latência (bancos críticos) |
| **st1** (HDD) | Throughput alto e sequencial (big data, logs) |
| **sc1** (HDD) | Dados raramente acessados, mais barato |

## Conceitos

- **Snapshot**: backup incremental armazenado no S3; permite copiar entre regiões e criar novos volumes.
- **Criptografia** com KMS, sem perda relevante de desempenho.
- **Elastic Volumes**: aumenta tamanho ou muda o tipo sem desligar a instância.
- **Delete on termination**: o disco raiz é apagado junto com a instância por padrão.
- **Instance store**: disco físico local, muito rápido, porém **efêmero**.

## Exemplo

[`template.yaml`](template.yaml) cria um volume gp3 criptografado e anexa a uma instância existente.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Uma instância [EC2](../ec2/) rodando; a zona do volume deve ser a mesma da instância

**Rodar**

```bash
aws cloudformation validate-template --template-body file://ebs/template.yaml
aws cloudformation deploy --template-file ebs/template.yaml \
  --stack-name estudo-ebs \
  --parameter-overrides InstanciaId=i-XXXX ZonaDisponibilidade=us-east-1a
```

**Validar o resultado**

```bash
aws ec2 describe-volumes --filters Name=tag:aws:cloudformation:stack-name,Values=estudo-ebs
# Dentro da instância (via SSM/SSH):
#   lsblk
#   sudo mkfs -t xfs /dev/xvdf && sudo mount /dev/xvdf /mnt
# Snapshot do volume:
aws ec2 create-snapshot --volume-id vol-XXXX --description estudo
```

Apague os snapshots depois: `aws ec2 delete-snapshot --snapshot-id snap-XXXX`.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-ebs
aws cloudformation wait stack-delete-complete --stack-name estudo-ebs
```

# KMS – Key Management Service

O KMS cria e gerencia **chaves de criptografia**. Os serviços da AWS (S3, EBS, RDS, SQS...) usam o KMS
para criptografar dados em repouso, e você controla quem pode usar cada chave.

## Tipos de chave

- **AWS managed keys** (`aws/s3`): criadas pela AWS, sem custo de chave.
- **Customer managed keys (CMK)**: criadas por você, com política própria, rotação e auditoria.
- **Simétricas** (AES-256): padrão; **assimétricas** (RSA/ECC): assinatura e criptografia com chave pública.

## Envelope encryption

O KMS só criptografa até 4 KB diretamente. Para dados maiores:
1. `GenerateDataKey` devolve uma chave de dados em texto e a mesma cifrada.
2. Você criptografa o dado com a chave de dados e **descarta** a versão em texto.
3. Guarda o dado cifrado junto com a chave de dados cifrada.
4. Para ler, chama `Decrypt` no KMS e recupera a chave de dados.

## Pontos importantes

- Cada uso da chave é registrado no **CloudTrail**.
- Ative a **rotação automática** anual.
- Apagar uma chave tem espera de 7 a 30 dias; dados cifrados ficam ilegíveis.

## Exemplo

[`template.yaml`](template.yaml) cria uma chave com alias e rotação automática.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://kms/template.yaml
aws cloudformation deploy --template-file kms/template.yaml \
  --stack-name estudo-kms \
  --capabilities CAPABILITY_IAM
```

**Validar o resultado**

```bash
aws kms describe-key --key-id alias/estudo
echo 'segredo' > /tmp/s.txt
aws kms encrypt --key-id alias/estudo --plaintext fileb:///tmp/s.txt \
  --query CiphertextBlob --output text | base64 -d > /tmp/s.enc
aws kms decrypt --ciphertext-blob fileb:///tmp/s.enc --query Plaintext --output text | base64 -d
```

Chaves KMS não são apagadas na hora: ao excluir a stack ficam em espera de 7 a 30 dias antes da remoção definitiva.

**Limpar os recursos**

```bash
aws cloudformation delete-stack --stack-name estudo-kms
aws cloudformation wait stack-delete-complete --stack-name estudo-kms
```

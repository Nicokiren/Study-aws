# S3 – Simple Storage Service

O S3 armazena **objetos** (arquivos de qualquer tipo) dentro de **buckets**.
É praticamente ilimitado, muito durável (99,999999999%) e cobra pelo que você usa.

## Conceitos principais

- **Bucket**: o "container" dos arquivos. O nome é único no mundo inteiro.
- **Objeto**: o arquivo em si, mais metadados. Tamanho máximo de 5 TB.
- **Chave (key)**: o caminho do objeto, ex.: `fotos/2024/praia.jpg`.
  Não existem pastas de verdade; o `/` é só parte do nome.
- **Classes de armazenamento**: Standard, Intelligent-Tiering, Standard-IA,
  Glacier... quanto mais "frio", mais barato guardar e mais caro/lento ler.
- **Versionamento**: guarda versões antigas de cada objeto.
- **Lifecycle**: regras para mover ou apagar objetos automaticamente.

## Segurança

- Por padrão, buckets são **privados** e o **Block Public Access** vem ativado.
- O acesso é controlado por **policies IAM** e por **bucket policies**.
- Criptografia em repouso (SSE-S3) já vem ativada por padrão.
- Para compartilhar um arquivo privado por tempo limitado, use **URLs pré-assinadas**.

## Casos de uso comuns

- Hospedar sites estáticos (HTML, CSS, JS).
- Guardar uploads de usuários, backups e logs.
- Data lake para análise com Athena.
- Disparar uma Lambda sempre que um arquivo chegar (evento `s3:ObjectCreated`).

## Exemplo

- [`template.yaml`](template.yaml): bucket privado com versionamento,
  criptografia e regra de lifecycle.
- [`exemplo.py`](exemplo.py): upload, listagem e URL pré-assinada com boto3.

```bash
aws cloudformation deploy --template-file s3/template.yaml --stack-name estudo-s3

# Comandos úteis da CLI
aws s3 cp arquivo.txt s3://NOME-DO-BUCKET/
aws s3 ls s3://NOME-DO-BUCKET/
aws s3 presign s3://NOME-DO-BUCKET/arquivo.txt --expires-in 300
```

> Para apagar a stack, o bucket precisa estar vazio:
> `aws s3 rm s3://NOME-DO-BUCKET --recursive`

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Python 3.9+ e boto3 (`pip install boto3`)

**Rodar**

```bash
aws cloudformation deploy --template-file s3/template.yaml --stack-name estudo-s3
BUCKET=$(aws cloudformation describe-stacks --stack-name estudo-s3 --query "Stacks[0].Outputs[?OutputKey=='NomeDoBucket'].OutputValue" --output text)
python s3/exemplo.py $BUCKET
```

**Validar o resultado**

```bash
aws s3 ls s3://$BUCKET/ --recursive
aws s3api get-bucket-versioning --bucket $BUCKET
aws s3api get-bucket-encryption --bucket $BUCKET
```

A URL pré-assinada impressa pelo script deve abrir o arquivo no navegador até expirar.

**Limpar os recursos**

```bash
aws s3 rm s3://$BUCKET --recursive
# Com versionamento, apague também as versões antigas (console: *Empty*)
aws cloudformation delete-stack --stack-name estudo-s3
```

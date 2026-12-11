# CloudFront – CDN

O CloudFront é a **CDN** (Content Delivery Network) da AWS. Ele guarda cópias do conteúdo em
centenas de **edge locations** próximas dos usuários, reduzindo latência e carga na origem.

## Conceitos

- **Distribution**: a configuração da CDN, com um domínio `xxxx.cloudfront.net`.
- **Origin**: de onde vem o conteúdo (bucket S3, ALB, API Gateway ou qualquer servidor HTTP).
- **Behavior**: regras por caminho (`/api/*`, `/static/*`) com cache e protocolo próprios.
- **TTL**: tempo que o conteúdo fica em cache na borda.
- **Invalidation**: força a atualização de arquivos em cache (`/*`).
- **OAC (Origin Access Control)**: permite que só o CloudFront leia o bucket S3 privado.
- **Lambda@Edge / CloudFront Functions**: executam código na borda (redirecionamentos, headers).

## Quando usar

Sites estáticos, imagens/vídeos, APIs com cache e proteção contra DDoS (junto com WAF e Shield).

## Exemplo

[`template.yaml`](template.yaml) publica um bucket S3 privado através do CloudFront com HTTPS.

```bash
aws cloudformation deploy --template-file cloudfront/template.yaml --stack-name estudo-cloudfront
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)

**Rodar**

```bash
aws cloudformation validate-template --template-body file://cloudfront/template.yaml
aws cloudformation deploy --template-file cloudfront/template.yaml \
  --stack-name estudo-cloudfront
```

**Validar o resultado**

```bash
DOM=$(aws cloudformation describe-stacks --stack-name estudo-cloudfront --query "Stacks[0].Outputs[?OutputKey=='Dominio'].OutputValue" --output text)
# Envie uma página para o bucket criado pela stack (nome em list-stack-resources)
aws cloudformation list-stack-resources --stack-name estudo-cloudfront
aws s3 cp index.html s3://NOME_DO_BUCKET/index.html
curl -I https://$DOM/index.html     # 200 e cabeçalho x-cache
```

A distribuição leva alguns minutos para ficar `Deployed`. Depois de trocar um arquivo, invalide o cache: `aws cloudfront create-invalidation --distribution-id ID --paths '/*'`.

**Limpar os recursos**

```bash
aws s3 rm s3://NOME_DO_BUCKET --recursive
aws cloudformation delete-stack --stack-name estudo-cloudfront
aws cloudformation wait stack-delete-complete --stack-name estudo-cloudfront
```

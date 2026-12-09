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

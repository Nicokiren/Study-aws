# Transfer Family – SFTP, FTPS e FTP gerenciados

Oferece servidores **SFTP/FTPS/FTP/AS2** gerenciados que gravam direto no **S3** ou no **EFS**. Ideal quando parceiros ainda enviam arquivos por esses protocolos.

## Conceitos

- **Server**: endpoint do protocolo (público ou dentro da VPC).
- **Usuário**: mapeado a uma role IAM e a uma pasta (`home directory`) no bucket.
- **Autenticação**: chave SSH, diretório externo ou Lambda customizada.
- **Workflows**: ações pós-upload (copiar, marcar, chamar Lambda).

Cobrado por hora do servidor ligado e por GB transferido: desligue ao terminar os estudos.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Bucket [S3](../s3/) de destino e uma role com acesso a ele
- O servidor **cobra por hora** enquanto existir

**Rodar**

```bash
aws transfer create-server --protocols SFTP --domain S3 --endpoint-type PUBLIC \
  --identity-provider-type SERVICE_MANAGED
aws transfer create-user --server-id s-XXXX --user-name estudo \
  --role ARN_DA_ROLE --home-directory /SEU-BUCKET \
  --ssh-public-key-body "$(cat ~/.ssh/id_rsa.pub)"
```

**Validar o resultado**

```bash
sftp estudo@s-XXXX.server.transfer.REGIAO.amazonaws.com
# put arquivo.txt  -> confira com: aws s3 ls s3://SEU-BUCKET/
```

**Limpar os recursos**

```bash
aws transfer delete-server --server-id s-XXXX
```

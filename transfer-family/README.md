# Transfer Family – SFTP, FTPS e FTP gerenciados

Oferece servidores **SFTP/FTPS/FTP/AS2** gerenciados que gravam direto no **S3** ou no **EFS**. Ideal quando parceiros ainda enviam arquivos por esses protocolos.

## Conceitos

- **Server**: endpoint do protocolo (público ou dentro da VPC).
- **Usuário**: mapeado a uma role IAM e a uma pasta (`home directory`) no bucket.
- **Autenticação**: chave SSH, diretório externo ou Lambda customizada.
- **Workflows**: ações pós-upload (copiar, marcar, chamar Lambda).

Cobrado por hora do servidor ligado e por GB transferido: desligue ao terminar os estudos.

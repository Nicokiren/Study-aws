# IAM Identity Center (antigo AWS SSO)

Centraliza o **acesso de pessoas** a várias contas AWS e aplicativos, com **login único (SSO)**. Substitui a criação de usuários IAM com chaves fixas em cada conta.

## Conceitos

- **Fonte de identidades**: diretório próprio, Active Directory ou provedor externo (Okta, Entra ID, Google).
- **Permission set**: conjunto de permissões (política IAM) que vira uma role em cada conta atribuída.
- **Atribuição**: liga um usuário/grupo a um permission set em uma ou mais contas.
- **Credenciais temporárias**: o acesso expira sozinho, sem chaves de longa duração.

## IAM Identity Center x IAM x Cognito

| Serviço | Para quem |
|---------|-----------|
| **Identity Center** | **Funcionários** acessando contas AWS e apps corporativos |
| **IAM** | Permissões de serviços e aplicações dentro de uma conta |
| **Cognito** | **Clientes finais** do seu aplicativo |

## Uso na CLI

```bash
aws configure sso          # configura o perfil uma vez
aws sso login --profile estudo
aws s3 ls --profile estudo
```

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Identity Center habilitado (console, uma vez, normalmente na conta de gerenciamento da [Organizations](../organizations/))

**Rodar**

```bash
aws configure sso      # informa a URL do portal, a região e escolhe conta/permission set
aws sso login --profile NOME_DO_PERFIL
```

**Validar o resultado**

```bash
aws sts get-caller-identity --profile NOME_DO_PERFIL
aws sso-admin list-instances
```

**Limpar os recursos**

```bash
aws sso logout
# Remova usuários, grupos e permission sets de teste pelo console do Identity Center.
```

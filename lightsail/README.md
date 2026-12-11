# Lightsail

Servidores virtuais, bancos, load balancers e armazenamento com **preço fixo mensal** e painel simples. É a porta de entrada da AWS para sites, blogs (WordPress) e projetos pequenos.

## Lightsail x EC2

| | Lightsail | EC2 |
|---|---|---|
| Preço | Fixo por plano (a partir de ~US$ 5/mês) | Por uso |
| Configuração | Poucos cliques | Muito flexível |
| Escala | Limitada | Praticamente ilimitada |
| Ideal para | Sites e protótipos | Aplicações de produção em escala |

Também oferece **containers**, **bancos gerenciados**, **CDN** e **IP estático**. É possível migrar para EC2 depois, via snapshot.

## Como rodar/testar

> Comandos de referência, **não executados** contra uma conta AWS real. Use uma conta de estudo, confira a região (`aws configure get region`) e lembre que alguns recursos geram custo.

**Pré-requisitos**

- AWS CLI v2 configurada (`aws sts get-caller-identity` deve responder)
- Plano de preço fixo; o primeiro mês pode ser grátis em contas novas

**Rodar**

```bash
aws lightsail get-blueprints --query 'blueprints[?contains(blueprintId,`wordpress`)].blueprintId'
aws lightsail create-instances --instance-names estudo-ls \
  --availability-zone us-east-1a --blueprint-id amazon_linux_2023 --bundle-id nano_3_0
```

**Validar o resultado**

```bash
aws lightsail get-instance --instance-name estudo-ls --query 'instance.[state.name,publicIpAddress]'
```

**Limpar os recursos**

```bash
aws lightsail delete-instance --instance-name estudo-ls
```

# Exemplo com eksctl

```bash
# Cria cluster com 2 nós pequenos (leva ~15 min)
eksctl create cluster --name estudo-eks --region us-east-1 \
  --nodegroup-name nos --node-type t3.small --nodes 2

# Confirma a conexão
kubectl get nodes
```

## deployment.yaml

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 2
  selector:
    matchLabels: { app: web }
  template:
    metadata:
      labels: { app: web }
    spec:
      containers:
        - name: nginx
          image: nginx:stable
          ports: [{ containerPort: 80 }]
---
apiVersion: v1
kind: Service
metadata:
  name: web
spec:
  type: LoadBalancer # cria um load balancer na AWS
  selector: { app: web }
  ports: [{ port: 80 }]
```

```bash
kubectl apply -f deployment.yaml
kubectl get service web   # espere o EXTERNAL-IP aparecer
```

## Limpeza (importante!)

```bash
kubectl delete -f deployment.yaml
eksctl delete cluster --name estudo-eks --region us-east-1
```

# Simulado de Historia - 7 Serie

Aplicacao Python para estudar os capitulos do material em `7serie/materia/historia`.

Recursos:

- guia de estudo no inicio de cada capitulo disponivel;
- resumo por capitulo;
- explicacao dos principais conceitos;
- 20 questoes por capitulo disponivel;
- questoes dissertativas;
- questoes de multipla escolha;
- espaco para respostas;
- correcao automatica com nota de 0 a 10;
- exibicao de acertos, erros e respostas corretas;
- consulta das imagens originais do material.

Observacao: o diretorio `Capitulo-03` nao foi encontrado no material anexado. O capitulo 03 aparece como pendente no sistema, sem questoes geradas.

## Local

```bash
python app.py
```

## Minikube

Build da imagem usando o Docker do Minikube:

```bash
eval $(minikube docker-env)
docker build -t simulado-historia:latest -f simulado-historia/Dockerfile .
kubectl apply -f simulado-historia/k8s/
minikube service simulado-historia --url
```

Servico publicado:

- URL para acessar no Windows: `http://localhost:18080`
- URL NodePort dentro do ambiente Minikube/WSL: `http://192.168.49.2:30080`

O acesso por `localhost:18080` depende do port-forward:

```bash
kubectl port-forward --address 0.0.0.0 svc/simulado-historia 18080:80
```

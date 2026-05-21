# Treinamento

## Minikube no WSL 2

Ambiente validado em `Ubuntu-24.04` rodando no WSL 2.

Ferramentas encontradas:

- Minikube: `v1.38.1`
- kubectl: `v1.30.14`
- Docker Engine: `29.3.0`

Cluster iniciado com:

```bash
minikube start --driver=docker
```

Status confirmado:

```text
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured
```

No Kubernetes:

```text
minikube   Ready   control-plane   Kubernetes v1.35.1
```

Pods do namespace `kube-system` verificados como `Running`, incluindo:

- `coredns`
- `etcd-minikube`
- `kube-apiserver-minikube`
- `kube-controller-manager-minikube`
- `kube-proxy`
- `kube-scheduler-minikube`
- `storage-provisioner`

Comandos uteis:

```bash
minikube status
kubectl get nodes -o wide
kubectl get pods -A
```

## Simulado de Historia

Foi criada uma aplicacao Python para treinamento e simulado com o material de `7serie/materia/historia`.

Local do projeto:

```text
treinamento/simulado-historia
```

URL de acesso:

```text
http://localhost:18080
```

Recursos disponiveis:

- guia de estudo no inicio de cada capitulo disponivel;
- resumo por capitulo;
- conceitos principais;
- 20 questoes por capitulo disponivel;
- questoes dissertativas e de multipla escolha;
- campo para respostas;
- correcao automatica com nota de 0 a 10;
- exibicao de perguntas certas, erradas e respostas corretas;
- imagens originais dos capitulos como referencia.

Observacao: o diretorio `Capitulo-03` nao foi encontrado no material de historia, entao o capitulo 03 aparece como pendente no simulado, sem questoes geradas.

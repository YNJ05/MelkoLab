# MelkoLab

Petite API HTTP en Python. La route `GET /` renvoie un message au format JSON.

## Lancer avec Docker

Depuis la racine du dépôt, avec Docker en cours d'exécution, lancer

```sh
docker build -t melkolab:local .
docker run --rm -p 127.0.0.1:8080:8080 melkolab:local
```

Dans un second terminal, avec Python 3 installé, tester les routes et la réponse 404.

```sh
curl http://127.0.0.1:8080/
python3 -m unittest -v
```

Arrêter le conteneur avec Ctrl+C pour libérer le port 8080.

## Déployer sur kind

Installer kind et kubectl. Conserver l'image construite à l'étape précédente.
Créer le cluster avec **une seule** des deux méthodes suivantes.

Avec la CLI kind

```sh
kind create cluster --name melkolab
kubectl config use-context kind-melkolab
```

Avec Terraform

```sh
terraform -chdir=terraform init
terraform -chdir=terraform apply
export KUBECONFIG="$PWD/terraform/kubeconfig"
```

Charger l'image dans le cluster, appliquer les manifestes et ouvrir un accès local au Service.

```sh
kind load docker-image melkolab:local --name melkolab
kubectl apply -f k8s/
kubectl rollout status deployment/melkolab --timeout=120s
kubectl port-forward service/melkolab 8080:80
```

Relancer `python3 -m unittest -v` dans un second terminal. GitHub Actions automatise la construction, le déploiement sur un cluster temporaire et ces tests à chaque push et pull request.

Après les tests, arrêter la redirection avec Ctrl+C. Supprimer le cluster avec
`kind delete cluster --name melkolab` ou, pour la méthode Terraform,
`terraform -chdir=terraform destroy` puis `unset KUBECONFIG`.

## Choix techniques

- La bibliothèque standard Python suffit pour ces trois routes. Alpine limite la taille de l'image et le processus utilise l'UID 10001.
- Deux réplicas servent les requêtes derrière un Service interne. L'image est chargée directement dans kind pour éviter de dépendre d'un registre.
- Kubernetes retire un pod du trafic si `/readyz` échoue et redémarre le conteneur après des échecs répétés de `/healthz`. Les deux sondes vérifient le serveur HTTP car l'API ne dépend d'aucun service externe.

## Améliorations

Pour une mise en production, utiliser un serveur HTTP adapté, publier des images versionnées par commit, analyser leurs vulnérabilités et mesurer la latence et le taux d'erreurs.

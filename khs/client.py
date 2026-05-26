from kubernetes import client, config
from kubernetes.config import ConfigException


def load_kube_client() -> client.CoreV1Api:
    """
    Carrega o kubeconfig e retorna um cliente CoreV1Api.
    Tenta carregar do kubeconfig local (~/.kube/config).
    Se não encontrar, tenta autenticação in-cluster (dentro de um pod).
    """
    try:
        config.load_kube_config()
    except ConfigException:
        config.load_incluster_config()

    return client.CoreV1Api()


def load_apps_client() -> client.AppsV1Api:
    """
    Retorna um cliente AppsV1Api para interagir com Deployments.
    Assume que load_kube_client() já foi chamado antes, ou chama novamente.
    """
    try:
        config.load_kube_config()
    except ConfigException:
        config.load_incluster_config()

    return client.AppsV1Api()


def list_namespaces() -> list[str]:
    """
    Lista todos os namespaces do cluster atual.
    Útil para validar que a conexão está funcionando.
    """
    core = load_kube_client()
    namespaces = core.list_namespace()
    return [ns.metadata.name for ns in namespaces.items]
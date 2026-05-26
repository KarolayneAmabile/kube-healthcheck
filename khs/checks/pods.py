from khs.client import load_kube_client

HEALTHY_PHASES = {"Running", "Succeeded"}

def get_unhealthy_pods(namespace: str | None = None, label: str | None = None) -> list[dict]:
    core = load_kube_client()

    if namespace:
        pods = core.list_namespaced_pod(namespace=namespace, label_selector=label)
    else:
        pods = core.list_pod_for_all_namespaces(label_selector=label)

    unhealthy = []
    for pod in pods.items:
        phase = pod.status.phase or "Unknown"
        if phase not in HEALTHY_PHASES:
            unhealthy.append({
                "namespace": pod.metadata.namespace,
                "name": pod.metadata.name,
                "phase": phase,
            })

    return unhealthy
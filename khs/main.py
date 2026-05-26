import click
from khs.client import list_namespaces
from khs.checks.pods import get_unhealthy_pods


@click.group()
def cli():
    """khs — Kubernetes Health Check CLI"""
    pass


@cli.command()
def status():
    """Valida a conexão com o cluster e lista os namespaces."""
    try:
        namespaces = list_namespaces()
        click.echo("Conexão OK. Namespaces encontrados:")
        for ns in namespaces:
            click.echo(f"  - {ns}")
    except Exception as e:
        click.echo(f"Erro ao conectar no cluster: {e}", err=True)
        raise SystemExit(1)


@cli.group()
def check():
    """Executa checks de saúde no cluster."""
    pass


@check.command()
@click.option("--namespace", "-n", default=None, help="Filtrar por namespace")
@click.option("--label", "-l", default=None, help="Filtrar por label")
def pods(namespace, label):
    """Lista pods que não estão Running ou Succeeded."""
    results = get_unhealthy_pods(namespace=namespace, label=label)
    if not results:
        click.echo("Todos os pods estão saudáveis!")
        return
    for pod in results:
        click.echo(f"{pod['namespace']}/{pod['name']} — {pod['phase']}")
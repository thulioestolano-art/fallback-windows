"""Normaliza uma lista de tarefas e verifica a resposta do provedor opcional."""
import argparse
import json
import subprocess
import sys
from pathlib import Path


def normalizar(entrada):
    tarefas = []
    for linha in entrada.splitlines():
        tarefa = linha.strip().removeprefix("- ").strip()
        if tarefa:
            tarefas.append(f"- {tarefa}")
    return "\n".join(tarefas) + ("\n" if tarefas else "")


def executar(args):
    entrada = args.entrada.read_text(encoding="utf-8-sig")
    esperado = normalizar(entrada)
    resultado = esperado
    origem = "local"
    if args.provedor:
        pedido = {"tarefa": "Formate como lista Markdown, uma tarefa por linha, preservando o texto e a ordem.", "texto": entrada}
        try:
            processo = subprocess.run(
                args.provedor, input=json.dumps(pedido).encode("utf-8"),
                capture_output=True, timeout=args.timeout, check=True,
            )
            resposta = processo.stdout.decode("utf-8").replace("\r\n", "\n")
            if resposta.splitlines() != esperado.splitlines():
                raise ValueError("a resposta alterou o conteúdo ou o formato")
            resultado = resposta.rstrip("\n") + ("\n" if esperado else "")
            origem = "provedor"
        except (OSError, subprocess.SubprocessError, ValueError) as erro:
            print(f"Usando a rotina local ({type(erro).__name__}).", file=sys.stderr)
    with args.saida.open("x", encoding="utf-8", newline="\n") as destino:
        destino.write(resultado)
    print(f"Origem: {origem} | Arquivo: {args.saida}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entrada", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("--timeout", type=int, default=10, metavar="SEGUNDOS")
    parser.add_argument("--provedor", nargs=argparse.REMAINDER, help="Comando e argumentos, por último")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("O tempo limite precisa ser positivo.")
    if args.provedor == []:
        parser.error("Informe o comando do provedor.")
    try:
        executar(args)
    except (OSError, UnicodeError) as erro:
        parser.exit(1, f"Erro: {erro}\n")

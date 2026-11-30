"""Simulador local do contrato de entrada e saída de um provedor."""
import json
import sys

if __name__ == "__main__":
    if sys.argv[1:] == ["indisponivel"]:
        sys.exit(1)
    if sys.argv[1:] == ["resposta-invalida"]:
        sys.stdout.buffer.write(b"Resposta sem relacao com as tarefas.")
        sys.exit(0)
    if sys.argv[1:] != ["disponivel"]:
        sys.exit("Modos: disponivel, indisponivel, resposta-invalida")
    pedido = json.load(sys.stdin.buffer)
    for linha in pedido["texto"].splitlines():
        item = linha.strip().removeprefix("- ").strip()
        if item:
            sys.stdout.buffer.write(f"- {item}\n".encode("utf-8"))

"""
port_scanner.py — Modulo Port Scanner da Suite de Seguranca.
Construido na AULA 3 (sockets + threading).
>>> USO APENAS CONTRA A VM ALVO DO LABORATORIO OU COM AUTORIZACAO. <<<
"""

import socket
from concurrent.futures import ThreadPoolExecutor

import helpers

SERVICOS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
    53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
    443: "HTTPS", 3306: "MySQL", 3389: "RDP", 8080: "HTTP-alt",
}


def verificar_porta(alvo, porta):
    """Retorna a porta se estiver aberta; None se estiver fechada."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as conexao:
        conexao.settimeout(0.5)
        if conexao.connect_ex((alvo, porta)) == 0:
            return porta
    return None


def executar():
    helpers.aviso_etico()
    helpers.banner("Port Scanner")

    alvo = input("IP do alvo (VM do laboratorio): ").strip()
    porta_inicial = int(input("Porta inicial [1]: ") or 1)
    porta_final = int(input("Porta final [1024]: ") or 1024)

    print(f"\nEscaneando {alvo} (portas {porta_inicial} a {porta_final})...\n")

    portas = range(porta_inicial, porta_final + 1)
    abertas = []

    with ThreadPoolExecutor(max_workers=100) as executor:
        for resultado in executor.map(lambda p: verificar_porta(alvo, p), portas):
            if resultado is not None:
                abertas.append(resultado)

    abertas.sort()

    linhas = [f"Relatorio de varredura - alvo {alvo}", ""]
    if abertas: 
        for porta in abertas:
            servico = SERVICOS.get(porta, "desconhecido")
            texto = f"[ABERTA] porta {porta} -> {servico}"
            print("  " + texto)
            linhas.append(texto)
    else:
        print("  Nenhuma porta aberta encontrada.")
        linhas.append("Nenhuma porta aberta encontrada.")

    print(f"\nResumo: {len(abertas)} porta(s) aberta(s).")
    helpers.salvar_resultados("port_scanner", "\n".join(linhas))
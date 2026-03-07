import socket
import os

HOST = "0.0.0.0"
PORT = 5050
SENHA = "1234"

HOSTS_PATH = r"C:\Windows\System32\drivers\etc\hosts"

SITES_BLOCK =[
]

CLOSE_LIST = [
    "chrome.exe",
    "msedge.exe",
    "opera.exe"
]

def bloquear(programs, apps):
    with open(HOSTS_PATH, "r", encoding="utf-8") as f:
        linhas = f.read()
    with open(HOSTS_PATH, "a", encoding="utf-8") as f:
        for site in programs:
            SITES_BLOCK.append(site)
            linha = f"127.0.0.1 {site}"
            if linha not in linhas:
                f.write("\n" + linha)
    os.system("ipconfig /flushdns")
    for app in CLOSE_LIST:
        os.system(f'taskkill /F /IM "{app}"')
    for app in apps:
        os.system(f'taskkill /F /IM "{app}"')

def liberar():
    with open(HOSTS_PATH, "r") as f:
        linhas = f.readlines()
    with open(HOSTS_PATH, "w") as f:
        for linha in linhas:
            if not any(site in linha for site in SITES_BLOCK):
                f.write(linha)



with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print("Servidor rodando...")

    while True:
        conn, addr = s.accept()
        with conn:
            data= conn.recv(1024).decode()
            print(data)
            senha, comando, programs, apps = data.split("|")

            if senha == SENHA:
                if comando == "B":
                    bloquear(programs.split(","), apps.split(","))
                elif comando == "O":
                    liberar()
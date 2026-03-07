import socket

# IP_MAIN = "192.168.0.12" #THIS
# IP_MAIN = "192.168.0.6" #0 - emanuel
IP_MAIN = "192.168.0.5"

PORT = 5050

def enviar(comando, ips, programs, apps):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        for ip in ips:
            s.connect((ip, PORT))
            s.sendall(f"1234|{comando}|{",".join(programs)}|{",".join(apps)}".encode())

enviar("O",[
    # "192.168.0.12",
    # "192.168.0.6",
    "192.168.0.5"
], [
    "www.youtube.com",
    "www.roblox.com",
    "www.google.com",
    "music.youtube.com",
    "open.spotify.com"
], [
    "RobloxPlayerInstaller.exe",
    "RobloxCrashHandler.exe",
    "RobloxPlayerBeta.exe"
])
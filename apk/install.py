import subprocess
import sys
import os

def instalar_dependencias():
    if os.path.exists('requirements.txt'):
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])

instalar_dependencias()

# Seu código principal aqui
print("Dependências instaladas. Rodando o programa...")
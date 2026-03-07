import psutil

for processo in psutil.process_iter(['pid', 'name']):
    print(f"PID: {processo.info['pid']} - Nome: {processo.info['name']}")
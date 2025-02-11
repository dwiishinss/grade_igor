import json

cursos = [
    [{"nome": "turma 1",
      "turnos": [["Vespertino"],["Vespertino"],["Matutino"],["Vespertino"],["Vespertino"],[],[]],
      "materias":[{"nome":"Algoritmos e Programação"}]}]
]

for i in profs:
    saida.append({"name":i})

with open("config.json", "w") as file:
    data["IFTM"]["professores"] = saida
    json.dump(data, file, indent=4)
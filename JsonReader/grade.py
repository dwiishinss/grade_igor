import json

data = {
    "cursos":[],
    "schedules":[],
    "teachers": []
}

for i in range(16):
    aux = input()
    data['schedules'].append(aux)

for i in range(70):
    aux = input()
    data['teachers'].append({
        "name": aux,
        "restriction" : []
    })

materia = {
    '0': [],
    '1': [],
    '2': [],
    '3': [],
    '4': [],
    '5': [],
    '6': [],
    '7': [],
    '8': [],
    '9': []
}
restrictions = []

for i in range(66):
    aux = input()
    aux = aux.split("-")
    materia[aux[1]].append({
        "name": aux[0],
        "teacher": aux[4],
        "aulas": int(aux[2])
    })
for i in range(10):
    aux = input().split('-')
    aux1 = input().split('-')
    aux2 = input().split('-')
    aux3 = input().split('-')
    aux4 = input().split('-')
    restrictions.append({
        'turma': i,
        'segunda': aux,
        'terca': aux1,
        'quarta': aux2,
        'quinta': aux3,
        'sexta': aux4,
        'sabado': [],
        'domingo': [],
        'materias': materia['%d' % i]
    })

data['cursos'].append({
    "name": "Engenharia de Computação",
    "turmas": restrictions
})


file_path = 'data.json'
with open(file_path, 'w') as file:
    json.dump(data, file, indent=4)

print(f"Data has been written to {file_path} with pretty formatting.")
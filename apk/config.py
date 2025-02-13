import json

def readJson(arquive_name, save):
    with open(arquive_name, "r") as arquive:
        data = json.load(arquive)
        maxMat = data[save]["advanced"][0]
        tempAula = data[save]["advanced"][1]
        turnos = []
        for i in data[save]["turnos"]:
            name = i["name"]
            inicio = i["iniciohora"]*60 + i["iniciomin"]
            fim = i["fimhora"]*60 + i["fimmin"]
            aulas = []
            for j in range(i["aulas horas"]):
                aulas.append(i["aulas horas"][j]*60 + i["aulas minutos"][j])
            turnos.append(
                Turnos(name, inicio, fim, aulas)
            )
        materias = data[save]["materias"]
        for i in data[save]["professores"]:
            name = i["name"]
            restriction = i[""]

class Config:
    def __init__(self, maxMat, tempAula, turnos, materias, professores, cursos):
        self.maxMat = maxMat
        self.tempAula = tempAula
        self.turnos = turnos
        self.materias = materias
        self.professores = professores
        self.cursos = cursos

class Turnos:
    def __init__(self, name, start, end, aulas):
        self.name = name
        self.start = start
        self.end = end
        self.aulas = aulas

class Professor:
    def __init__(self, name, restriction):
        self.name = name
        self.restriction = restriction

class Curso:
    def __init__(self, name, turno, turmas):
        self.name = name
        self.turno = turno
        self.turmas = turmas

class Turma:
    def __init__(self, turnos, materias):
        self.turnos = turnos
        self.materias = materias

class Materia:
    def __init__(self, name, professor, aula):
        self.name = name
        self.professor = professor
        self.aula = aula
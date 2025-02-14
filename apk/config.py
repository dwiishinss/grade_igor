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
            for j in range(len(i["aulas horas"])):
                aulas.append(i["aulas horas"][j]*60 + i["aulas minutos"][j])
            turnos.append(
                Turnos(name, inicio, fim, aulas)
            )
        materias = data[save]["materias"]
        professores = []
        for i in data[save]["professores"]:
            name = i["name"]
            restriction = i["restriction"]
            professores.append(Professor(name, restriction))
        cursos = []
        for i in data[save]["cursos"]:
            seg = i["turmas"][0]["segunda"]
            ter = i["turmas"][0]["terca"]
            qua = i["turmas"][0]["quarta"]
            qui = i["turmas"][0]["quinta"]
            sex = i["turmas"][0]["sexta"]
            sab = i["turmas"][0]["sabado"]
            dom = i["turmas"][0]["domingo"]
            turno = [seg, ter, qua, qui, sex, sab, dom]
            turmas = []
            for j in range(1, len(i["turmas"])):
                materias = []
                for k in i["turmas"][j]["materias"]:
                    materias.append(Materia(k["name"], int(k["teacher"]), k["aulas"]))
                seg = i["turmas"][j]["segunda"]
                ter = i["turmas"][j]["terca"]
                qua = i["turmas"][j]["quarta"]
                qui = i["turmas"][j]["quinta"]
                sex = i["turmas"][j]["sexta"]
                sab = i["turmas"][j]["sabado"]
                dom = i["turmas"][j]["domingo"]
                turnoTurma = [seg, ter, qua, qui, sex, sab, dom]
                turmas.append(Turma(turnoTurma, materias))
            cursos.append(Curso(i["name"], turno, turmas))
        config = Config(maxMat, tempAula, turnos, materias, professores, cursos)
        return config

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
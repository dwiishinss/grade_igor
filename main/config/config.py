import json
import math

def start_grade(cursos, maxMat):
    grade = []
    for i in range(len(cursos)):
        curso = []
        for j in range(len(cursos[i].turmas)):
            turma = []
            for k in range(len(cursos[i].turmas[j].turnos)):
                aux = {}
                for l in range(len(cursos[i].turmas[j].turnos[k])):
                    aux[cursos[i].turmas[j].turnos[k][l]] = []
                turma.append(aux)
            curso.append(turma)
        grade.append(curso)
    for i in range(len(grade)):
        for j in range(len(grade[i])):
            materias = cursos[i].turmas[j].materias
            k = 0
            while(k < len(materias)):
                if materias[k].aula > maxMat[i]:
                    materia = Materia(materias[k].name, materias[k].professor, math.floor(materias[k].aula/2))
                    materias[k].aula = math.ceil(materias[k].aula/2)
                    materias.append(materia)
                else:
                    k+=1
            for k in range(len(materias)):
                turno = 0
                while(len(grade[i][j][turno]) == 0 and turno < len(grade[i][j])):
                    turno+=1
                if turno == len(grade[i][j]):
                    print("error")
                else:
                    grade[i][j][turno][list(grade[i][j][turno].keys())[0]].append(materias[k])
    return grade

def readJson(arquive_name, save):
    with open(arquive_name, "r") as arquive:
        data = json.load(arquive)
        maxMat = data[save]["advanced"][0]
        tempAula = data[save]["advanced"][1]
        turnos = []
        for i in data[save]["turnos"]:
            name = i["name"]
            inicio = i["iniciohora"] * 60 + i["iniciomin"]
            fim = i["fimhora"] * 60 + i["fimmin"]
            aulas = []
            for j in range(len(i["aulas horas"])):
                aulas.append(i["aulas horas"][j] * 60 + i["aulas minutos"][j])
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
        grade = start_grade(cursos, maxMat)
        config = Config(maxMat, tempAula, turnos, materias, professores, cursos, grade)
        return config

class Config:
    def __init__(self, maxMat, tempAula, turnos, materias, professores, cursos, grade):
        self.maxMat = maxMat
        self.tempAula = tempAula
        self.turnos = turnos
        self.materias = materias
        self.professores = professores
        self.cursos = cursos
        self.grade = grade
    def finish_grade(self, grade):
        newgrade = []
        for i in range(len(self.cursos)):
            curso = []
            for j in range(len(self.cursos[i].turmas)):
                turma = []
                for k in range(len(self.cursos[i].turmas[j].turnos)):
                    aux = {}
                    for l in range(len(self.cursos[i].turmas[j].turnos[k])):
                        key = self.cursos[i].turmas[j].turnos[k][l]
                        aux[key] = []
                        aulas = 0
                        for m in grade[i][j][k][key]:
                            aulas += m.aula
                            aux[key].append(m)
                        for m in self.turnos:
                            if m.name == key:
                                aulasAdd = len(m.aulas)-aulas
                                for count in range(aulasAdd):
                                    aux[key].append(Materia('null', -1, 1))
                    turma.append(aux)
                curso.append(turma)
            newgrade.append(curso)
        self.grade = newgrade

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
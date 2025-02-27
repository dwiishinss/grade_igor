import config as cf
import math

class Individuo:
    def __init__(self, config):
        self.fit = 0
        self.grade = []
        for i in range(len(config.cursos)):
            curso = []
            for j in range(len(config.cursos[i].turmas)):
                turma = []
                for k in range(len(config.cursos[i].turmas[j].turnos)):
                    aux = {}
                    for l in range(len(config.cursos[i].turmas[j].turnos[k])):
                        aux[config.cursos[i].turmas[j].turnos[k][l]] = []
                    turma.append(aux)
                curso.append(turma)
            self.grade.append(curso)
        for i in range(len(self.grade)):
            for j in range(len(self.grade[i])):
                materias = config.cursos[i].turmas[j].materias
                k = 0
                while(k < len(materias)):
                    if materias[k].aula > config.maxMat:
                        materia = cf.Materia(materias[k].name, materias[k].professor, math.floor(materias[k].aula/2))
                        materias[k].aula = math.ceil(materias[k].aula/2)
                        materias.append(materia)
                    else:
                        k+=1
                for k in range(len(materias)):
                    turno = 0
                    while(len(self.grade[i][j][turno]) == 0 and turno<len(self.grade[i][j])):
                        turno+=1
                    if turno == len(self.grade[i][j]):
                        print("error")
                    else:
                        self.grade[i][j][turno][list(self.grade[i][j][turno].keys())[0]].append(materias[k])
                        
class Gen:
    def __init__(self, config, individuos, gens):
        self.individuos = []
        self.config = config
        self.lenIndividuos = individuos
        for i in range(individuos):
            individuo = Individuo(config)
            self.individuos.append(individuo)
    def calcula_fit(self):
        for ind in range(self.lenIndividuos):
            individuo = self.individuos[ind]
            fit = 0
            fitNumAulas=0
            for i in range(len(self.config.cursos)):
                for j in range(len(self.config.cursos[i].turmas)):
                    for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                        for n in individuo.grade[i][j][k]:
                            aulas = 0
                            for v in individuo.grade[i][j][k][n]:
                                aulas+=v.aula
                            for v in self.config.turnos:
                                if v.name == n:
                                    if aulas-len(v.aulas)>0:
                                        fitNumAulas+=aulas-len(v.aulas)
            fit-=fitNumAulas
            self.individuos[ind].fit = fit
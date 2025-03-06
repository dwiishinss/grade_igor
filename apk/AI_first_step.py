import config as cf
import math
import random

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
    def __init__(self, config, individuos, gens, relation):
        self.individuos = []
        self.config = config
        self.lenIndividuos = individuos
        self.gens = gens
        self.relation = relation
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
    
    
    def order(self):
        individuosAux = []
        count = len(self.individuos)
        for i in range(count):
            maxFit = 0
            for j in range(len(self.individuos)):
                if self.individuos[maxFit].fit < self.individuos[j].fit:
                    maxFit = j
            individuosAux.append(self.individuos[maxFit])
            self.individuos.pop(maxFit)
        self.individuos = individuosAux
    
    
    def select_father(self):
        fathers = []
        numFathers = int(len(self.individuos)*self.relation)
        for i in range(numFathers):
            fathers.append(self.individuos[i])
        return fathers


    def new_gen(self, fathers):
        newGen = []
        numFathers = int(self.lenIndividuos*self.relation)
        numChild = self.lenIndividuos-numFathers
        numChild /= numFathers
        numChild = math.ceil(numChild)
        for i in range(numFathers):
            newGen.append(fathers[i])
            
        for i in range(numFathers):
            for j in range(numChild):
                if len(newGen) >= self.lenIndividuos:
                    break
                else:
                    child = self.copy_father(fathers[i])
                    mutate = random.randint(0, 100)
                    curso = random.randint(0,len(self.config.cursos)-1)
                    turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                    turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                    while len(child.grade[curso][turma][turno1]) == 0:
                        turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                    turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                    while len(child.grade[curso][turma][turno2]) == 0:
                        turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                    time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                    time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                    while len(child.grade[curso][turma][turno1][time1]) == 0:
                        turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                    while(turno1 == turno2 and time1 == time2):
                        turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno2]) == 0:
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                    materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                    child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                    child.grade[curso][turma][turno1][time1].pop(materia)
                    if mutate >= 95:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno2]) == 0:
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        while len(child.grade[curso][turma][turno1][time1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno1]) == 0:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        while(turno1 == turno2 and time1 == time2):
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno2]) == 0:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                        child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                        child.grade[curso][turma][turno1][time1].pop(materia)
                    if mutate >= 90:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno2]) == 0:
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        while len(child.grade[curso][turma][turno1][time1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno1]) == 0:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        while(turno1 == turno2 and time1 == time2):
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno2]) == 0:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                        child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                        child.grade[curso][turma][turno1][time1].pop(materia)
                    if mutate >= 85:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno2]) == 0:
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        while len(child.grade[curso][turma][turno1][time1]) == 0:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno1]) == 0:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        while(turno1 == turno2 and time1 == time2):
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno2]) == 0:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                        child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                        child.grade[curso][turma][turno1][time1].pop(materia)
                    newGen.append(child)
        self.individuos = newGen


    def copy_father(self, father):
        child = Individuo(self.config)
        for i in range(len(self.config.cursos)):
            for j in range(len(self.config.cursos[i].turmas)):
                for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                    for n in father.grade[i][j][k]:
                        aux = []
                        for v in father.grade[i][j][k][n]:
                            aux.append(v)
                        child.grade[i][j][k][n] = aux
        return child
    

    def train(self):
        ev = 1
        self.calcula_fit()
        self.order()
        for i in range(self.gens):
            fathers = self.select_father()
            self.new_gen(fathers)
            self.calcula_fit()
            self.order()
            
            if i >= self.gens*(ev/10):
                bar = ''.join(["|"]*ev)
                line = ''.join(["-"]*(10-ev))
                print(f"{bar}{line}{ev*10}%")
                print(self.individuos[0].fit)
                ev+=1
        bar = ''.join(["|"]*10)
        print(f"{bar}100%")
        print(self.individuos[0].fit)
import math
import random

class Individuo:
    def __init__(self, config):
        self.fit = 0
        self.grade = []
        self.error_dias = [[]]*7
        for i in range(len(config.grade)):
            curso = []
            for j in range(len(config.grade[i])):
                turma = []
                for k in range(len(config.grade[i][j])):
                    aux = {}
                    for l in config.grade[i][j][k]:
                        aux[l] = []
                        for m in config.grade[i][j][k][l]:
                            aux[l].append(m)       
                    turma.append(aux)
                curso.append(turma)
            self.grade.append(curso)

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

    def calcula_fit(self, gen):
        for ind in range(self.lenIndividuos):
            individuo = self.individuos[ind]
            fit = 0
            fitConflitoProfs=0
            
            professores = []
            for i in range(len(self.config.professores)):
                dias = []
                for day in range(7):
                    turnos = {}
                    for turn in self.config.turnos:
                        turnos[turn.name] = [0]*len(turn.aulas)   
                    dias.append(turnos)
                professores.append(dias)
            for i in range(len(self.config.cursos)):
                for j in range(len(self.config.cursos[i].turmas)):
                    for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                        for n in individuo.grade[i][j][k]:
                            inicio = 0
                            for z in individuo.grade[i][j][k][n]:
                                for cont in range(z.aula):
                                    if z.professor != -1:
                                        professores[z.professor][k][n][inicio] += 1
                                    # if ind == 0 and gen == self.gens-1:
                                    #     # if z.professor == "69":
                                    #     print(f'{z.professor} {k} {n} {inicio}')
                                    inicio+=1
            for i in range(len(professores)):
                for j in range(len(professores[i])):
                    for k in self.config.turnos:
                        for l in range(len(professores[i][j][k.name])):
                            if professores[i][j][k.name][l] > 1:
                                if k.name not in individuo.error_dias[j]:
                                    individuo.error_dias[j].append(k.name)
                                if ind == 0 and gen == self.gens-1:
                                    print(f'{i} {self.config.professores[i].name} {j} {k.name} {l}')
                                fitConflitoProfs+=professores[i][j][k.name][l]-1
            

            fit-=fitConflitoProfs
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
                    # turno = random.randint(0,6)
                    # while len(fathers[i].error_dias[turno]) == 0:
                    #     turno = random.randint(0,6)
                    # time = random.choice(fathers[i].error_dias[turno])
                    # curso = random.randint(0,len(self.config.cursos)-1)
                    # turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                    # while len(child.grade[curso][turma][turno]) == 0:
                    #     turno = random.randint(0,6)
                    #     while len(fathers[i].error_dias[turno]) == 0:
                    #         turno = random.randint(0,6)
                    #     time = random.choice(fathers[i].error_dias[turno])
                    #     curso = random.randint(0,len(self.config.cursos)-1)
                    #     turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                    # while time not in list(child.grade[curso][turma][turno].keys()) or len(child.grade[curso][turma][turno][time]) == 0:
                    #     turno = random.randint(0,6)
                    #     while len(fathers[i].error_dias[turno]) == 0:
                    #         turno = random.randint(0,6)
                    #     time = random.choice(fathers[i].error_dias[turno])
                    #     curso = random.randint(0,len(self.config.cursos)-1)
                    #     turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                    #     while len(child.grade[curso][turma][turno]) == 0 or time not in list(child.grade[curso][turma][turno].keys()):
                    #         turno = random.randint(0,6)
                    #         while len(fathers[i].error_dias[turno]) == 0:
                    #             turno = random.randint(0,6)
                    #         time = random.choice(fathers[i].error_dias[turno])
                    #         curso = random.randint(0,len(self.config.cursos)-1)
                    #         turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                    # materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                    # materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                    # while materia1 == materia2:
                    #     materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                    # aux = child.grade[curso][turma][turno][time][materia1]
                    # child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                    # child.grade[curso][turma][turno][time][materia2] = aux
                        
                    
                    
                    
                    
                    
                    
                    curso = random.randint(0,len(self.config.cursos)-1)
                    turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                    turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                    while len(child.grade[curso][turma][turno]) == 0:
                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                    time = random.choice(list(child.grade[curso][turma][turno].keys()))
                    while len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno]) == 0:
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                    materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                    materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                    while materia1 == materia2:
                        materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                    aux = child.grade[curso][turma][turno][time][materia1]
                    child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                    child.grade[curso][turma][turno][time][materia2] = aux
                    if mutate>=65:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno]) == 0:
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                        while len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno]) == 0:
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time = random.choice(list(child.grade[curso][turma][turno].keys()))
                        materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        while materia1 == materia2:
                            materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        aux = child.grade[curso][turma][turno][time][materia1]
                        child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                        child.grade[curso][turma][turno][time][materia2] = aux
                    
                    if mutate>=55:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno]) == 0:
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                        while len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno]) == 0:
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time = random.choice(list(child.grade[curso][turma][turno].keys()))
                        materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        while materia1 == materia2:
                            materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        aux = child.grade[curso][turma][turno][time][materia1]
                        child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                        child.grade[curso][turma][turno][time][materia2] = aux
                    
                    if mutate>=45:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno]) == 0:
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                        while len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno]) == 0:
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            time = random.choice(list(child.grade[curso][turma][turno].keys()))
                        materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        while materia1 == materia2:
                            materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                        aux = child.grade[curso][turma][turno][time][materia1]
                        child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                        child.grade[curso][turma][turno][time][materia2] = aux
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
        self.calcula_fit(0)
        self.order()
        for i in range(self.gens):
            fathers = self.select_father()
            self.new_gen(fathers)
            self.calcula_fit(i)
            if(i != self.gens-1):
                self.order()
            if self.individuos[0].fit == 0:
                break
            if i >= self.gens*(ev/20):
                bar = ''.join(["|"]*ev)
                line = ''.join(["-"]*(20-ev))
                print(f"Step 2: {bar}{line}{ev*5}%")
                print(self.individuos[0].fit)
                ev+=1
                # a = input()
        bar = ''.join(["|"]*20)
        print(f"Step 2: {bar}100%")
        best = self.individuos[0]
        print(best.fit)
        # for i in range(len(best.grade)):
        #     print(f'curso {i}:')
        #     for j in range(len(best.grade[i])):
        #         print(f'turma {j}:')
        #         for k in range(len(best.grade[i][j])):
        #             print(f'dia {k}:')
        #             for n in best.grade[i][j][k]:
        #                 for v in self.config.turnos:
        #                     if v.name == n:
        #                         print(f'aulas max: {len(v.aulas)}')
        #                 aulas = 0
        #                 for v in best.grade[i][j][k][n]:
        #                     print(f'{v.name}:{v.aula}', end=' ')
        #                 print()
        # print(best.fit)
        # print(best.errors_turma)

        return best
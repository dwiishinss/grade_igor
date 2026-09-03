import math
import random

class Individuo:
    def __init__(self, config):
        self.fit = 0
        self.grade = []
        self.errors_turma = []
        self.errors_curso = []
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
            
            
    def calcula_fit(self):
        for ind in range(self.lenIndividuos):
            individuo = self.individuos[ind]
            fit = 0
            cursos = []
            turmas = []
            aulas=0
            professores=[]
            aulasProfessores=[]
            fitNumAulas=0
            fitReplicaAulas=0
            fitMultiProfs=0
            fitPeriods=0
            fitAlmoco=0
            fitNoite=0
            fitProfessores=0
            for i in range(len(self.config.cursos)):
                for j in range(len(self.config.cursos[i].turmas)):
                    for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                        for n in individuo.grade[i][j][k]:
                            vals = []
                            aulas = 0
                            for v in individuo.grade[i][j][k][n]:
                                if v.name not in vals:
                                    vals.append(v.name)
                                else:
                                    fitReplicaAulas+=1 #garante que não haverão pedaços de aula replicado durante o periodo
                                aulas+=v.aula
                            for v in self.config.turnos:
                                if v.name == n:
                                    if aulas-len(v.aulas)>0:
                                        fitNumAulas+=aulas-len(v.aulas) #garante que o número total de aulas não ultrapassa o limite do periodo
                                        cursos.append(i)
                                        turmas.append(j)
            vals_prof={}
            vals_period={}
            vals_almo = {}
            tot_almo = 0
            vals_noite = [{}, {}, {}, {}, {}, {}, {}]
            tot_noite = 0
            for v in self.config.turnos:
                if v.name == 'Matutino' or v.name == 'Vespertino':
                    tot_almo+=len(v.aulas)
                if v.name == 'Matutino' or v.name == 'Noturno':
                    tot_noite+=len(v.aulas)
            for day in range(7):
                vals_period={}
                vals_almo={}
                for v in self.config.turnos:
                    vals_prof={}
                    professores=[]
                    aulasProfessores=[]
                    for i in range(len(self.config.cursos)):
                        for j in range(len(self.config.cursos[i].turmas)):
                            for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                                if day == k:
                                    for n in individuo.grade[i][j][k]:
                                        if n == v.name:
                                            for z in individuo.grade[i][j][k][n]:
                                                if z.professor not in professores:
                                                    professores.append(z.professor)
                                                    aulasProfessores.append(z.aula)
                                                else:
                                                    aulasProfessores[professores.index(z.professor)]+=z.aula
                                                if v.name == 'Matutino' or v.name == 'Vespertino':
                                                    vals_almo.setdefault(z.professor, 0)
                                                    vals_almo[z.professor]+=z.aula
                                                if v.name == 'Matutino':
                                                    vals_noite[day].setdefault(z.professor, 0)
                                                    vals_noite[day][z.professor]+=z.aula
                                                if v.name == 'Noturno':
                                                    vals_noite[(day+1)%7].setdefault(z.professor, 0)
                                                    vals_noite[(day+1)%7][z.professor]+=z.aula
                                                vals_prof.setdefault(z.professor, 0)
                                                vals_prof[z.professor]+=z.aula 
                                                vals_period.setdefault(z.professor, [])
                                                if v.name not in vals_period[z.professor]:
                                                    vals_period[z.professor].append(v.name) 
                    for l in range(0, len(professores)):
                        for m in self.config.professores[professores[l]].restriction:
                            if m == str(day):
                                for o in self.config.professores[professores[l]].restriction[m]:
                                    if o == v.name:
                                        if aulasProfessores[l] > len(v.aulas)-len(self.config.professores[professores[l]].restriction[m][o]):
                                            fitProfessores += (aulasProfessores[l] - (len(v.aulas)-len(self.config.professores[professores[l]].restriction[m][o])))
                    for z in vals_prof:
                        if vals_prof[z]-len(v.aulas)>0:
                            fitMultiProfs+=vals_prof[z]-len(v.aulas) #garante que o professor não aparecera mais vezes do que pode durante a semana
                        if z in vals_almo and vals_almo[z] > tot_almo-1:
                            fitAlmoco+=1 #garante que o numero de aulas total do professor seja suficiente para o  pediodo de almoço
                for z in vals_period:
                    if len(vals_period[z]) > 2:
                        fitPeriods+=1 #garante que o professor não ficará mais do que o número permitido de periodos na instituição
            for day in range(7):
                for z in vals_prof:
                    if z in vals_noite[day] and vals_noite[day][z] > tot_noite-3:
                        fitNoite+=1

            individuo.errors_turma = turmas
            individuo.errors_curso = cursos
            fit-=fitNumAulas
            fit-=fitReplicaAulas*2
            fit-=fitMultiProfs*2
            fit-=fitPeriods
            fit-=fitAlmoco*2
            fit-=fitNoite*2
            fit-=fitProfessores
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
                    counter = 0
                    try:
                        mutate = random.randint(0, 100)
                        curso = random.randint(0,len(self.config.cursos)-1)
                        while curso not in fathers[i].errors_curso and counter < 10000:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            counter += 1
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        while turma not in fathers[i].errors_turma and counter < 10000:
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            counter += 1
                        turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            counter += 1
                        turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            counter += 1
                        time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        while len(child.grade[curso][turma][turno1][time1]) == 0 and counter < 10000:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            counter += 1
                            while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                        while(turno1 == turno2 and time1 == time2) and counter < 10000:
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            counter += 1
                            while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                        materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                        child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                        child.grade[curso][turma][turno1][time1].pop(materia)
                        if mutate >= 65:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                            while len(child.grade[curso][turma][turno1][time1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                                while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                    turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    counter += 1
                                time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                            while(turno1 == turno2 and time1 == time2) and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                                while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                    turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    counter += 1
                                time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                            materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                            child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                            child.grade[curso][turma][turno1][time1].pop(materia)
                        if mutate >= 55:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                            while len(child.grade[curso][turma][turno1][time1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                                while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                    turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    counter += 1
                                time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                            while(turno1 == turno2 and time1 == time2) and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                                while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                    turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    counter += 1
                                time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                            materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                            child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                            child.grade[curso][turma][turno1][time1].pop(materia)
                        if mutate >= 45:
                            turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                            time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                            time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                            while len(child.grade[curso][turma][turno1][time1]) == 0 and counter < 10000:
                                turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                                while len(child.grade[curso][turma][turno1]) == 0 and counter < 10000:
                                    turno1 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    counter += 1
                                time1 = random.choice(list(child.grade[curso][turma][turno1].keys()))
                            while(turno1 == turno2 and time1 == time2) and counter < 10000:
                                turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                counter += 1
                                while len(child.grade[curso][turma][turno2]) == 0 and counter < 10000:
                                    turno2 = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    counter += 1
                                time2 = random.choice(list(child.grade[curso][turma][turno2].keys()))
                            materia = random.randint(0, len(child.grade[curso][turma][turno1][time1])-1)
                            child.grade[curso][turma][turno2][time2].append(child.grade[curso][turma][turno1][time1][materia])
                            child.grade[curso][turma][turno1][time1].pop(materia)
                    except:
                        a = 1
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
    

    def train(self, counter1, counter2):
        ev = 1
        self.calcula_fit()
        self.order()
        for i in range(self.gens):
            fathers = self.select_father()
            self.new_gen(fathers)
            self.calcula_fit()
            self.order()
            if self.individuos[0].fit == 0:
                break
            if i >= self.gens*(ev/20):
                bar = ''.join(["|"]*ev)
                line = ''.join(["-"]*(20-ev))
                print(f"Step {counter1}.{counter2}: {bar}{line}{ev*5}%")
                print(self.individuos[0].fit)
                ev+=1
                # a = input()
        bar = ''.join(["|"]*20)
        print(f"Step {counter1}.{counter2}: {bar}100%")
        best = self.individuos[0]
        # print(best.fit)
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
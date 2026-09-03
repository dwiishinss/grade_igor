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

    def calcula_fit(self):
        for ind in range(self.lenIndividuos):
            individuo = self.individuos[ind]
            fit = 0
            fitConflitoProfs=0
            fitAlmoco=0
            # fitNoite=0
            fitRestrictionProfs=0
            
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
                                        if len(self.config.professores[z.professor].restriction) > 0:
                                            if str(k) in self.config.professores[z.professor].restriction and len(self.config.professores[z.professor].restriction[str(k)]) > 0:
                                                if n in self.config.professores[z.professor].restriction[str(k)] and len(self.config.professores[z.professor].restriction[str(k)][n]) > 0:
                                                    if inicio in self.config.professores[z.professor].restriction[str(k)][n]:
                                                        fitRestrictionProfs+=1
                                                        individuo.error_dias[k].append(n)
                                    inicio+=1
            for i in range(len(professores)):
                for j in range(len(professores[i])):
                    for k in self.config.turnos:
                        for l in range(len(professores[i][j][k.name])):
                            if professores[i][j][k.name][l] > 1:
                                if k.name not in individuo.error_dias[j]:
                                    individuo.error_dias[j].append(k.name)
                                fitConflitoProfs+=professores[i][j][k.name][l]-1
            # initial_day = []
            # initial_day.append([])
            # initial_day.append([])
            # initial_day.append([])
            # normal_day = []
            # tot_night = 0
            for day in range(7):
                prof = ""
                for v in self.config.turnos:
                    # if v.name == 'Noturno':
                        # normal_day = []
                        # normal_day.append([])
                        # normal_day.append([])
                        # normal_day.append([])
                        # tot_night = 0
                    for i in range(len(self.config.cursos)):
                        for j in range(len(self.config.cursos[i].turmas)):
                            for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                                if day == k:
                                    for n in individuo.grade[i][j][k]:
                                        # tot_night = 0
                                        if n == v.name:
                                            for z in range(len(individuo.grade[i][j][k][n])):
                                                if v.name == 'Matutino':
                                                    # if day == 0:
                                                    #     tot_night+=individuo.grade[i][j][k][n][z].aula
                                                    #     for dias in range(tot_night-individuo.grade[i][j][k][n][z].aula, min(tot_night, 3)):
                                                    #         initial_day[dias].append(individuo.grade[i][j][k][n][z].professor)
                                                    # else:
                                                    #     tot_night+=individuo.grade[i][j][k][n][z].aula
                                                    #     if "-1" != individuo.grade[i][j][k][n][z].professor:
                                                    #         for dias in range(tot_night-individuo.grade[i][j][k][n][z].aula, min(tot_night, 3)):
                                                    #             for day_count in range(dias, 3):
                                                    #                 if normal_day[day_count].count(individuo.grade[i][j][k][n][z].professor) > 0:
                                                    #                     fitNoite += normal_day[day_count].count(individuo.grade[i][j][k][n][z].professor)
                                                    #                     individuo.error_dias[k].append(n)
                                                    if z == len(individuo.grade[i][j][k][n])-1:
                                                        if individuo.grade[i][j][k][n][z].name == 'null':
                                                            prof = ""
                                                        else:
                                                            prof = individuo.grade[i][j][k][n][z].professor
                                                if v.name == 'Vespertino':
                                                    if z == 0:
                                                        if prof != "":
                                                            if prof == individuo.grade[i][j][k][n][z].professor:
                                                                fitAlmoco+=1
                                                # if v.name == 'Noturno':
                                                #     if day == 6:
                                                #         tot_night+=individuo.grade[i][j][k][n][z].aula
                                                #         if "-1" != individuo.grade[i][j][k][n][z].professor:
                                                #             for dias in range(min(individuo.grade[i][j][k][n][z].aula, tot_night-1)):
                                                #                 for day_count in range(dias, 3):
                                                #                     if initial_day[day_count].count(individuo.grade[i][j][k][n][z].professor) > 0:
                                                #                         fitNoite += initial_day[day_count].count(individuo.grade[i][j][k][n][z].professor)
                                                #                         individuo.error_dias[k].append(n)
                                                #     else:
                                                #         tot_night+=individuo.grade[i][j][k][n][z].aula
                                                #         if(tot_night>=2):
                                                #             for dias in range(min(individuo.grade[i][j][k][n][z].aula, tot_night-1)):
                                                #                 normal_day[tot_night-2-min(individuo.grade[i][j][k][n][z].aula, tot_night-1)+1+dias].append(individuo.grade[i][j][k][n][z].professor)




            fit-=fitConflitoProfs*2
            fit-=fitAlmoco
            fit-=fitRestrictionProfs
            # fit-=fitNoite
            self.individuos[ind].fit = fit

    def show_fit(self):
        individuo = self.individuos[0]
        fit = 0
        fitConflitoProfs=0
        fitAlmoco=0
        # fitNoite=0
        fitRestrictionProfs=0
        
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
                                    if len(self.config.professores[z.professor].restriction) > 0:
                                        if str(k) in self.config.professores[z.professor].restriction and len(self.config.professores[z.professor].restriction[str(k)]) > 0:
                                            if n in self.config.professores[z.professor].restriction[str(k)] and len(self.config.professores[z.professor].restriction[str(k)][n]) > 0:
                                                if inicio in self.config.professores[z.professor].restriction[str(k)][n]:
                                                    fitRestrictionProfs+=1
                                                    individuo.error_dias[k].append(n)
                                inicio+=1
        for i in range(len(professores)):
            for j in range(len(professores[i])):
                for k in self.config.turnos:
                    for l in range(len(professores[i][j][k.name])):
                        if professores[i][j][k.name][l] > 1:
                            if k.name not in individuo.error_dias[j]:
                                individuo.error_dias[j].append(k.name)
                            fitConflitoProfs+=professores[i][j][k.name][l]-1
        # initial_day = []
        # initial_day.append([])
        # initial_day.append([])
        # initial_day.append([])
        # normal_day = []
        # tot_night = 0
        for day in range(7):
            prof = ""
            for v in self.config.turnos:
                # if v.name == 'Noturno':
                    # normal_day = []
                    # normal_day.append([])
                    # normal_day.append([])
                    # normal_day.append([])
                    # tot_night = 0
                for i in range(len(self.config.cursos)):
                    for j in range(len(self.config.cursos[i].turmas)):
                        for k in range(len(self.config.cursos[i].turmas[j].turnos)):
                            if day == k:
                                for n in individuo.grade[i][j][k]:
                                    # initial_day = []
                                    # initial_day.append([])
                                    # initial_day.append([])
                                    # initial_day.append([])
                                    # tot_night = 0
                                    if n == v.name:
                                        for z in range(len(individuo.grade[i][j][k][n])):
                                            if v.name == 'Matutino':
                                                # if day == 0:
                                                #     tot_night+=individuo.grade[i][j][k][n][z].aula
                                                #     for dias in range(tot_night-individuo.grade[i][j][k][n][z].aula, min(tot_night, 3)):
                                                #         initial_day[dias].append(individuo.grade[i][j][k][n][z].professor)
                                                # else:
                                                #     tot_night+=individuo.grade[i][j][k][n][z].aula
                                                #     if "-1" != individuo.grade[i][j][k][n][z].professor:
                                                #         for dias in range(tot_night-individuo.grade[i][j][k][n][z].aula, min(tot_night, 3)):
                                                #             for day_count in range(dias, 3):
                                                #                 if normal_day[day_count].count(individuo.grade[i][j][k][n][z].professor) > 0:
                                                #                     fitNoite += normal_day[day_count].count(individuo.grade[i][j][k][n][z].professor)
                                                if z == len(individuo.grade[i][j][k][n])-1:
                                                    if individuo.grade[i][j][k][n][z].name == 'null':
                                                        prof = ""
                                                    else:
                                                        prof = individuo.grade[i][j][k][n][z].professor
                                            if v.name == 'Vespertino':
                                                if z == 0:
                                                    if prof != "":
                                                        if prof == individuo.grade[i][j][k][n][z].professor:
                                                            fitAlmoco+=1
                                            # if v.name == 'Noturno':
                                            #     if day == 6:
                                            #         tot_night+=individuo.grade[i][j][k][n][z].aula
                                            #         if "-1" != individuo.grade[i][j][k][n][z].professor:
                                            #             for dias in range(min(individuo.grade[i][j][k][n][z].aula, tot_night-1)):
                                            #                 for day_count in range(dias, 3):
                                            #                     if initial_day[day_count].count(individuo.grade[i][j][k][n][z].professor) > 0:
                                            #                         fitNoite += initial_day[day_count].count(individuo.grade[i][j][k][n][z].professor)
                                            #     else:
                                            #         tot_night+=individuo.grade[i][j][k][n][z].aula
                                            #         if(tot_night>=2):
                                            #             for dias in range(min(individuo.grade[i][j][k][n][z].aula, tot_night-1)):
                                            #                 normal_day[tot_night-2-min(individuo.grade[i][j][k][n][z].aula, tot_night-1)+1+dias].append(individuo.grade[i][j][k][n][z].professor)

        print(fitConflitoProfs)
        print(fitAlmoco)
        print(fitRestrictionProfs)
        # print(fitNoite)
        fit-=fitConflitoProfs*2
        fit-=fitAlmoco
        fit-=fitRestrictionProfs
        # fit-=fitNoite*2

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
                counter = 0
                if len(newGen) >= self.lenIndividuos:
                    break
                else:
                    child = self.copy_father(fathers[i])
                    mutate = random.randint(0, 100)
                    try:
                        curso = random.randint(0,len(self.config.cursos)-1)
                        turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                            counter+=1
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                        if len(child.grade[curso][turma][turno]) != 0:
                            time = random.choice(list(child.grade[curso][turma][turno].keys()))
                            while (len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]) and counter<250:
                                counter+=1
                                curso = random.randint(0,len(self.config.cursos)-1)
                                turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                    counter+=1
                                    turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                if len(child.grade[curso][turma][turno]) != 0:
                                    time = random.choice(list(child.grade[curso][turma][turno].keys()))
                            materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                            materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                            while materia1 == materia2 and counter<250:
                                counter+=1
                                materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                            aux = child.grade[curso][turma][turno][time][materia1]
                            if counter < 250:
                                child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                                child.grade[curso][turma][turno][time][materia2] = aux
                        if mutate>=65:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                counter+=1
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            if len(child.grade[curso][turma][turno]) != 0:
                                time = random.choice(list(child.grade[curso][turma][turno].keys()))
                                while (len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]) and counter<250:
                                    counter+=1
                                    curso = random.randint(0,len(self.config.cursos)-1)
                                    turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                                    turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                        counter+=1
                                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    if len(child.grade[curso][turma][turno]) != 0:
                                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                                materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                while materia1 == materia2 and counter<250:
                                    counter+=1
                                    materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                aux = child.grade[curso][turma][turno][time][materia1]
                                if counter < 250:
                                    child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                                    child.grade[curso][turma][turno][time][materia2] = aux
                        
                        if mutate>=55:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                counter+=1
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            if(len(child.grade[curso][turma][turno]) != 0):
                                time = random.choice(list(child.grade[curso][turma][turno].keys()))
                                while (len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]) and counter<250:
                                    counter+=1
                                    curso = random.randint(0,len(self.config.cursos)-1)
                                    turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                                    turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                        counter+=1
                                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    if len(child.grade[curso][turma][turno]) != 0:
                                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                                materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                while materia1 == materia2 and counter<250:
                                    counter+=1
                                    materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                aux = child.grade[curso][turma][turno][time][materia1]
                                if counter < 250:
                                    child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                                    child.grade[curso][turma][turno][time][materia2] = aux
                        
                        if mutate>=45:
                            curso = random.randint(0,len(self.config.cursos)-1)
                            turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                            turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                counter+=1
                                turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                            if len(child.grade[curso][turma][turno]) != 0:
                                time = random.choice(list(child.grade[curso][turma][turno].keys()))
                                while (len(child.grade[curso][turma][turno][time]) == 0 or time not in fathers[i].error_dias[turno]) and counter<250:
                                    counter+=1
                                    curso = random.randint(0,len(self.config.cursos)-1)
                                    turma = random.randint(0,len(self.config.cursos[curso].turmas)-1)
                                    turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    while len(child.grade[curso][turma][turno]) == 0 and counter<250:
                                        counter+=1
                                        turno = random.randint(0,len(self.config.cursos[curso].turmas[turma].turnos)-1)
                                    if len(child.grade[curso][turma][turno]) != 0:
                                        time = random.choice(list(child.grade[curso][turma][turno].keys()))
                                materia1 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                while materia1 == materia2 and counter<250:
                                    counter+=1
                                    materia2 = random.randint(0, len(child.grade[curso][turma][turno][time])-1)
                                aux = child.grade[curso][turma][turno][time][materia1]
                                if counter < 250:
                                    child.grade[curso][turma][turno][time][materia1] = child.grade[curso][turma][turno][time][materia2]
                                    child.grade[curso][turma][turno][time][materia2] = aux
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
            if(i != self.gens-1):
                self.order()
            if self.individuos[0].fit == 0:
                break
            if i >= self.gens*(ev/20):
                bar = ''.join(["|"]*ev)
                line = ''.join(["-"]*(20-ev))
                print(f"Step {counter1}.{counter2}: {bar}{line}{ev*5}%")
                print(self.individuos[0].fit)
                # print("Erros:")
                # self.show_fit()
                ev+=1
                # a = input()
        bar = ''.join(["|"]*20)
        print(f"Step {counter1}: {bar}100%")
        best = self.individuos[0]
        print(best.fit)
        for i in range(len(best.grade)):
            print(f'curso {i}:')
            for j in range(len(best.grade[i])):
                print(f'turma {j}:')
                for k in range(len(best.grade[i][j])):
                    print(f'dia {k}:')
                    for n in best.grade[i][j][k]:
                        for v in self.config.turnos:
                            if v.name == n:
                                print(f'aulas max: {len(v.aulas)}')
                        aulas = 0
                        for v in best.grade[i][j][k][n]:
                            print(f'{v.name}:{v.aula}', end=' ')
                        print()
        print(best.fit)
        # print(best.errors_turma)

        return best
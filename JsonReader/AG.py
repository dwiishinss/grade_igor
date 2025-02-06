import JsonReader as JR
import random

class AG:
    def __init__(self, grade, curso):
        self.dias = 0
        for i in range(7):
            if(len(grade.cursos[curso].restriction[0].days[i]) > 0):
                self.dias+=1
        self.horarios = len(grade.cursos[curso].restriction[0].days[0])*self.dias
        self.horariosDia = len(grade.cursos[curso].restriction[0].days[0])
        self.turmas = len(grade.cursos[curso].restriction) - 1 
        self.grade = [[]]*(self.turmas)
        self.materias = [[]]*(self.turmas)
        self.fit = [0]*6
        self.curso = curso
        self.correcao = []

        for i in range(self.turmas):
            materiaAux = []
            for j in grade.cursos[curso].restriction[i+1].materias:
                self.materias[i].append(j)
                for k in range(j.classes):
                    materiaAux.append(j)
            self.grade[i] = [0]*(self.horarios)
            j = 0
            while(len(materiaAux) != 0 and j < self.horarios):
                aux = random.randint(0,len(materiaAux)-1)
                self.grade[i][j] = materiaAux[aux]
                materiaAux.pop(aux)
                j+=1
            while(j < self.horarios):
                self.grade[i][j] = JR.materia(' ', ' ', 0)
                j+=1

    def calcula_fit(self, grade):
        self.fit[0] = 0
        self.fit[1] = 0
        self.fit[2] = 0
        self.fit[3] = 0
        testeRestricaoHorario = 0
        for i in range(self.turmas):
            for j in range(self.dias):
                for k in range(self.horariosDia):
                    if ("%d" % (k+1)) in grade.cursos[self.curso].restriction[i+1].days[j]:
                        testeRestricaoHorario = testeRestricaoHorario
                    else:
                        if self.grade[i][j*self.horariosDia+k].name != ' ':
                            testeRestricaoHorario+=1
        testeConflitoProfessor = 0
        for k in range(len(grade.teachers)):
            for j in range(self.horarios):
                count = 0
                for i in range(self.turmas):
                    if self.grade[i][j].teacher!=' ':
                        if int(self.grade[i][j].teacher)-1 == k:
                            count+=1
                if count > 1:
                    testeConflitoProfessor+=(count-1)
        testeRepeticaoMaterias = 0
        for i in range(self.turmas):
            for k in grade.cursos[self.curso].restriction[i+1].materias:
                for j in range(self.dias):
                    count = 0
                    for l in range(self.horariosDia):
                        if k.name == self.grade[i][j*self.horariosDia+l].name:
                            if count >= 0:
                                count+=1
                        else:
                            if count > 0:
                                count*=-1
                    if count < 0:
                        count*= -1
                    if count != 0:
                        if k.classes > 3:
                            if k.classes%2 == 0:
                                if count < int(k.classes/2):
                                    testeRepeticaoMaterias+=int(k.classes/2)-count
                                    self.correcao.append([i,j])
                                elif count > int(k.classes/2):
                                    testeRepeticaoMaterias+=count-int(k.classes/2)
                                    self.correcao.append([i,j])
                            else:
                                if count < int(k.classes/2):
                                    testeRepeticaoMaterias+=int(k.classes/2)-count
                                    self.correcao.append([i,j])
                                elif count > int(k.classes/2)+1:
                                    testeRepeticaoMaterias+=count-(int(k.classes/2)+1)
                                    self.correcao.append([i,j])
                        else:
                            if count <= int(k.classes):
                                testeRepeticaoMaterias+=int(k.classes)-count
                                self.correcao.append([i,j])
                            else:
                                testeRepeticaoMaterias+=count-int(k.classes)
                                self.correcao.append([i,j])
        testeQuantMaterias = 0
        for i in range(self.turmas):
            for k in grade.cursos[self.curso].restriction[i+1].materias:
                for j in range(self.dias):
                    count = 0
                    for l in range(self.horariosDia):
                        if k.name == self.grade[i][j*self.horariosDia+l].name:
                            count+=1
                    if count != 0:
                        erro = 0
                        if k.classes > 3:
                            if k.classes%2 == 0:
                                if count <= int(k.classes/2):
                                    erro+=int(k.classes/2)-count
                                    self.correcao.append([i,j])
                                else:
                                    erro+=count-int(k.classes/2)
                                    self.correcao.append([i,j])
                            else:
                                if count <= int(k.classes/2):
                                    erro+=int(k.classes/2)-count
                                    self.correcao.append([i,j])
                                else:
                                    erro+=count-(int(k.classes/2)+1)
                                    self.correcao.append([i,j])
                        else:
                            if count <= int(k.classes):
                                erro+=int(k.classes)-count
                                self.correcao.append([i,j])
                            else:
                                erro+=count-int(k.classes)
                                self.correcao.append([i,j])
                        testeQuantMaterias+=pow(erro, 1.5)

        self.fit[0] -= testeRestricaoHorario
        self.fit[0] -= testeQuantMaterias*0.25
        self.fit[0] -= testeConflitoProfessor*0.5
        #self.fit[0] -= testeRepeticaoMaterias*0.1
        self.fit[1] -= testeRestricaoHorario
        self.fit[3] -= testeQuantMaterias*0.25
        self.fit[2] -= testeConflitoProfessor*0.5
        #self.fit[3] -= testeRepeticaoMaterias*0.1


def initialize_gen(gen_size, grade, curso):
    gen = []
    for i in range(gen_size):
        gradeaux = AG(grade, curso)
        gen.append(gradeaux)
    return gen

def calcula_fit(geracao, grade):
    melhor = -999999
    melhor1 = -999999
    melhor2 = -999999
    melhor3 = -999999
    for i in range(len(geracao)):
        geracao[i].calcula_fit(grade)
        if geracao[i].fit[0] > melhor:
            melhor = geracao[i].fit[0]
            melhor1 = geracao[i].fit[1]
            melhor2 = geracao[i].fit[2]
            melhor3 = geracao[i].fit[3]
    return geracao, melhor, melhor1, melhor2, melhor3

def order(geracao, fitatual):
    orderGen = []
    for i in range(len(geracao)):
        melhor = 0
        for j in range(len(geracao)):
            if geracao[j].fit[fitatual] > geracao[melhor].fit[fitatual]:
                melhor = j
        orderGen.append(geracao[melhor])
        geracao.remove(geracao[melhor])
    return orderGen

def selectFather(geracao):
    father = []
    size = len(geracao)
    geracao = order(geracao, 0)
    size = len(geracao)-10
    for i in range(10):
        father.append(geracao[0])
        geracao.remove(geracao[0])
    geracao = order(geracao, 1)
    size -= 5
    for i in range(5):
        father.append(geracao[0])
        geracao.remove(geracao[0])
    geracao = order(geracao, 2)
    size -= 5
    for i in range(5):
        father.append(geracao[0])
        geracao.remove(geracao[0])
    geracao = order(geracao, 3)
    size -= 5
    for i in range(5):
        father.append(geracao[0])
        geracao.remove(geracao[0])
    return father

def gen_child(father, grade, curso):
    child = []
    child1 = AG(grade, curso)
    child2 = AG(grade, curso)
    child3 = AG(grade, curso)
    child4 = AG(grade, curso)
    for i in range(father.turmas):
        for j in range(father.horarios):
            child1.grade[i][j] = father.grade[i][j]
            child2.grade[i][j] = father.grade[i][j]
            child3.grade[i][j] = father.grade[i][j]
            child4.grade[i][j] = father.grade[i][j]
    child1.fit[1] = father.fit[1]
    child1.fit[2] = father.fit[2]
    child1.fit[3] = father.fit[3]
    child2.fit[1] = father.fit[1]
    child2.fit[2] = father.fit[2]
    child2.fit[3] = father.fit[3]
    child3.fit[1] = father.fit[1]
    child3.fit[2] = father.fit[2]
    child3.fit[3] = father.fit[3]
    child4.fit[1] = father.fit[1]
    child4.fit[2] = father.fit[2]
    child4.fit[3] = father.fit[3]
    child.append(child1)
    child.append(child2)
    child.append(child3)
    child.append(child4)
    return child


def breed(fathers, grade, curso):
    newGen = []
    for i in range(25):
        aux = gen_child(fathers[i], grade, curso)
        for j in range(4):
            newGen.append(aux[j])

    return newGen

def mutate(geracao):
    for i in range(25, len(geracao)):
        # if geracao[i].fit[1] == 0 and geracao[i].fit[2] == 0 and len(geracao[i].correcao) != 0:
        #     rand = random.randint(0,1000)
        #     xy = geracao[i].correcao[random.randint(0,len(geracao[i].correcao)-1)]
        #     x = xy[0]
        #     y = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #     y1 = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #     while y1 == y:
        #         y1 = random.randint(0,geracao[i].horarios-1)
        #     aux = geracao[i].grade[x][y]
        #     geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        #     geracao[i].grade[x][y1] = aux
        #     if rand <= 100:
        #         xy = geracao[i].correcao[random.randint(0,len(geracao[i].correcao)-1)]
        #         x = xy[0]
        #         y = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         y1 = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         while y1 == y:
        #             y1 = random.randint(0,geracao[i].horarios-1)
        #         aux = geracao[i].grade[x][y]
        #         geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        #         geracao[i].grade[x][y1] = aux
        #     if rand <= 200:
        #         xy = geracao[i].correcao[random.randint(0,len(geracao[i].correcao)-1)]
        #         x = xy[0]
        #         y = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         y1 = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         while y1 == y:
        #             y1 = random.randint(0,geracao[i].horarios-1)
        #         aux = geracao[i].grade[x][y]
        #         geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        #         geracao[i].grade[x][y1] = aux
        #     if rand <= 300:
        #         xy = geracao[i].correcao[random.randint(0,len(geracao[i].correcao)-1)]
        #         x = xy[0]
        #         y = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         y1 = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         while y1 == y:
        #             y1 = random.randint(0,geracao[i].horarios-1)
        #         aux = geracao[i].grade[x][y]
        #         geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        #         geracao[i].grade[x][y1] = aux
        #     if rand <= 400:
        #         xy = geracao[i].correcao[random.randint(0,len(geracao[i].correcao)-1)]
        #         x = xy[0]
        #         y = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         y1 = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         while y1 == y:
        #             y1 = random.randint(0,geracao[i].horarios-1)
        #         aux = geracao[i].grade[x][y]
        #         geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        #         geracao[i].grade[x][y1] = aux
        #     if rand <= 500:
        #         xy = geracao[i].correcao[random.randint(0,len(geracao[i].correcao)-1)]
        #         x = xy[0]
        #         y = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         y1 = y[0]*geracao[i].dias + random.randint(0,geracao[i].horariosDia-1)
        #         while y1 == y:
        #             y1 = random.randint(0,geracao[i].horarios-1)
        #         aux = geracao[i].grade[x][y]
        #         geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        #         geracao[i].grade[x][y1] = aux
        # else:
        rand = random.randint(0,1000)
        x = random.randint(0,geracao[i].turmas-1)
        y = random.randint(0,geracao[i].horarios-1)
        y1 = random.randint(0,geracao[i].horarios-1)
        while y1 == y:
            y1 = random.randint(0,geracao[i].horarios-1)
        aux = geracao[i].grade[x][y]
        geracao[i].grade[x][y] = geracao[i].grade[x][y1]
        geracao[i].grade[x][y1] = aux
        if rand <= 100:
            x = random.randint(0,geracao[i].turmas-1)
            y = random.randint(0,geracao[i].horarios-1)
            y1 = random.randint(0,geracao[i].horarios-1)
            while y1 == y:
                y1 = random.randint(0,geracao[i].horarios-1)
            aux = geracao[i].grade[x][y]
            geracao[i].grade[x][y] = geracao[i].grade[x][y1]
            geracao[i].grade[x][y1] = aux
        if rand <= 200:
            x = random.randint(0,geracao[i].turmas-1)
            y = random.randint(0,geracao[i].horarios-1)
            y1 = random.randint(0,geracao[i].horarios-1)
            while y1 == y:
                y1 = random.randint(0,geracao[i].horarios-1)
            aux = geracao[i].grade[x][y]
            geracao[i].grade[x][y] = geracao[i].grade[x][y1]
            geracao[i].grade[x][y1] = aux
        if rand <= 300:
            x = random.randint(0,geracao[i].turmas-1)
            y = random.randint(0,geracao[i].horarios-1)
            y1 = random.randint(0,geracao[i].horarios-1)
            while y1 == y:
                y1 = random.randint(0,geracao[i].horarios-1)
            aux = geracao[i].grade[x][y]
            geracao[i].grade[x][y] = geracao[i].grade[x][y1]
            geracao[i].grade[x][y1] = aux
        if rand <= 400:
            x = random.randint(0,geracao[i].turmas-1)
            y = random.randint(0,geracao[i].horarios-1)
            y1 = random.randint(0,geracao[i].horarios-1)
            while y1 == y:
                y1 = random.randint(0,geracao[i].horarios-1)
            aux = geracao[i].grade[x][y]
            geracao[i].grade[x][y] = geracao[i].grade[x][y1]
            geracao[i].grade[x][y1] = aux
        if rand <= 500:
            x = random.randint(0,geracao[i].turmas-1)
            y = random.randint(0,geracao[i].horarios-1)
            y1 = random.randint(0,geracao[i].horarios-1)
            while y1 == y:
                y1 = random.randint(0,geracao[i].horarios-1)
            aux = geracao[i].grade[x][y]
            geracao[i].grade[x][y] = geracao[i].grade[x][y1]
            geracao[i].grade[x][y1] = aux
    return geracao
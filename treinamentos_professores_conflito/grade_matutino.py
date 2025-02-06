import random
import os
import pandas as pd
import math
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from datetime import datetime
import subprocess
import time

newnames = {}
newlimitationTurma = {}
newlimitationQuant = {}
newlimitationMoment = {}
indexLine2 = 0
names = {}
limitationTurma = {}
limitationQuant = {}
limitationMoment = {}
indexLine = 0
step = 0
quanttotal = 0
arquivo = open("pos_quarta.txt", "r")
semana = 0
horarios = 0
turmas = 0
materias = 0
turmasExistentes = []
for conteudo in arquivo:
    if step == 0:
        if conteudo == "Materias:\n":
            step = 1
        else:
            aux = conteudo.split('-')
            semana = int (aux[0])
            horarios = int (aux[1])
            turmas = int (aux[2])
            materias = int (aux[3])
    elif step == 1:
        aux = conteudo.split('-')
        if int(aux[3]) == 1:
            if(turmasExistentes.count(int (aux[1])) == 0):
                turmasExistentes.append(int (aux[1]))
            names[indexLine] = aux[0]
            limitationTurma[indexLine] = int (aux[1])
            limitationQuant[indexLine] = int (aux[2])
            limitationMoment[indexLine] = int (aux[3])
            quanttotal += int (aux[2])
            indexLine+=1
        else:
            newnames[indexLine2] = aux[0]
            newlimitationTurma[indexLine2] = int (aux[1])
            newlimitationQuant[indexLine2] = int (aux[2])
            newlimitationMoment[indexLine2] = int (aux[3])
            indexLine2+=1
materias = indexLine-1
turmas = len(turmasExistentes)
arquivo.close()

gens = 2000
pause = 2002
gen_size = 100

class grade:
    fit = []
    grade = [[]]
    def __init__(self, semana, horario, turmas, materias):
        self.grade = [[]]*(semana*horario)
        self.fit = [0]*6
        for i in range(semana*horario):
            self.grade[i] = [0]*(turmas)
            for j in range(turmas):
                self.grade[i][j] = random.randint(0,materias)

    def mostra(self, semana, horario, turmas):
        for i in range(turmas):
            for j in range(semana*horario):
                print('%7d' % self.grade[j][i], end=" ")
            print()

    def calcula_fit(self, semana, horario, turmas):
        testeTurma = 0
        testeTurmaPos = 0
        for i in range(turmas):
            for j in range(semana*horario):
                if limitationTurma[self.grade[j][i]] != (i+1)*2:
                    testeTurma+=1
                else:
                    testeTurmaPos+=1

        testeQuant = 0
        for k in range(0,materias):
            testa = 0
            for i in range(semana*horario):
                for j in range(turmas):
                    if self.grade[i][j] == k:
                        testa+=1
            if testa > limitationQuant[k]:
                testeQuant+=testa-limitationQuant[k]
            else:
                testeQuant+=limitationQuant[k]-testa
        
        testeQuantPos = 0
        testa = 0
        for k in range(0,materias):
            for j in range(turmas):
                for i in range(semana*horario):
                    if i % horario == 0:
                        if limitationQuant[k] <= 3:
                            if testa > limitationQuant[k]:
                                testa = limitationQuant[k]-(testa-limitationQuant[k])
                        else:
                            if testa > limitationQuant[k]/2:
                                testa = limitationQuant[k]/2-(testa-limitationQuant[k]/2)
                        if testa > 0:
                            testeQuantPos += testa*testa/math.sqrt(testa)
                        testa = 0
                    if self.grade[i][j] == k:
                        testa+=1
                if limitationQuant[k] <= 3:
                    if testa > limitationQuant[k]:
                        testa = limitationQuant[k]-(testa-limitationQuant[k])
                else:
                    if testa > limitationQuant[k]/2:
                        testa = limitationQuant[k]/2-(testa-limitationQuant[k]/2)
                if testa > 0:
                    testeQuantPos += testa*testa/math.sqrt(testa)

            
        # testeQuantNeg = 0
        # testa = 0
        # for k in range(1,materias):
        #     testa = 0
        #     for i in range(semana*horario):
        #         for j in range(turmas):
        #             if self.grade[i][j] == k:
        #                 testa=1
        #     testeQuantNeg+=testa
        testeRep = 0
        testa = 0
        acabou = 0
        for k in range(0,materias):
            for j in range(turmas):
                acabou = 0
                for i in range(semana*horario):
                    if i % horario == 0:
                        if acabou == 1:
                            if testa>limitationQuant[k]/2:
                                testa = limitationQuant[k]/2 - (testa-limitationQuant[k]/2)
                            testeRep+=testa
                        testa = 0
                        acabou = 0
                    if(self.grade[i][j] == k and names[k] != ' ' and acabou != -1):
                        testa+=1
                        acabou = 1
                    else:
                        if acabou == 1:
                            acabou = -1
                            if testa>limitationQuant[k]/2:
                                testa = limitationQuant[k]/2 - (testa-limitationQuant[k]/2)
                            testeRep+=testa
                            testa = 0
                if acabou == 1:
                    if testa>limitationQuant[k]/2:
                        testa = limitationQuant[k]/2 - (testa-limitationQuant[k]/2)
                    testeRep+=testa
                testa = 0

        # testeSpace = 0
        # testa = 0
        # state = 0
        # for k in range(1,materias):
        #     for j in range(turmas):
        #         for i in range(semana*horario):
        #             if i % horario == 0:
        #                 testeSpace += testa
        #                 state = 0
        #                 testa = 0
        #             if self.grade[i][j] == k:
        #                 if state == 0:
        #                     state = 1
        #                 elif state == -1:
        #                     state = 1
        #                     testa += 1
        #             else:
        #                 if state == 1:
        #                     state = -1
        #     testeSpace += testa
        #     state = 0
        #     testa = 0

        # testeQuant2 = 0
        # testa = 0
        # for k in range(1,materias):
        #     for j in range(turmas):
        #         for i in range(semana*horario):
        #             if i % horario == 0:
        #                 if(testa != 0):
        #                     if limitationQuant[k] == 1:
        #                         testa = abs(testa-1)
        #                         testeQuant2+=testa
        #                     elif limitationQuant[k] == 2:
        #                         testa = abs(testa-2)
        #                         testeQuant2+=testa
        #                     elif limitationQuant[k] == 3:
        #                         testa = abs(testa-3)
        #                         testeQuant2+=testa
        #                     else:
        #                         if testa <= int (limitationQuant[k]/2) or limitationQuant[k]%2 == 0:
        #                             testa = abs(testa-int (limitationQuant[k]/2))
        #                             testeQuant2+=testa
        #                         elif testa >= int (limitationQuant[k]/2)+1:
        #                             testa = abs(testa-int (limitationQuant[k]/2)+1)
        #                             testeQuant2+=testa
        #                     testa = 0
        #             if(self.grade[i][j] == k):
        #                 testa+=1
        #         if testa != 0:
        #             if limitationQuant[k] == 1:
        #                 testa = abs(testa-1)
        #                 testeQuant2+=testa
        #             elif limitationQuant[k] == 2:
        #                 testa = abs(testa-2)
        #                 testeQuant2+=testa
        #             elif limitationQuant[k] == 3:
        #                 testa = abs(testa-3)
        #                 testeQuant2+=testa
        #             else:
        #                 if testa <= int (limitationQuant[k]/2) or limitationQuant[k]%2 == 0:
        #                     testa = abs(testa-int (limitationQuant[k]/2))
        #                     testeQuant2+=testa
        #                 elif testa >= int (limitationQuant[k]/2)+1:
        #                     testa = abs(testa-int (limitationQuant[k]/2)+1)
        #                     testeQuant2+=testa
        #             testa = 0

        self.fit[0] = testeTurmaPos*0.7
        self.fit[0] -= testeTurma*0.5
        self.fit[0] += testeQuantPos*0.8
        self.fit[0] -= testeQuant*0.5
        # self.fit[0] -= testeQuantNeg*0.3
        # self.fit[0] -= testeSpace*0.4
        self.fit[0] += testeRep*0.1
        # self.fit[0] -= testeQuant2*0.3

        self.fit[1] = testeTurmaPos*0.7
        self.fit[1] -= testeTurma*0.5

        self.fit[2] = testeQuantPos*0.8
        self.fit[2] -= testeQuant*0.5
        # self.fit[2] -= testeQuantNeg*0.4
        # self.fit[2] -= testeQuant2*0.5
        
        # self.fit[3] = 0
        # self.fit[3] -= testeSpace*0.4
        self.fit[3] = testeRep*0.1


def initialize_gen():
    gen = []
    for i in range(gen_size):
        gradeaux = grade(semana, horarios, turmas, materias)
        gen.append(gradeaux)
    return gen

def calcula_fit(geracao):
    for i in range(gen_size):
        geracao[i].calcula_fit(semana, horarios, turmas)
    return geracao

def order(geracao, fitatual, size):
    orderGen = []
    for i in range(size):
        melhor = 0
        for j in range(size-i):
            if geracao[j].fit[fitatual] > geracao[melhor].fit[fitatual]:
                melhor = j
        orderGen.append(geracao[melhor])
        geracao.remove(geracao[melhor])
    return orderGen

def selectFather(geracao):
    father = []
    fatherS = []
    fatherA = []
    fatherB = []
    fatherC = []
    fatherE = []
    size = gen_size-10
    for i in range(10):
        fatherS.append(geracao[0])
        father.append(geracao[0])
        geracao.remove(geracao[0])
    geracao = order(geracao, 3, size)
    size -= 10
    for i in range(10):
        fatherA.append(geracao[0])
        geracao.remove(geracao[0])
    geracao = order(geracao, 2, size)
    size -= 10
    for i in range(10):
        fatherB.append(geracao[0])
        geracao.remove(geracao[0])
    geracao = order(geracao, 1, size)
    size -= 10
    for i in range(10):
        fatherC.append(geracao[0])
        geracao.remove(geracao[0])
    
    geracao = order(geracao, 0, size)
    for i in range(size):
        fatherE.append(geracao[0])
        geracao.remove(geracao[0])

    for i in range(2):
        father.append(fatherS[9-i])
        fatherS.remove(fatherS[9-i])
        father.append(fatherA[0])
        fatherA.remove(fatherA[0])
        father.append(fatherB[0])
        fatherB.remove(fatherB[0])
        father.append(fatherC[0])
        fatherC.remove(fatherC[0])

    for i in range(8):
        father.append(fatherS[0])
        fatherS.remove(fatherS[0])
    for i in range(6):
        father.append(fatherA[0])
        fatherA.remove(fatherA[0])
    for i in range(6):
        father.append(fatherB[0])
        fatherB.remove(fatherB[0])
    for i in range(6):
        father.append(fatherC[0])
        fatherC.remove(fatherC[0])


    base = fatherE[size-1].fit[0]
    value = 0
    for i in range(size):
        value+=(fatherE[i].fit[0]-base+1)
    for i in range(2):
        rand = random.randint(1, int (value-1))
        index = 0
        while rand > 0:
            rand -= (fatherE[index].fit[0]-base+1)
            index+=1
        index-=1
        value-=(fatherE[index].fit[0]-base+1)
        father.append(fatherE[index])
        fatherE.remove(fatherE[index])
        father.append(fatherA[0])
        fatherA.remove(fatherA[0])
    for i in range(2):
        rand = random.randint(1, int (value-1))
        index = 0
        while rand > 0:
            rand -= (fatherE[index].fit[0]-base+1)
            index+=1
        index-=1
        value-=(fatherE[index].fit[0]-base+1)
        father.append(fatherE[index])
        fatherE.remove(fatherE[index])
        father.append(fatherB[0])
        fatherB.remove(fatherB[0])
    for i in range(2):
        rand = random.randint(1, int (value-1))
        index = 0
        while rand > 0:
            rand -= (fatherE[index].fit[0]-base+1)
            index+=1
        index-=1
        value-=(fatherE[index].fit[0]-base+1)
        father.append(fatherE[index])
        fatherE.remove(fatherE[index])
        father.append(fatherC[0])
        fatherC.remove(fatherC[0])
    return father

def gen_child(father1, father2):
    child = []
    vh = random.randint(0,1)
    if vh == 0:
        cut = random.randint(1,semana*horarios-1)
        child1 = grade(semana, horarios, turmas, materias)
        child2 = grade(semana, horarios, turmas, materias)
        for i in range(cut):
            for j in range(turmas):
                child1.grade[i][j] = father1.grade[i][j]
                child2.grade[i][j] = father2.grade[i][j]
        for i in range(cut, semana*horarios):
            for j in range(turmas):
                child1.grade[i][j] = father2.grade[i][j]
                child2.grade[i][j] = father1.grade[i][j]
        child.append(child1)
        child.append(child2)
    else:
        cut = random.randint(1,turmas-1)
        child1 = grade(semana, horarios, turmas, materias)
        child2 = grade(semana, horarios, turmas, materias)
        for i in range(semana*horarios):
            for j in range(cut):
                child1.grade[i][j] = father1.grade[i][j]
                child2.grade[i][j] = father2.grade[i][j]
        for i in range(semana*horarios):
            for j in range(cut, turmas):
                child1.grade[i][j] = father2.grade[i][j]
                child2.grade[i][j] = father1.grade[i][j]
        child.append(child1)
        child.append(child2)
    
    child1 = grade(semana, horarios, turmas, materias)
    child2 = grade(semana, horarios, turmas, materias)
    for i in range(semana*horarios):
        for j in range(turmas):
            child1.grade[i][j] = father1.grade[i][j]
            child2.grade[i][j] = father2.grade[i][j]
    child.append(child1)
    child.append(child2)
    return child


def breed(father):
    newGen = []
    size_new_gen = 10
    size = 46
    for i in range(10):
        newGen.append(father[0])
        father.remove(father[0])
    for i in range(4):
        father1 = father[random.randint(0,7-i*2)]
        father.remove(father1)
        size-=1
        father2 = father[random.randint(0,6-i*2)]
        father.remove(father2)
        size-=1
        child = gen_child(father1, father2)
        index = 0
        while size_new_gen != gen_size and index < 4:
            newGen.append(child[index])
            index+=1
            size_new_gen+=1

    for i in range(4):
        father1 = father[random.randint(0,7-i*2)]
        father.remove(father1)
        size-=1
        father2 = father[random.randint(0,6-i*2)]
        father.remove(father2)
        size-=1
        child = gen_child(father1, father2)
        index = 0
        while size_new_gen != gen_size and index < 4:
            newGen.append(child[index])
            index+=1
            size_new_gen+=1

    for i in range(3):
        father1 = father[random.randint(0,5-i*2)]
        father.remove(father1)
        size-=1
        father2 = father[random.randint(0,4-i*2)]
        father.remove(father2)
        size-=1
        child = gen_child(father1, father2)
        index = 0
        while size_new_gen != gen_size and index < 4:
            newGen.append(child[index])
            index+=1
            size_new_gen+=1
    for i in range(3):
        father1 = father[random.randint(0,5-i*2)]
        father.remove(father1)
        size-=1
        father2 = father[random.randint(0,4-i*2)]
        father.remove(father2)
        size-=1
        child = gen_child(father1, father2)
        index = 0
        while size_new_gen != gen_size and index < 4:
            newGen.append(child[index])
            index+=1
            size_new_gen+=1
    for i in range(3):
        father1 = father[random.randint(0,5-i*2)]
        father.remove(father1)
        size-=1
        father2 = father[random.randint(0,4-i*2)]
        father.remove(father2)
        size-=1
        child = gen_child(father1, father2)
        index = 0
        while size_new_gen != gen_size and index < 4:
            newGen.append(child[index])
            index+=1
            size_new_gen+=1

    for i in range(6):
        father1 = father[0]
        father.remove(father1)
        size-=1
        father2 = father[0]
        father.remove(father2)
        size-=1
        child = gen_child(father1, father2)
        index = 0
        while size_new_gen != gen_size and index < 4:
            newGen.append(child[index])
            index+=1
            size_new_gen+=1

    return newGen

def mutate(geracao):
    for i in range(10, gen_size):
        rand = random.randint(0,1000)
        if rand <= 500:
            x = random.randint(0,turmas-1)
            y = random.randint(0,semana*horarios-1)
            p = random.randint(0,materias)
            geracao[i].grade[y][x] = p
        if rand <= 250:
            x = random.randint(0,turmas-1)
            y = random.randint(0,semana*horarios-1)
            p = random.randint(0,materias)
            geracao[i].grade[y][x] = p
        if rand <= 125:
            x = random.randint(0,turmas-1)
            y = random.randint(0,semana*horarios-1)
            p = random.randint(0,materias)
            geracao[i].grade[y][x] = p
        if rand <= 62:
            x = random.randint(0,turmas-1)
            y = random.randint(0,semana*horarios-1)
            p = random.randint(0,materias)
            geracao[i].grade[y][x] = p
    return geracao

def show(fitS, fitA, fitB, fitC, melhor):
    dias = ['Segunda', 'Terça', 'Quinta', 'Sexta', 'Quarta', 'Sabado', 'Domingo']
    calldia = ['B1', 'N1', 'Z1', 'AL1', 'AX1', 'BJ1', 'BV1', 'CH1']
    margemdia = ['B1:M1', 'N1:Y1', 'Z1:AK1', 'AL1:AW1', 'AX1:BI1', 'BJ1:BU1', 'BV1:CG1', 'CH1:CS1']
    horas = ['07:10\n08:00','08:00\n08:50','08:50\n09:40','09:50\n10:40','10:40\n11:30','11:30\n12:20','13:00\n13:50','13:50\n14:40','14:40\n15:30','15:40\n16:30','16:30\n17:20','17:20\n18:10']

    thin_border = Border(
        left=Side(style="thin"),
        right=Side(style="thin"),
        top=Side(style="thin"),
        bottom=Side(style="thin")
    )

    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill(fill_type="solid", start_color="555555")
    header_alignment = Alignment(horizontal="center", vertical="center") 
    header_horario_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    body_font = Font(bold=False, color="000000")
    body_fill = PatternFill(fill_type="solid", start_color="CCCCCC")
    body_alignment = Alignment(horizontal="center", vertical="center") 
    
    wb = Workbook()
    wb.create_sheet()
    ws = wb.active
    ws.title = "Grade Horária"

    ws.row_dimensions[2].height = 35
    
    ws['A1'].font = header_font
    ws['A1'].fill = header_fill
    ws['A1'].alignment = header_alignment

    for i in range(semana):
        ws[calldia[i]] = 'Quarta'
        ws[calldia[i]].font = header_font
        ws[calldia[i]].fill = header_fill
        ws[calldia[i]].alignment = header_alignment

    hs = ['']
    for i in range(semana*horarios):
        hs.append(horas[i%horarios])
    ws.append(hs)
    for i in ws[2]:
        i.font = header_font
        i.fill = header_fill
        i.alignment = header_horario_alignment

    for i in range(turmas):
        line = ['EC-%dº' % (i+1)]
        for j in range(semana*horarios):
            line.append(names[melhor.grade[j][i]])
        ws.append(line)
    
    for j in range(turmas):
        for i in ws[j+3]:
            i.font = body_font
            i.fill = body_fill
            i.alignment = body_alignment

    for i in ws['A']:
        i.font = header_font
        i.fill = header_fill
        i.alignment = header_alignment

    for row in ws.iter_rows(min_row=1, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
        for cell in row:
            cell.border = thin_border

    for i in range(semana):
        ws.merge_cells(margemdia[i])
    ws.merge_cells('A1:A2')

    wsR = wb.worksheets[1]
    wsR.title = "Resultados"

    wsR['A1'] = 'Fit S'
    wsR['B1'] = 'Fit A'
    wsR['C1'] = 'Fit B'
    wsR['D1'] = 'Fit C'
    wsR['A2'] = fitS
    wsR['B2'] = fitA
    wsR['C2'] = fitB
    wsR['D2'] = fitC
    wsR['A4'] = 'Gerações'
    wsR['B4'] = gens

    for cell in wsR[1]: 
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = header_alignment
    wsR['A4'].font = header_font
    wsR['A4'].fill = header_fill
    wsR['A4'].alignment = header_alignment

    for cell in wsR[2]: 
        cell.font = body_font
        cell.fill = body_fill
        cell.alignment = body_alignment
    wsR['B4'].font = body_font
    wsR['B4'].fill = body_fill
    wsR['B4'].alignment = body_alignment

    for cell in wsR[1]:
        cell.border = thin_border
    for cell in wsR[2]:
        cell.border = thin_border
    wsR['A4'].border = thin_border
    wsR['B4'].border = thin_border

    wb.save("resultados2/grade_matutino.xlsx")

def ag():
    global indexLine2
    accumulate = 0
    meta = 'N'
    geracao = []
    geracao = initialize_gen()
    start = datetime.now()
    for i in range(gens):
        new_time = datetime.now()
        diferenca = new_time-start
        geracao = calcula_fit(geracao)
        geracao = order(geracao, 0, gen_size)
        fathers = selectFather(geracao)
        geracao = breed(fathers)
        geracao = mutate(geracao)
        if(i%1000 == 0 or i == 1):
            os.system('cls')
            print('█'*(int ((i*43)/gens)) ,end='')
            print(' '*(int (((gens-i)*43)/gens)) ,end='')
            seg = diferenca.total_seconds()
            m = int (seg/60)
            seg -= m*60
            h = int (m/60)
            m -= h*60
            if i != 0:
                segT = diferenca.total_seconds()*gens/i
            else:
                segT = 0
            mT = int (segT/60)
            segT -= mT*60
            hT = int (mT/60)
            mT -= hT*60
            if i == 0:
                print(' %d/%d %2.3f/%2.3fs' % (i,gens,diferenca.total_seconds(),float('inf')))
            else:
                print(' %d/%d %dh-%dm-%2.3fs/%dh-%dm-%2.3fs' % (i,gens,h,m,seg,hT,mT,segT))
            accumulate+=1
            if accumulate >= pause:
                print('Stop: ',end='')
                meta = input()
                accumulate = 0
            if meta == 'S':
                break
    geracao = calcula_fit(geracao)
    geracao = order(geracao, 0, gen_size)
    show(geracao[0].fit[0],geracao[0].fit[1],geracao[0].fit[2],geracao[0].fit[3], geracao[0])
    
    newsemana = 4
    newhorarios = 6
    newmaterias = 0
    
    arquivo = open("pos_mat.txt", "w")
    
    for i in range(materias):
        count = 0
        for j in range(horarios):
            for k in range(turmas):
                if(geracao[0].grade[j][k] == i+1):
                    count+=1
        limitationQuant[i+1] -= count
        if limitationQuant[i+1] > 0:
            newnames[indexLine2] = names[i+1]
            newlimitationTurma[indexLine2] = limitationTurma[i+1]
            newlimitationQuant[indexLine2] = limitationQuant[i+1]
            newlimitationMoment[indexLine2] = limitationMoment[i+1]
            indexLine2+=1
            
    arquivo.write('%d-%d-%d-%d-\n' % (newsemana, newhorarios, turmas, indexLine2))
    arquivo.write('Materias:\n')
    
    for i in range(indexLine2):
        if i != indexLine2-1:
            arquivo.write('%s-%d-%d-%d\n' % (newnames[i], newlimitationTurma[i], newlimitationQuant[i], newlimitationMoment[i]))
        else:
            arquivo.write('%s-%d-%d-%d' % (newnames[i], newlimitationTurma[i], newlimitationQuant[i], newlimitationMoment[i]))
    
    arquivo.close

    os.system('cls')
    print('█'*42 ,end='')
    print(' %d/%d' % (gens,gens))
    print('fitness: %3.2f' % geracao[0].fit[0])
    print('finish')
    
ag()


time.sleep(5)
subprocess.run(['python', 'grade_vespertino.py'])


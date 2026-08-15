
import subprocess
import sys
import os

def instalar_dependencias():
    if os.path.exists('requirements.txt'):
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])

instalar_dependencias()

from config import config
from AI import AI_first_step as AI1
from AI import AI_second_step as AI2
from . import draw_result

print("Dependências instaladas. Rodando o programa...")

data = config.readJson("config\config.json", "IFTM")

gen1 = AI1.Gen(data, 100, 1000, 0.1)

step = 0

counter1 = 0
counter2 = 0

best = gen1.train(counter1, counter2)

while best.fit != 0 or step == 0:
    step = 1
    counter2 = 0 
    while best.fit != 0:
        counter1 += 1
        print("Erro ao gerar a etapa 1")
        gen1 = AI1.Gen(data, 100, 1000, 0.1)
        best = gen1.train(counter1, counter2)

    data.finish_grade(best.grade)

    gen2 = AI2.Gen(data, 100, 1000, 0.1)    
    
    best = gen2.train(counter1, counter2)
    draw_result.init_xlsx(data, best.grade, "iftm_"+str(counter1)+"."+str(counter2)+"_"+str(best.fit))

    while best.fit != 0 and counter2 < 5:
        counter2+=1
        print("Erro ao gerar a etapa 2")
        gen2 = AI2.Gen(data, 100, 1000, 0.1)    
        best = gen2.train(counter1, counter2)

        draw_result.init_xlsx(data, best.grade, "iftm_"+str(counter1)+"."+str(counter2)+"_"+str(best.fit))

# for i in range(len(data.grade)):
#     print(f'curso {i}:')
#     for j in range(len(data.grade[i])):
#         print(f'turma {j}:')
#         for k in range(len(data.grade[i][j])):
#             print(f'dia {k}:')
#             for n in data.grade[i][j][k]:
#                 aulas = 0
#                 for v in data.grade[i][j][k][n]:
#                     print(f'{v.name}:{v.aula}', end=' ')
#                 print()
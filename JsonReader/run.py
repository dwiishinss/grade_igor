import JsonReader as JR
import XLSMCreator as creator
import AG as ag
from datetime import datetime

grade_setings = JR.read_grade()

gen = ag.initialize_gen(100, grade_setings, 0)
melhor = -1000
melhor1 = -1000
melhor2 = -1000
melhor3 = -1000
gen, melhor, melhor1, melhor2, melhor3 = ag.calcula_fit(gen, grade_setings)
geracoes = 10000
i = 0
start = datetime.now()
while i < geracoes and melhor != 0:
    gen = ag.selectFather(gen)
    gen = ag.breed(gen, grade_setings, 0)
    gen = ag.mutate(gen)
    gen, melhor, melhor1, melhor2, melhor3 = ag.calcula_fit(gen, grade_setings)
    i+=1
    if i % 1000 == 0 or i == 1:
        new_time = datetime.now()
        diferenca = new_time-start
        seg = diferenca.total_seconds()
        m = int (seg/60)
        seg -= m*60
        h = int (m/60)
        m -= h*60
        segT = diferenca.total_seconds()*geracoes/i
        mT = int (segT/60)
        segT -= mT*60
        hT = int (mT/60)
        mT -= hT*60
        print("%d/%d - %d %d %d %d - %dh-%dm-%2.3fs/%dh-%dm-%2.3fs" % (i,geracoes,melhor, melhor1, melhor2, melhor3,h,m,seg,hT,mT,segT))
gen = ag.order(gen, 0)
print(gen[0].fit[0],gen[0].fit[1],gen[0].fit[2],gen[0].fit[3])
creator.init_xlsm(grade_setings, [gen[0]], "grade_horaria")
gen = ag.order(gen, 1)
creator.init_xlsm(grade_setings, [gen[0]], "grade_horaria1")
gen = ag.order(gen, 2)
creator.init_xlsm(grade_setings, [gen[0]], "grade_horaria2")
gen = ag.order(gen, 3)
creator.init_xlsm(grade_setings, [gen[0]], "grade_horaria3")
import json

def read_grade():
    with open('data.json', 'r') as file:
        data = json.load(file)
    teachers = []
    for teacher_atual in data['teachers']:
        teachers.append(teacher(teacher_atual['name'], teacher_atual['restriction']))
    schedules = schedule(data['schedules'])
    curs = []
    for cursos in data['cursos']:
        mater = []
        turmas = []
        for turm in cursos['turmas']:
            mater = []
            if turm['turma'] != '0':
                for mat in turm['materias']:
                    mater.append(materia(mat['name'], mat['teacher'], mat['aulas']))
            turmas.append(turma(turm['turma'],[turm['segunda'],turm['terca'],turm['quarta'],turm['quinta'],turm['sexta'],turm['sabado'],turm['domingo']], mater))   
        curs.append(curso(cursos['name'], turmas))
    grade = grade_setings(teachers, schedules, curs)
    return grade

class grade_setings:
    def __init__(self, teachers, horarios, cursos):
        self.teachers = teachers
        self.horarios = horarios
        self.cursos = cursos

class turma:
    def __init__(self, val, days, materias):
        self.val = val
        self.days = days
        self.materias = materias

class materia:
    def __init__(self, name, teacher, classes):
        self.name = name
        self.teacher = teacher
        self.classes = classes

class curso:
    def __init__(self, name, restriction):
        self.restriction = restriction
        self.name = name

class teacher:
    def __init__(self, name, restriction):
        self.name = name
        self.restriction = restriction

class schedule:
    def __init__(self, horarios):
        self.horarios = horarios


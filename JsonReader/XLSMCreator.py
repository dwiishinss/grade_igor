from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

size = 0
dias = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta', 'Sabado', 'Domingo']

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

def init_xlsm(config, grade):
    size = len(grade)
    wb = Workbook()
    books = [wb.active]
    booksConfigs = []
    for i in range(size-1):
        wb.create_sheet()
        books.append(wb.worksheets[i+1])
    
    # for i in range(size+2):
    #     wb.create_sheet()
    #     booksConfigs.append(wb.worksheets[i+1])

    # booksConfigs[0].title = "Professores"
    # booksConfigs[1].title = "Horarios"

    # for i in range(size):
    #     books[i].title = grade_setings.cursos[i].name
    #     books[i]['A1'].font = header_font
    #     books[i]['A1'].fill = header_fill
    #     books[i]['A1'].alignment = header_alignment

    #     index = 1
    #     for j in range(7):
    #         if(len(grade_setings.cursos[i].restriction[0].days[j]) != 0):
    #             il = "%s1" % getLetter(index)
    #             ll = ""
    #             books[i][il] = dias[j]
    #             books[i][il].font = header_font
    #             books[i][il].fill = header_fill
    #             books[i][il].alignment = header_alignment
    #             for a in grade_setings.cursos[i].restriction[0].days[j]:
    #                 ll = "%s1" % getLetter(index)
    #                 books[i]["%s2" % getLetter(index)] = "\n".join(grade_setings.horarios.horarios[int(a)-1].split(":"))
    #                 index+=1
    #             books[i].merge_cells('%s:%s' % (il,ll))
        
    #     books[i].row_dimensions[2].height = 35
        
    #     for j in books[i][2]:
    #         j.font = header_font
    #         j.fill = header_fill
    #         j.alignment = header_horario_alignment

    #     for j in range(grade[i].turmas):
    #         h = -1
    #         for k in books[i][j+3]:
    #             if(h != -1 and len(grade[i].grade[j]) > h):
    #                 if grade[i].grade[j][h].teacher == ' ':
    #                     k.value = grade[i].grade[j][h].name+"\n"+grade[i].grade[j][h].teacher
    #                 else:
    #                     k.value = grade[i].grade[j][h].name+"\n"+grade_setings.teachers[int(grade[i].grade[j][h].teacher)-1].name.split(" ")[0]
    #             k.font = body_font
    #             k.fill = body_fill
    #             k.alignment = body_alignment
    #             h+=1
    #         books[i]['A%d' % (j+3)] = '%sº' % grade_setings.cursos[i].restriction[j+1].val
    #         books[i]['A%d' % (j+3)].font = header_font
    #         books[i]['A%d' % (j+3)].fill = header_fill
    #         books[i]['A%d' % (j+3)].alignment = header_alignment
        
    #     for row in books[i].iter_rows(min_row=1, max_row=books[i].max_row, min_col=1, max_col=books[i].max_column):
    #         for cell in row:
    #             cell.border = thin_border

    #     start = -1
    #     fim = -1
    #     for j in range(grade[i].turmas):
    #         for k in range(grade[i].dias):
    #             start = k*grade[i].horariosDia
    #             fim = start
    #             for l in range(grade[i].horariosDia):
    #                 if grade[i].grade[j][k*grade[i].horariosDia+l].name != grade[i].grade[j][start].name:
    #                     books[i].merge_cells('%s%d:%s%d' % (getLetter(start+1), j+3, getLetter(fim+1), j+3))
    #                     start = k*grade[i].horariosDia + l
    #                     fim = start
    #                 else:
    #                     fim = k*grade[i].horariosDia + l
    #             books[i].merge_cells('%s%d:%s%d' % (getLetter(start+1), j+3, getLetter(fim+1), j+3))
        
    #     for j in range(grade[i].turmas):
    #         books[i].row_dimensions[j+3].height = 35

    #     #####Fim Tabela principal#####


    #     booksConfigs[i+2].title = "Config %s" % grade_setings.cursos[i].name
    #     #####Fim Tabela config#####
    
    wb.save("resultados/%s.xlsx" % name)

def getLetter(index):
    text = ""
    test = 0
    while(index > 0):
        if(test == 0):
            test = 1
            text = chr(ord("A")+index%26)+text
            index = int(index/26)
        else:
            text = chr(ord("A")-1+index%27)+text
            index = int(index/27)
    return text
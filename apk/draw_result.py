from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.cell.cell import MergedCell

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
header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True) 
header_horario_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

body_font = Font(bold=False, color="000000")
body_fill = PatternFill(fill_type="solid", start_color="CCCCCC")
body_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True) 

def init_xlsm(config, grade):
    size = len(grade)
    wb = Workbook()
    books = [wb.active]
    booksConfigs = []
    for i in range(size-1):
        wb.create_sheet()
        books.append(wb.worksheets[i+1])
    
    for i in range(size):
        books[i].title = config.cursos[i].name
        books[i]['A1'].font = header_font
        books[i]['A1'].fill = header_fill
        books[i]['A1'].alignment = header_alignment
        books[i]['A1'].border = thin_border
        books[i].merge_cells("A1:A2")

        index = 1
        for j in range(7):
            start = "%s1" % getLetter(index)
            books[i][start] = dias[j]
            books[i][start].font = header_font
            books[i][start].fill = header_fill
            books[i][start].alignment = header_alignment
            books[i][start].border = thin_border
            for k in config.turnos:
                for l in k.aulas:
                    il = "%s2" % getLetter(index)
                    books[i][il] = f'{l//60:02d}:{l%60:02d}\n{(l+config.tempAula)//60:02d}:{(l+config.tempAula)%60:02d}'
                    books[i][il].font = header_font
                    books[i][il].fill = header_fill
                    books[i][il].alignment = header_alignment
                    books[i][il].border = thin_border
                    index+=1
            books[i].merge_cells(f'{start}:{"%s1" % getLetter(index-1)}')
        
        for j in range(len(grade[i])):
            books[i][f'A{j+3}'] = f'{j+1}º periodo'
            books[i][f'A{j+3}'].font = header_font
            books[i][f'A{j+3}'].fill = header_fill
            books[i][f'A{j+3}'].alignment = header_alignment
            books[i][f'A{j+3}'].border = thin_border
            index = 1
            for k in range(len(grade[i][j])):
                if len(grade[i][j][k]) == 0:
                    for turn in config.turnos:
                        for aulas in range(len(turn.aulas)):
                            books[i][f'{getLetter(index)}{j+3}'] = f'-'
                            books[i][f'{getLetter(index)}{j+3}'].font = body_font
                            books[i][f'{getLetter(index)}{j+3}'].fill = body_fill
                            books[i][f'{getLetter(index)}{j+3}'].alignment = body_alignment
                            books[i][f'{getLetter(index)}{j+3}'].border = thin_border
                            index+=1
                for l in grade[i][j][k]:
                    for turn in config.turnos:
                        if turn.name == l:
                            for m in grade[i][j][k][l]:
                                if m.name != "null":
                                    for n in range(m.aula):
                                        aux = config.professores[m.professor-1].name.split(' ')[0]
                                        books[i][f'{getLetter(index)}{j+3}'] = f'{m.name}\n{aux}'
                                        books[i][f'{getLetter(index)}{j+3}'].font = body_font
                                        books[i][f'{getLetter(index)}{j+3}'].fill = body_fill
                                        books[i][f'{getLetter(index)}{j+3}'].alignment = body_alignment
                                        books[i][f'{getLetter(index)}{j+3}'].border = thin_border
                                        index+=1
                                else:
                                    books[i][f'{getLetter(index)}{j+3}'] = f'-'
                                    books[i][f'{getLetter(index)}{j+3}'].font = body_font
                                    books[i][f'{getLetter(index)}{j+3}'].fill = body_fill
                                    books[i][f'{getLetter(index)}{j+3}'].alignment = body_alignment
                                    books[i][f'{getLetter(index)}{j+3}'].border = thin_border
                                    index+=1
                        else:
                            for aulas in range(len(turn.aulas)):
                                books[i][f'{getLetter(index)}{j+3}'] = f'-'
                                books[i][f'{getLetter(index)}{j+3}'].font = body_font
                                books[i][f'{getLetter(index)}{j+3}'].fill = body_fill
                                books[i][f'{getLetter(index)}{j+3}'].alignment = body_alignment
                                books[i][f'{getLetter(index)}{j+3}'].border = thin_border
                                index+=1
                    

    
    for sheet in books:
        for col in sheet.iter_cols():
            max_length = 0
            col_letter = None
            
            for cell in col:
                if isinstance(cell, MergedCell) or cell.value is None:
                    continue
                if col_letter is None:
                    col_letter = cell.column_letter
                max_length = max(max_length, len(str(cell.value)))

            if col_letter:
                sheet.column_dimensions[col_letter].width = max_length + 2 




    wb.save("resultados/%s.xlsx" % "iftm")

    print("resultados/%s.xlsx" % "iftm")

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
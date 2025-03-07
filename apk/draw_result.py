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
    
    for i in range(size):
        books[i].title = config.cursos[i].name
        books[i]['A1'].font = header_font
        books[i]['A1'].fill = header_fill
        books[i]['A1'].alignment = header_alignment
        books[i].merge_cells("A1:A2")

        index = 1
        for j in range(7):
            start = "%s1" % getLetter(index)
            books[i][start] = dias[j]
            books[i][start].font = header_font
            books[i][start].fill = header_fill
            books[i][start].alignment = header_alignment
            for k in config.turnos:
                for l in k.aulas:
                    il = "%s2" % getLetter(index)
                    books[i][il] = f'{l//60:02d}:{l%60:02d} - {(l+config.tempAula)//60:02d}:{(l+config.tempAula)%60:02d}'
                    books[i][il].font = header_font
                    books[i][il].fill = header_fill
                    books[i][il].alignment = header_alignment
                    index+=1
            books[i].merge_cells(f'{start}:{"%s1" % getLetter(index-1)}')
        
        for j in range(len(grade[i])):
            books[i][f'A{j+3}'] = f'{j+1}º periodo'
            books[i][f'A{j+3}'].font = header_font
            books[i][f'A{j+3}'].fill = header_fill
            books[i][f'A{j+3}'].alignment = header_alignment

    
    for sheet in books:
        for col in sheet.iter_cols():  # Usa iter_cols para percorrer colunas corretamente
            max_length = 0
            col_letter = None  # Inicializa a variável para evitar erros
            
            for cell in col:
                if isinstance(cell, MergedCell) or cell.value is None:  # Ignora células mescladas e vazias
                    continue
                if col_letter is None:  # Define a letra da coluna na primeira célula válida
                    col_letter = cell.column_letter
                max_length = max(max_length, len(str(cell.value)))

            if col_letter:  # Define a largura apenas para colunas válidas
                sheet.column_dimensions[col_letter].width = max_length + 2  # Adiciona uma margem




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
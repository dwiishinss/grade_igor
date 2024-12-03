from openpyxl import Workbook
from openpyxl import load_workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
import pandas as pd

wbRef = load_workbook('resultados2/grade_quarta.xlsx')

wsRef = wbRef.active

dias = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta']
cols = ['B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z',
'AA', 'AB', 'AC', 'AD', 'AE', 'AF', 'AG', 'AH', 'AI', 'AJ', 'AK', 'AL', 'AM', 'AN', 'AO', 'AP', 'AQ', 'AR', 'AS', 'AT', 'AU', 'AV', 'AW', 'AX', 'AY', 'AZ',
'BA', 'BB', 'BC', 'BD', 'BE', 'BF', 'BG', 'BH', 'BI']
calldia = ['B1', 'N1', 'Z1', 'AL1', 'AX1', 'BJ1']
margemdia = ['B1:M1', 'N1:Y1', 'Z1:AK1', 'AL1:AW1', 'AX1:BI1', 'BJ1:BU1']
horas = ['07:10\n08:00','08:00\n08:50','08:50\n09:40','09:50\n10:40','10:40\n11:30','11:30\n12:20','13:00\n13:50','13:50\n14:40','14:40\n15:30','15:40\n16:30','16:30\n17:20','17:20\n18:10']

thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin")
)

header_font2 = Font(bold=False, color="FFFFFF", size=7)

header_font = Font(bold=True, color="FFFFFF")
header_fill = PatternFill(fill_type="solid", start_color="555555")
header_alignment = Alignment(horizontal="center", vertical="center") 
header_horario_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

body_font = Font(bold=False, color="000000")
body_fill = PatternFill(fill_type="solid", start_color="CCCCCC")
body_alignment = Alignment(horizontal="center", vertical="center") 

wb = Workbook()
ws = wb.active
ws.title = "Grade Horária"

ws.row_dimensions[2].height = 25


ws['A1'].font = header_font
ws['A1'].fill = header_fill
ws['A1'].alignment = header_alignment

for i in range(5):
    ws[calldia[i]] = dias[i]
    ws[calldia[i]].font = header_font
    ws[calldia[i]].fill = header_fill
    ws[calldia[i]].alignment = header_alignment

hs = ['']
for i in range(5*12):
    hs.append(horas[i%12])
ws.append(hs)
for i in ws[2]:
    i.font = header_font2
    i.fill = header_fill
    i.alignment = header_horario_alignment

for i in range(9):
    line = ['EC-%dº' % (i+1)]
    for j in range(5*12):
        line.append(' ')
    ws.append(line)
    
for i in range(9):
    ws['Z%d' % (i+3)] = wsRef.cell(i+3,2).value
    for j in range(11):
        ws['A%c%d' % (chr(j+ord('A')), (i+3))] = wsRef.cell(i+3, 3+j).value

wbRef = load_workbook('resultados2/grade_matutino.xlsx')
wsRef = wbRef.active

for i in range(6):
    ws['%c4' % (chr(i+ord('B')))] = wsRef.cell(3,i+2).value
    ws['%c6' % (chr(i+ord('B')))] = wsRef.cell(4,i+2).value
    ws['%c8' % (chr(i+ord('B')))] = wsRef.cell(5,i+2).value
    ws['%c10' % (chr(i+ord('B')))] = wsRef.cell(6,i+2).value

for i in range(6):
    ws['%c4' % (chr(i+ord('N')))] = wsRef.cell(3,i+8).value
    ws['%c6' % (chr(i+ord('N')))] = wsRef.cell(4,i+8).value
    ws['%c8' % (chr(i+ord('N')))] = wsRef.cell(5,i+8).value
    ws['%c10' % (chr(i+ord('N')))] = wsRef.cell(6,i+8).value

for i in range(6):
    ws['A%c4' % (chr(i+ord('L')))] = wsRef.cell(3,i+14).value
    ws['A%c6' % (chr(i+ord('L')))] = wsRef.cell(4,i+14).value
    ws['A%c8' % (chr(i+ord('L')))] = wsRef.cell(5,i+14).value
    ws['A%c10' % (chr(i+ord('L')))] = wsRef.cell(6,i+14).value

for i in range(3):
    ws['A%c4' % (chr(i+ord('X')))] = wsRef.cell(3,i+20).value
    ws['A%c6' % (chr(i+ord('X')))] = wsRef.cell(4,i+20).value
    ws['A%c8' % (chr(i+ord('X')))] = wsRef.cell(5,i+20).value
    ws['A%c10' % (chr(i+ord('X')))] = wsRef.cell(6,i+20).value

for i in range(3):
    ws['B%c4' % (chr(i+ord('A')))] = wsRef.cell(3,i+23).value
    ws['B%c6' % (chr(i+ord('A')))] = wsRef.cell(4,i+23).value
    ws['B%c8' % (chr(i+ord('A')))] = wsRef.cell(5,i+23).value
    ws['B%c10' % (chr(i+ord('A')))] = wsRef.cell(6,i+23).value


wbRef = load_workbook('resultados2/grade_vespertino.xlsx')
wsRef = wbRef.active

for i in range(6):
    ws['%c3' % (chr(i+ord('H')))] = wsRef.cell(3,i+2).value
    ws['%c5' % (chr(i+ord('H')))] = wsRef.cell(4,i+2).value
    ws['%c7' % (chr(i+ord('H')))] = wsRef.cell(5,i+2).value
    ws['%c9' % (chr(i+ord('H')))] = wsRef.cell(6,i+2).value
    ws['%c11' % (chr(i+ord('H')))] = wsRef.cell(7,i+2).value

for i in range(6):
    ws['%c3' % (chr(i+ord('T')))] = wsRef.cell(3,i+8).value
    ws['%c5' % (chr(i+ord('T')))] = wsRef.cell(4,i+8).value
    ws['%c7' % (chr(i+ord('T')))] = wsRef.cell(5,i+8).value
    ws['%c9' % (chr(i+ord('T')))] = wsRef.cell(6,i+8).value
    ws['%c11' % (chr(i+ord('T')))] = wsRef.cell(7,i+8).value

for i in range(6):
    ws['A%c3' % (chr(i+ord('R')))] = wsRef.cell(3,i+14).value
    ws['A%c5' % (chr(i+ord('R')))] = wsRef.cell(4,i+14).value
    ws['A%c7' % (chr(i+ord('R')))] = wsRef.cell(5,i+14).value
    ws['A%c9' % (chr(i+ord('R')))] = wsRef.cell(6,i+14).value
    ws['A%c11' % (chr(i+ord('R')))] = wsRef.cell(7,i+14).value

for i in range(6):
    ws['B%c3' % (chr(i+ord('D')))] = wsRef.cell(3,i+20).value
    ws['B%c5' % (chr(i+ord('D')))] = wsRef.cell(4,i+20).value
    ws['B%c7' % (chr(i+ord('D')))] = wsRef.cell(5,i+20).value
    ws['B%c9' % (chr(i+ord('D')))] = wsRef.cell(6,i+20).value
    ws['B%c11' % (chr(i+ord('D')))] = wsRef.cell(7,i+20).value

for j in range(9):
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

for row in ws.iter_rows(min_row=3, max_row=ws.max_row, min_col=2, max_col=ws.max_column):
    count = 0
    meta = 0
    type = '-'
    for cell in row:
        if count == 0:
            type = cell.value
            count+=1
        else:
            if type == cell.value:
                count+=1
            else:
                if type != ' ' and cell.column != 38:
                    ws.merge_cells('%s%d:%s%d' % (cols[cell.column-2-count], cell.row, cols[cell.column-3], cell.row))
                type = cell.value
                count=1
                meta+=1
    if count > 1:
        if type != ' ' and type != '':
            ws.merge_cells('%s%d:%s%d' % (cols[60-count], cell.row, cols[59], cell.row))

for i in range(5):
    ws.merge_cells(margemdia[i])
ws.merge_cells('A1:A2')

for i in range(0, 60):
    ws.column_dimensions[cols[i]].width = 4.75

ws.column_dimensions['A'].width = 6

for i in range(3, 12):
    ws.row_dimensions[i].height = 35


wb.save("resultados2/grade_horaria.xlsx")
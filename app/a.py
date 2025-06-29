from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

# Criando o workbook e a planilha
wb = Workbook()
ws = wb.active
ws.title = "Diário de Trade"

# Cabeçalhos das colunas
headers = [
    "Data", "Ativo", "Tipo de Operação (Compra/Venda)", "Hora da Entrada", "Preço de Entrada",
    "Hora da Saída", "Preço de Saída", "Stop Loss", "Alvo", "Resultado (R$)", "Resultado (%)",
    "Setup Utilizado", "Motivo da Entrada", "Comentário/Emoções", "Nota da Operação (0-10)"
]

# Adicionando cabeçalhos e formatando
header_fill = PatternFill(start_color="FFD700", end_color="FFD700", fill_type="solid")
for col_num, header in enumerate(headers, 1):
    cell = ws.cell(row=1, column=col_num, value=header)
    cell.font = Font(bold=True)
    cell.fill = header_fill
    ws.column_dimensions[cell.column_letter].width = 22

# Salvando o arquivo
file_path = "Diario_Trade_Igru.xlsx"
wb.save(file_path)
file_path
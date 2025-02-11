import tkinter as tk
from tkinter import ttk
import os
import json

if os.path.exists("config.json") == False:
    with open('config.json', 'w') as file:
        json.dump({"files":["","",""]}, file, indent=4)

def center_window(win, width=400, height=300):
    screen_width = win.winfo_screenwidth()  # Largura da tela
    screen_height = win.winfo_screenheight()  # Altura da tela
    
    x = (screen_width // 2) - (width // 2)  # Posição X centralizada
    y = (screen_height // 2) - (height // 2)  # Posição Y centralizada
    
    win.geometry(f"{width}x{height}+{x}+{y}")  # Define tamanho e posição

def materiaWindow(name):
    new_root = tk.Tk()
    new_root.title("Grade generator/Tela de configuração de matérias")
    center_window(new_root, 350, 100)
    def returnWindow():
        new_root.destroy()
        return False
    def save():
        with open("config.json", "r") as file:
            data = json.load(file)
            if "materias" in data[name]:
                vet = data[name]['materias']
            else:
                vet = []
        value = text_area.get("1.0", tk.END)
        if value != "" and value not in vet:
            vet.append(value)
            data[name]['materias'] = vet
            with open('config.json', 'w') as file:
                json.dump(data, file, indent=4)
    main_frame = tk.Frame(new_root)
    main_frame.pack(expand=True)

    new_frame = tk.Frame(main_frame, width=350, height=50)
    new_frame.pack(pady=10)

    grid_new_frame = tk.Frame(new_frame)
    grid_new_frame.pack(pady=5)

    tk.Label(grid_new_frame, text="Nome:").pack(side=tk.LEFT)

    text_area = tk.Text(grid_new_frame, height=1, width=16)
    text_area.pack(side=tk.LEFT)

    bottom_frame = tk.Frame(new_root)
    bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)

    btn_voltar = tk.Button(bottom_frame, text="Voltar", command=returnWindow, width=10)
    btn_voltar.pack(side=tk.LEFT, padx=20)    

    btn_proximo = tk.Button(bottom_frame, text="Salvar", command=save, width=10)
    btn_proximo.pack(side=tk.RIGHT, padx=20)

    new_root.mainloop()

def addAulaWindow(name, num_option):
    new_root = tk.Tk()
    new_root.title("Grade generator/Tela de criação de aula")
    center_window(new_root, 350, 100)
    def returnWindow():
        new_root.destroy()
        return False
    def save():
        value = int(combo_horas.get())*60+int(combo_minutos.get())
        with open("config.json", "r") as file:
            data = json.load(file)
            init = data[name]["turnos"][num_option]["iniciohora"]*60 + data[name]["turnos"][num_option]["iniciomin"]
            end = data[name]["turnos"][num_option]["fimhora"]*60 + data[name]["turnos"][num_option]["fimmin"]
            horaaula = data[name]["advanced"][2]
            aulashoras = data[name]["turnos"][num_option]["aulas horas"]
            minutos = data[name]["turnos"][num_option]["aulas minutos"]
            aulas = [aulashoras[i]*60+minutos[i] for i in range(len(aulashoras))]

        if value >= init and value+horaaula <= end:
            teste = 0
            for i in range(len(aulas)):
                if aulas[i] <= value and aulas[i]+horaaula > value:
                    teste = 1
                elif aulas[i] >= value and aulas[i] < value+horaaula:
                    teste = 1
            if teste == 1:
                label.pack(pady=10)
            else:
                aulashoras.append(int(combo_horas.get()))
                minutos.append(int(combo_minutos.get()))
                data[name]["turnos"][num_option]["aulas horas"] = aulashoras
                data[name]["turnos"][num_option]["aulas minutos"] = minutos
                with open('config.json', 'w') as file:
                    json.dump(data, file, indent=4)
            new_root.destroy()

    main_frame = tk.Frame(new_root)
    main_frame.pack(expand=True)

    new_frame = tk.Frame(main_frame, width=350, height=50)
    new_frame.pack(pady=10)

    grid_new_frame = tk.Frame(new_frame)
    grid_new_frame.pack(pady=5)

    tk.Label(grid_new_frame, text="Inicio:").pack(side=tk.LEFT)

    combo_horas = ttk.Combobox(grid_new_frame, values=[f"{h:02d}" for h in range(0, 24)], state="readonly", width=3)
    combo_horas.current(0)
    combo_horas.pack(side=tk.LEFT, padx=5)

    tk.Label(grid_new_frame, text=":").pack(side=tk.LEFT)

    combo_minutos = ttk.Combobox(grid_new_frame, values=[f"{m:02d}" for m in range(0, 60)], state="readonly", width=3)
    combo_minutos.current(0)
    combo_minutos.pack(side=tk.LEFT, padx=5)    
    
    label = tk.Label(new_frame, text="Horario já ocupado")
    label.pack_forget()

    bottom_frame = tk.Frame(new_root)
    bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)

    btn_voltar = tk.Button(bottom_frame, text="Voltar", command=returnWindow, width=10)
    btn_voltar.pack(side=tk.LEFT, padx=20)    

    btn_proximo = tk.Button(bottom_frame, text="Salvar", command=save, width=10)
    btn_proximo.pack(side=tk.RIGHT, padx=20)

    new_root.mainloop()
def turnosWindow(name):
    with open("config.json", "r") as file:
        data = json.load(file)
        turnos = []
        turnosinfo = []
        if "turnos" in data[name]:
            for i in data[name]["turnos"]:
                turnos.append(i["name"])
                turnosinfo.append(i)

    options = ["Criar"] + turnos
    selected_option = "Criar"
    vet = []
    new_root = tk.Tk()
    new_root.title("Grade generator/Tela de configurações de turnos")
    center_window(new_root, 500, 350)
    def returnWindow():
        new_root.destroy()
    def delete():
        indice = combo.current()
        options.pop(indice)
        turnosinfo.pop(indice-1)
        combo.config(values=options)
        combo.current(0)
        on_combobox_change(None)
        with open("config.json", "r") as file:
            data = json.load(file)
        data[name]["turnos"] = turnosinfo
        with open("config.json", "w") as file:
            json.dump(data, file, indent=4)
    def save():
        selected_option = combo.get()
        if selected_option == "Criar":
            options.append(text_area.get("1.0", tk.END).strip())
            mapa = {
                "name": text_area.get("1.0", tk.END).strip(),
                "iniciohora": int(combo_horas.get()),
                "iniciomin": int(combo_minutos.get()),
                "fimhora": int(combo_horas_fim.get()),
                "fimmin": int(combo_minutos_fim.get()),
                "aulas horas": [],
                "aulas minutos": []
            }
            turnosinfo.append(mapa)
            combo.config(values=options)
            combo.current(len(options)-1)
            with open("config.json", "r") as file:
                data = json.load(file)
            data[name]["turnos"] = turnosinfo
            with open("config.json", "w") as file:
                json.dump(data, file, indent=4)
            on_combobox_change(None)
    def on_combobox_change(event):
        selected_option = combo.get()
        num_option = combo.current()-1
        if selected_option == "Criar":
            intervalo_frame.pack_forget()
            btn_adicionar.pack_forget()
            new_frame.pack(pady=0)
            text_area.delete("1.0", tk.END)
        else:
            intervalo_frame.pack(pady=10)
            btn_adicionar.pack(pady=10)
            btn_delete.pack(padx=20)
            new_frame.pack_forget()
            retangulos = []
            with open("config.json", "r") as file:
                data = json.load(file)
                init = data[name]["turnos"][num_option]["iniciohora"]*60 + data[name]["turnos"][num_option]["iniciomin"]
                end = data[name]["turnos"][num_option]["fimhora"]*60 + data[name]["turnos"][num_option]["fimmin"]
                tot = end-init
                horaaula = data[name]["advanced"][2]
                aulas = data[name]["turnos"][num_option]["aulas horas"]
                minutos = data[name]["turnos"][num_option]["aulas minutos"]
                aulas = [aulas[i]*60+minutos[i] for i in range(len(aulas))]
            fim = 0
            aula = 0
            locate = 20
            while(init != end):
                label = tk.Label(intervalo_frame, text=f'{init//60}:{init%60}', font=("Arial", 10, "bold"))
                label.place(x=locate, y=30, anchor="center")
                if aula != len(aulas) and init == aulas[aula]:
                    rect = tk.Frame(intervalo_frame, width=int(350 * horaaula/tot), height=50, highlightbackground="black", highlightthickness=1)
                    rect.place(x=locate, y=50)
                    label = tk.Label(rect, text=(aula+1), font=("Arial", 10, "bold"))
                    label.place(relx=0.5, rely=0.5, anchor="center")
                    retangulos.append(rect)
                    locate += int(350 * horaaula/tot)
                    init+=horaaula
                    aula+=1
                else:
                    if aula != len(aulas):
                        fim = aulas[aula]
                        rect = tk.Frame(intervalo_frame, width=int(350 * (fim-init)/tot), height=50, highlightbackground="black", highlightthickness=1)
                        rect.place(x=locate, y=50)
                        retangulos.append(rect)
                        locate += int(350 * (fim-init)/tot)
                        init = fim
                    else:
                        fim = end
                        rect = tk.Frame(intervalo_frame, width=int(350 * (fim-init)/tot), height=50, highlightbackground="black", highlightthickness=1)
                        rect.place(x=locate, y=50)
                        retangulos.append(rect)
                        init = fim
            label = tk.Label(intervalo_frame, text=f'{init//60}:{init%60}', font=("Arial", 10, "bold"))
            label.place(x=locate, y=30, anchor="center")
    def adicionar():
        num_option = combo.current()-1
        addAulaWindow(name, num_option)

    main_frame = tk.Frame(new_root)
    main_frame.pack(expand=True)

    grid = tk.Frame(main_frame)
    grid.pack(pady=20)
    
    label_dropdown = tk.Label(grid, text="Escolha uma opção:")
    label_dropdown.grid(row=0, column=0, padx=10, pady=5)

    combo = ttk.Combobox(grid, values=options, state="readonly")
    combo.grid(row=0, column=1, padx=10, pady=5)
    combo.current(0)
    combo.bind("<<ComboboxSelected>>", on_combobox_change)

    new_frame = tk.Frame(main_frame, width=350, height=50)
    new_frame.pack_forget()

    label_top = tk.Label(new_frame, text="Nome do turno")
    label_top.pack(pady=(0,5))
    text_area = tk.Text(new_frame, height=1, width=16)
    text_area.pack(pady=5)

    grid_new_frame = tk.Frame(new_frame)
    grid_new_frame.pack(pady=5)

    tk.Label(grid_new_frame, text="Inicio:").pack(side=tk.LEFT)

    combo_horas = ttk.Combobox(grid_new_frame, values=[f"{h:02d}" for h in range(0, 24)], state="readonly", width=3)
    combo_horas.current(0)
    combo_horas.pack(side=tk.LEFT, padx=5)

    tk.Label(grid_new_frame, text=":").pack(side=tk.LEFT)

    combo_minutos = ttk.Combobox(grid_new_frame, values=[f"{m:02d}" for m in range(0, 60)], state="readonly", width=3)
    combo_minutos.current(0)
    combo_minutos.pack(side=tk.LEFT, padx=5)

    grid_new_frame2 = tk.Frame(new_frame)
    grid_new_frame2.pack(pady=5)

    tk.Label(grid_new_frame2, text="   Fim:").pack(side=tk.LEFT)

    combo_horas_fim = ttk.Combobox(grid_new_frame2, values=[f"{h:02d}" for h in range(0, 24)], state="readonly", width=3)
    combo_horas_fim.current(0)
    combo_horas_fim.pack(side=tk.LEFT, padx=5)

    tk.Label(grid_new_frame2, text=":").pack(side=tk.LEFT)

    combo_minutos_fim = ttk.Combobox(grid_new_frame2, values=[f"{m:02d}" for m in range(0, 60)], state="readonly", width=3)
    combo_minutos_fim.current(0)
    combo_minutos_fim.pack(side=tk.LEFT, padx=5)

    intervalo_frame = tk.Frame(main_frame, width=390, height=100)
    intervalo_frame.pack_forget()
    
    btn_adicionar = tk.Button(main_frame, text="Adicionar", command=adicionar, width=10)
    btn_adicionar.pack_forget()
    
    new_frame.pack(pady=10)

    bottom_frame = tk.Frame(new_root)
    bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)

    btn_voltar = tk.Button(bottom_frame, text="Voltar", command=returnWindow, width=10)
    btn_voltar.pack(side=tk.LEFT, padx=20)    
    
    btn_delete = tk.Button(bottom_frame, text="Deletar", command=delete, width=10)
    btn_delete.pack_forget()

    btn_proximo = tk.Button(bottom_frame, text="Salvar", command=save, width=10)
    btn_proximo.pack(side=tk.RIGHT, padx=20)

    new_root.mainloop()

def advancedWindow(name):
    with open("config.json", "r") as file:
        data = json.load(file)
        if "advanced" not in data[name]:
            advanced = [3, 4, 50]
            data[name]["advanced"] = advanced
        else:
            advanced = data[name]["advanced"]
            while len(advanced) < 3:
                advanced.append(-1)
    new_root = tk.Tk()
    new_root.title("Grade generator/Tela de configurações avançadas")
    center_window(new_root, 500, 350)

    def returnWindow():
        new_root.destroy()
    def save():
        user_input_min = text_area_min.get("1.0", tk.END).strip()
        user_input_max = text_area_max.get("1.0", tk.END).strip()
        user_input_hora_aula = text_area_hora_aula.get("1.0", tk.END).strip()
        advanced[0] = int(user_input_min) if user_input_min!="" else 3
        advanced[1] = int(user_input_max) if user_input_max!="" else 4
        advanced[2] = int(user_input_hora_aula) if user_input_hora_aula!="" else 50
        with open("config.json", "r") as file:
            data = json.load(file)
        data[name]["advanced"] = advanced
        with open("config.json", "w") as file:
            json.dump(data, file, indent=4)
    def setMinMax():
        advanced[0] = 3
        advanced[1] = 4
        text_area_min.delete("1.0", "2.0")
        text_area_max.delete("1.0", "2.0")
        text_area_min.insert("1.0", "3")
        text_area_max.insert("1.0", "4")
    def setHoraAula():
        advanced[2] = 50
        text_area_hora_aula.delete("1.0", "2.0")
        text_area_hora_aula.insert("1.0", "50")

    main_frame = tk.Frame(new_root)
    main_frame.pack(expand=True)

    grid = tk.Frame(main_frame)
    grid.pack(pady=20)

    label_title = tk.Label(main_frame, text="Máximo e mínimo de matérias", font=("Arial", 12, "bold"))
    label_title.pack()

    grid = tk.Frame(main_frame)
    grid.pack(pady=10)

    label_min = tk.Label(grid, text="Min:")
    label_max = tk.Label(grid, text="Max:")
    text_area_min = tk.Text(grid, height=1, width=10)
    text_area_min.insert("1.0", advanced[0] if advanced[0]!=-1 else "")
    text_area_max = tk.Text(grid, height=1, width=10)
    text_area_max.insert("1.0", advanced[1] if advanced[1]!=-1 else "")
    btn_reset_min_max = tk.Button(grid, text="reset", command=setMinMax, width=10)

    label_min.grid(row=0, column=0, padx=(0, 5))
    text_area_min.grid(row=0, column=1, padx=(0, 10))
    label_max.grid(row=0, column=2, padx=(10, 5))
    text_area_max.grid(row=0, column=3, padx=(0,10))
    btn_reset_min_max.grid(row=0, column=4)

    grid = tk.Frame(main_frame)
    grid.pack(pady=(0,20))

    label_title = tk.Label(main_frame, text="Quantidade de minutos por aula", font=("Arial", 12, "bold"))
    label_title.pack()

    grid = tk.Frame(main_frame)
    grid.pack(pady=10)
    
    label_hora_aula = tk.Label(grid, text="Hora/Aula:")
    text_area_hora_aula = tk.Text(grid, height=1, width=10)
    text_area_hora_aula.insert("1.0", advanced[2] if advanced[2]!=-1 else "")
    btn_reset_hora_aula = tk.Button(grid, text="reset", command=setHoraAula, width=10)

    label_hora_aula.grid(row=0, column=0, padx=(10, 5))
    text_area_hora_aula.grid(row=0, column=1, padx=(0,10))
    btn_reset_hora_aula.grid(row=0, column=2)

    bottom_frame = tk.Frame(new_root)
    bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)

    btn_voltar = tk.Button(bottom_frame, text="Return", command=returnWindow, width=10)
    btn_voltar.pack(side=tk.LEFT, padx=20)

    btn_proximo = tk.Button(bottom_frame, text="Save", command=save, width=10)
    btn_proximo.pack(side=tk.RIGHT, padx=20)

    new_root.mainloop()

def savedWindow(name):
    new_root = tk.Tk()
    new_root.title("Grade generator/Tela de configuração")
    center_window(new_root, 500, 350)

    def returnWindow():
        new_root.destroy()
        mainWindow()
    
    def buttonPressed(text):
        if text == "Avançado":
            advancedWindow(name)
        elif text == "Turnos":
            turnosWindow(name)
        elif text == "Matérias":
            materiaWindow(name)

    main_frame = tk.Frame(new_root)
    main_frame.pack(expand=True)

    btn_labels = ["Avançado", "Turnos", "Matérias", "Botão 4", "Botão 5", "Botão 6"]
    buttons = []

    button_grid = tk.Frame(main_frame)
    button_grid.pack(pady=20)

    for i in range(6):
        btn = tk.Button(button_grid, text=btn_labels[i], width=12, height=2, command=lambda text=btn_labels[i]:buttonPressed(text))
        btn.grid(row=i // 3, column=i % 3, padx=10, pady=10)
        buttons.append(btn)

    bottom_frame = tk.Frame(new_root)
    bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)

    btn_voltar = tk.Button(bottom_frame, text="Return", command=returnWindow, width=10)
    btn_voltar.pack(side=tk.LEFT, padx=20)

    btn_proximo = tk.Button(bottom_frame, text="Next", command=returnWindow, width=10)
    btn_proximo.pack(side=tk.RIGHT, padx=20)

    new_root.mainloop()

def saveWindow(num):
    new_root = tk.Tk()
    new_root.title("Grade generator/Tela de criação de save")
    center_window(new_root, 500, 350)

    def getText():
        user_input = text_area.get("1.0", tk.END).strip()
        if user_input != "":
            data = []
            with open('config.json', 'r') as file:
                data = json.load(file)
            data['files'][num] = user_input
            data[user_input] = {}
            with open("config.json", "w") as file:
                json.dump(data, file, indent=4)
            new_root.destroy()
            savedWindow(user_input)
        else:
            label_bottom.config(text="Escreva um nome")
    def returnWindow():
        new_root.destroy()
        mainWindow()

    label_top = tk.Label(new_root, text="Nome do arquivo")
    label_top.pack(pady=(100,5))
    
    text_area = tk.Text(new_root, height=1, width=16)
    text_area.pack(pady=5)
    
    label_bottom = tk.Label(new_root, text="")
    label_bottom.pack(pady=5)
    
    button_frame = tk.Frame(new_root)
    button_frame.pack(fill=tk.BOTH, expand=True)
    
    btn_voltar = tk.Button(button_frame, text="Return", command=returnWindow)
    btn_voltar.pack(side=tk.LEFT, padx=10, pady=10, anchor="sw")
    
    btn_proximo = tk.Button(button_frame, text="Next", command=getText)
    btn_proximo.pack(side=tk.RIGHT, padx=10, pady=10, anchor="se")
    
    new_root.mainloop()


def on_button_click(button_number, case, root):
    root.destroy()
    if case:
        with open("config.json", "r") as file:
            data = json.load(file)
            savedWindow(data["files"][button_number])
    else:
        saveWindow(button_number)

def mainWindow():
    root = tk.Tk()
    root.title("Grade generator")
    center_window(root, 500, 350)

    frame = tk.Frame(root)
    frame.pack(expand=True)

    btns = []

    with open("config.json", "r") as file:
        data = json.load(file)
        for i in range(len(data["files"])):
            if data["files"][i] == "":
                btn = tk.Button(frame, text=f'Save {i}\n+', command=lambda num=i: on_button_click(num, False, root))
            else:
                btn = tk.Button(frame, text=data["files"][i], command=lambda num=i: on_button_click(num, True, root))
            btn.grid(row=0, column=i, padx=10)
    root.mainloop()
mainWindow()

tk.mainloop()

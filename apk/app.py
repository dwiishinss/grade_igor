import tkinter as tk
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

def advancedWindow(name):
    with open("config.json", "r") as file:
        data = json.load(file)
        if "advanced" not in data[name]:
            advanced = [-1]*2
            data[name]["advanced"] = advanced
        else:
            advanced = data[name]["advanced"]
            while len(advanced) != 2:
                advanced.append(-1)
    new_root = tk.Tk()
    new_root.title("Grade generator/Advanced configuration screen")
    center_window(new_root, 500, 350)

    def returnWindow():
        new_root.destroy()
        return False
    def save():
        user_input_min = text_area_min.get("1.0", tk.END).strip()
        user_input_max = text_area_max.get("1.0", tk.END).strip()
        advanced[0] = int(user_input_min) if user_input_min!="" else -1
        advanced[1] = int(user_input_max) if user_input_max!="" else -1
        with open("config.json", "r") as file:
            data = json.load(file)
        data[name]["advanced"] = advanced
        with open("config.json", "w") as file:
            json.dump(data, file, indent=4)
        new_root.destroy()
        return True
    def setMinMax():
        advanced[0] = -1
        advanced[1] = -1
        text_area_min.delete("1.0", "2.0")
        text_area_max.delete("1.0", "2.0")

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

    bottom_frame = tk.Frame(new_root)
    bottom_frame.pack(fill=tk.X, side=tk.BOTTOM, pady=10)

    btn_voltar = tk.Button(bottom_frame, text="Return", command=returnWindow, width=10)
    btn_voltar.pack(side=tk.LEFT, padx=20)

    btn_proximo = tk.Button(bottom_frame, text="Save", command=save, width=10)
    btn_proximo.pack(side=tk.RIGHT, padx=20)

    new_root.mainloop()

def savedWindow(name):
    new_root = tk.Tk()
    new_root.title("Grade generator/Configuration screen")
    center_window(new_root, 500, 350)

    def returnWindow():
        new_root.destroy()
        mainWindow()
    
    def buttonPressed(text):
        if text == "Advanced":
            result = advancedWindow(name)

    main_frame = tk.Frame(new_root)
    main_frame.pack(expand=True)

    btn_labels = ["Advanced", "Period", "Botão 3", "Botão 4", "Botão 5", "Botão 6"]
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
    new_root.title("Grade generator/Create save scream")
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
            label_bottom.config(text="Write a name")
    def returnWindow():
        new_root.destroy()
        mainWindow()

    label_top = tk.Label(new_root, text="Arquive name")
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

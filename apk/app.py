import tkinter as tk
from tkinter import ttk
import os
import json

if os.path.exists("configure.json") == False:
    with open('configure.json', 'w') as file:
        json.dump({"files":["","",""]}, file, indent=4)

def center_window(win, width=400, height=300):
    screen_width = win.winfo_screenwidth()  # Largura da tela
    screen_height = win.winfo_screenheight()  # Altura da tela
    
    x = (screen_width // 2) - (width // 2)  # Posição X centralizada
    y = (screen_height // 2) - (height // 2)  # Posição Y centralizada
    
    win.geometry(f"{width}x{height}+{x}+{y}")  # Define tamanho e posição

def mainWindow():
    root = tk.Tk()
    root.title("Grade generator")
    center_window(root, 500, 350)

    frame = tk.Frame(root)
    frame.pack(expand=True)

    root.mainloop()
mainWindow()

tk.mainloop()

import tkinter as tk
from tkinter import ttk
import os
import json

if os.path.exists("save.json") == False:
    with open('save.json', 'w') as file:
        json.dump([], file, indent=4)

def setProfessor():
    for i in frames:
        i.forget()
    professorFrame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)
def setMaterias():
    for i in frames:
        i.forget()
    materiasFrame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)
    

window = tk.Tk()
frames = []

mainFrame = tk.Frame(master=window, bg="blue")
mainFrame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

selectionFrame = tk.Frame(master=mainFrame, height=50)
selectionFrame.pack(fill=tk.X, side=tk.TOP)

professorButton = tk.Button(master=selectionFrame, text="Professores", command=setProfessor)
professorButton.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)
materiasButton = tk.Button(master=selectionFrame, text="Matérias", command=setMaterias)
materiasButton.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

professorFrame = tk.Frame(master=mainFrame, bg="white", height=200, width=120)
professorFrame.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)
frames.append(professorFrame)
materiasFrame = tk.Frame(master=mainFrame, bg="black", height=200, width=120)
frames.append(materiasFrame)

# selectionFrame.forget()

# selectionFrame.pack(fill=tk.X, side=tk.TOP)

window.mainloop()
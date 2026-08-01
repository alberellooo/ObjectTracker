"""
Questo codice si usa all'inizio per chiedere quale oggetto si vuole cercare.
"""
import yolo
import tkinter as tk
from tkinter import ttk

def ask_object(model): # crea la finestra per scegliere cosa cercare
    root = tk.Tk()
    root.title("ObjectTracker")
    root.geometry("300x150")
    objects = list(model.names.values()) # restituisce una lista degli oggetti che YOLO riconosce
    target = tk.StringVar() # dico a tkinter di creare una variabile dove salvare cosa sceglierò
    combo = ttk.Combobox(
        root,
        values=objects,
        textvariable=target, # collego la scelta alla variabile target (altrimenti quando faccio root.destroy si perde)
        state="readonly"
    )
    combo.current(0) # seleziona già un'opzione di default
    combo.pack(pady=20) # pady aggiunge spazio vuoto nella finestra
    button = tk.Button(
        root,
        text="Confirm",
        command=root.destroy
    )
    button.pack()
    root.mainloop()
    return target.get()

if __name__ == "__main__":
    model = yolo.initialize_YOLO()
    target = ask_object(model)
    print(target)
"""
Questo codice si usa all'inizio per chiedere quale oggetto si vuole cercare.
"""
import yolo
import tkinter as tk
from tkinter import ttk

def ask_object(model):
    """Crea la finestra per scegliere cosa cercare
    
    :param model: modello YOLO
    
    :return str: il nome dell'oggetto da cercare
    """
    root = tk.Tk()
    root.title("ObjectTracker")
    root.geometry("300x150")
    objects = sorted(list(model.names.values())) 	# restituisce una lista degli oggetti che YOLO riconosce
    target = tk.StringVar() 						# crea una variabile dove salvare cosa verrà scelto
    list_target = ttk.Combobox(
        root,
        values=objects,
        textvariable=target, 						# collego la scelta alla variabile target (altrimenti quando faccio root.destroy si perde)
        state="readonly"
    )
    list_target.set("person") 						# seleziona già un'opzione di default
    list_target.pack(pady=20) 						# pady aggiunge spazio vuoto nella finestra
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
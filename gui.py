"""
Questo codice serve a creare una finestra usando Tkinter per mostrare i risultati del tracking.
Nella finestra sono presenti il soggetto del tracking, la cattura video e la posizione.
"""

import tkinter as tk

def initialize(): # crea la finestra
    root = tk.Tk()
    root.title("ObjectTracker") # nome
    root.geometry("800x600") # dimensioni
    return root

def config(root): # distribuisce lo spazio nella finestra
    root.rowconfigure(0, weight=1)  # dati
    root.rowconfigure(1, weight=5)  # video
    root.rowconfigure(2, weight=1)  # posizione
    root.columnconfigure(0, weight=1)

def frames(root): # crea le tre zone predefinite da config()
    data_frame = tk.Frame(root)     # dati
    video_frame = tk.Frame(root)    # video
    position_frame = tk.Frame(root) # posizione
    data_frame.grid(row=0, column=0, sticky="nsew") # nsew riempe tutto lo spazio possibile
    video_frame.grid(row=1, column=0, sticky="nsew")
    position_frame.grid(row=2, column=0, sticky="nsew")
    return data_frame, video_frame, position_frame

def data_zone(data_frame): # aggiunge i dati (target = cosa cerca; status = se lo trova nel frame; confidence = certezza nel riconoscerlo)
    target_label = tk.Label(
        data_frame,
        text="Target: person",
        font=("Arial", 16)
    )
    status_label = tk.Label(
        data_frame,
        text="Status: Searching...",
        font=("Arial", 16)
    )
    confidence_label = tk.Label(
        data_frame,
        text="Confidence: --",
        font=("Arial", 16)
    )
    target_label.pack() # .pack() lo mette nella finestra
    status_label.pack()
    confidence_label.pack()
    return target_label,status_label, confidence_label

def video_zone(video_frame): # aggiunge la cattura video
    video_canvas = tk.Canvas(
        video_frame,
        bg="black"
    )
    video_canvas.pack(fill="both", expand=True) # riempie tutto lo spazio

def position_zone(position_frame): # aggiunge la posizione di target
    position_label = tk.Label(
        position_frame,
        text="CENTER",
        font=("Arial", 40)
    )
    position_label.pack(expand=True)

if __name__ == "__main__":
    root = initialize()
    config(root)
    data_frame, video_frame, position_frame = frames(root)
    target_label, status_label, confidence_label = data_zone(data_frame)
    video_zone(video_frame)
    position_zone(position_frame)
    
    root.mainloop()
"""
Questo codice dice al robot la direzione da seguire in base a dove si trova il gatto nella scena.
La funzione ritorna -1 (LEFT), 0 (FORWARD) o 1 (RIGHT) e il file del robot penserà a tradurlo in movimenti.
"""

import camera, yolo, show_result, question
import cv2, numpy

def check_obj(frame:numpy.ndarray, everything:list, target:str) -> int:
    """
    Controlla se il target è presente nel frame e, se c'è, dice dove si trova.

    Chiede il frame, cosa ha trovato YOLO e il target.

    Ritorna se c'è e l'eventuale posizione approssimativa (LEFT, CENTER o RIGHT).
    """
    exist = False
    for el in everything:
        if el["name"] == target:
            exist = True
            width, height = camera.dimension(frame)
            lline, rline = camera.draw_lines(frame, width, height, draw=False)
            x1, y1, x2, y2 = el["box"]
            center = (int((x1 + x2) / 2), int((y1 + y2) / 2))
            if center[0] < lline:
                pos_obj = -1
            elif center[0] > lline and center[0] < rline:
                pos_obj = 0
            else:
                pos_obj = 1
    if not exist: # in caso non trova target
        pos_obj = 2
    return pos_obj

def show_direction(frame:numpy.ndarray, pos_obj:int, width:int, height:int):
    """
    Scrive RIGHT, CENTER o RIGHT in basso al centro della finestra se target c'è, altrimenti NOT PRESENT.

    Chiede il frame, la posizione di target e l'altezza del frame (l'altezza è calcolata verso il basso quindi mi serve il valore massimo).
    """
    if pos_obj == -1:
        text = "LEFT"
    elif pos_obj == 0:
        text = "CENTER"
    elif pos_obj == 1:
        text = "RIGHT"
    elif pos_obj == 2:
        text = "NOT PRESENT"
    text_props = {"font": cv2.FONT_HERSHEY_SIMPLEX, "scale": 1.5, "thickness": 3}
    (text_props["text_width"], text_props["text_height"]), _ = cv2.getTextSize( # calcola dimensioni testo
        text,
        text_props["font"],
        text_props["scale"],
        text_props["thickness"]
    )
    cv2.putText( # bordo
        frame,
        text,
        ((width - text_props["text_width"])//2, height-30), # al centro in basso
        text_props["font"],
        text_props["scale"],
        (255,255,255),
        text_props["thickness"] + 5
    )
    cv2.putText( # testo
        frame,
        text,
        ((width - text_props["text_width"])//2, height-30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0,0,0),
        3
    )

if __name__ == "__main__":
    canale = camera.initialize_camera()                                     # fa partire videocamera
    check, frame = camera.read_frame(canale)                                # restituisce il frame
    width, height = camera.dimension(frame)                                 # calcola dimensioni frame
    model = yolo.initialize_YOLO()                                          # carica il modello YOLO
    target = question.ask_object(model)                                     # chiede cosa si vuole cercare
    while True:
        check, frame = camera.read_frame(canale)                            # restituisce il frame
        results = yolo.get_results(model, frame)                            # restituisce tutti i dati di YOLO per quel frame
        everything = yolo.sort_results(model, results)                      # organizza results
        show_result.draw_rectangles_and_names(frame, everything, target)    # disegna il rettangolo attorno al target
        pos_obj = check_obj(frame, everything, target)                      # dice la posizione approssimativa del target
        show_direction(frame, pos_obj, width, height)                       # scrive la posizione nel frame
        camera.output_camera(frame)                                         # mostra il frame

        if camera.quit(key_to_stop="q"):                                    # ferma il codice
            break
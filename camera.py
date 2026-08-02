"""
Cattura frame da una scheda di acquisizione video e li elabora.
Il risultato finale sarà il frame diviso in 3 parti.
I segmenti, rispetto alla larghezza del frame, occupano:
- ai lati 40%
- al centro 20%
Lo scopo è di dare i riferimenti per dire dove si trova il target.
"""

import cv2, numpy # numpy lo uso per definire tipologia variabile di frame

def initialize_camera(cam:int=0) -> cv2.VideoCapture: 
    """
    Dice quale videocamera prendere.

    Chiede quale sorgente prendere.

    Ritorna il canale.
    """
    channel = cv2.VideoCapture(cam)
    return channel

def read_frame(channel:cv2.VideoCapture) -> tuple[int, numpy.ndarray]:
    """
    Legge i frame del canale

    Chiede il canale.

    Ritorna se il frame è stato catturato e il frame.
    """
    check, frame = channel.read()
    return check, frame

def dimension(frame:numpy.ndarray) -> tuple[int, int]:
    """
    Calcola le dimensioni in pixel del frame.

    Chiede il frame.

    Ritorna altezza e larghezza.
    """
    height, width = frame.shape[:2] # il terzo elemento è channel che ritorna il numero di canali colore ma a me non serve
    return width, height

def draw_lines(frame:numpy.ndarray, width:int, height:int, draw:bool) -> tuple[int, int]:
    """
    Calcola le posizioni delle linee che dividono lo schermo.
    
    Chiede il frame, la larghezza e l'altezza del frame e se si devono disegnare le linee.
    
    Ritorna la lunghezza di dove si trovano le due linee rispetto alla lunghezza del frame.
    """
    width_first_line = int(40/100*width)
    width_second_line = int(60/100*width)
    if draw: # ho aggiunto draw come variabile perché quando uso la funzione su direction.py non voglio che disegni le linee sul frame ma qui sì
        cv2.line(frame, (width_first_line, width), (width_first_line, 0), (0, 0, 0), 5) # linea sx
        cv2.line(frame, (width_second_line, height), (width_second_line, 0), (0, 0, 0), 5) # linea dx 
    return width_first_line, width_second_line

def output_camera(frame:numpy.ndarray):
    """
    Mostra il frame.

    Chiede il frame.
    """
    cv2.namedWindow("output", cv2.WINDOW_NORMAL)
    cv2.imshow("output", frame)

def quit() -> bool:
    """
    Mostra il frame per 30 frame e intanto controlla se chiudo la finestra.
    
    Ritorna True se ho chiuso la finestra.
    """
    cv2.waitKey(30)
    if cv2.getWindowProperty("output", cv2.WND_PROP_VISIBLE) == 0: # controlla se ho chiuso la finestra
        cv2.destroyAllWindows() # chiude tutte le finestre del codice aperte
        return True

# |---------------------------------- ||| TEST ||| ----------------------------------|
def test_circle(frame:numpy.ndarray, width:int, height:int):
    """
    TEST: disegna un cerchio al centro del frame.

    Chiede il frame e la larghezza e l'altezza del frame.
    """
    settings = {
        "center": (int(width/2), int(height/2)),
        "radius": 10,
        "color": (0, 0, 0),
        "thickness": -1 
    }
    cv2.circle(frame, settings["center"], settings["radius"], settings["color"], settings["thickness"])

def test_rectangle(frame:numpy.ndarray):
    """
    TEST: disegna un rettangolo.

    Chiede il frame.
    """
    settings = {
        "point1": (100, 400),
        "point2": (300, 300),
        "color": (0, 0, 0),
        "thickness": 2
    }
    cv2.rectangle(frame, settings["point1"], settings["point2"], settings["color"], settings["thickness"])

# |---------------------------------- ||| FINE TEST ||| ----------------------------------|

if __name__ == "__main__":
    
    channel = initialize_camera()                                                           # fa partire videocamera
    
    while True:
        check, frame = read_frame(channel)                                                  # ritorna il frame

        if check:
            width, height = dimension(frame)                                                # calcola dimensioni
            print("Frame catturato. Dimensioni:", str(width), "x", str(height))
        else:
            print("Frame perso")
        
        width_first_line, width_second_line = draw_lines(frame, width, height, draw=True)   # disegna linee

        test_circle(frame, width, height, width_first_line, width_second_line)              # TEST cerchio

        test_rectangle(frame, width_first_line, width_second_line)                          # TEST rettangolo

        output_camera(frame)                                                                # mostra frame

        if quit():                                                                          # termina codice
             break
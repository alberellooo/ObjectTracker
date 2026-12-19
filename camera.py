"""
Cattura frame da una scheda di acquisizione video e li elabora.
Il risultato finale sarà il frame diviso in 3 parti.
I segmenti, rispetto alla larghezza del frame, occupano:
- ai lati 40%
- al centro 20%
Lo scopo è di dare i riferimenti per dire dove si trova il target.
"""

import cv2, numpy 																			# numpy lo uso per definire tipologia variabile di frame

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
    height, width = frame.shape[:2] 														# il terzo elemento è channel che ritorna il numero di canali colore ma a me non serve
    return width, height

def draw_lines(frame:numpy.ndarray, width:int, height:int) -> tuple[int, int]:
    """
    Calcola le posizioni delle linee che dividono lo schermo.
    
    Chiede il frame, la larghezza e l'altezza del frame e se si devono disegnare le linee.
    
    Ritorna la lunghezza di dove si trovano le due linee rispetto alla lunghezza del frame.
    """
    width_first_line = int(40/100*width)
    width_second_line = int(60/100*width)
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
    Controlla se chiudo la finestra.
    
    Ritorna True se ho chiuso la finestra.
    """
    cv2.waitKey(30)
    if cv2.getWindowProperty("output", cv2.WND_PROP_VISIBLE) == 0:							# controlla se ho chiuso la finestra
        cv2.destroyAllWindows() 															# chiude tutte le finestre del codice aperte
        return True

if __name__ == "__main__":
    
    channel = initialize_camera()                                                           # fa partire videocamera
    
    while True:
        check, frame = read_frame(channel)                                                  # ritorna il frame

        if check:
            width, height = dimension(frame)												# calcola dimensioni
            print("Frame catturato. Dimensioni:", str(width), "x", str(height))
        else:
            print("Frame perso")

        output_camera(frame)																# mostra frame

        if quit():                                                                          # termina codice
             break
"""
Cattura frame da una scheda di acquisizione video e li elabora.
Il risultato finale sarà il frame diviso in 3 parti.
I segmenti, rispetto alla larghezza del frame, occupano:
- ai lati 40%
- al centro 20%
Lo scopo è di dare i riferimenti per dire dove si trova il target.
"""

import cv2, numpy

def initialize_camera(cam:int=0) -> cv2.VideoCapture: 
	"""Inizializza lo strumento di cattura video.

	:param int cam: opzionale - quale sorgente usare (0 = fotocamera principale (default))
	
    :return cv2.VideoCapture: il canale della cattura 
	"""
	channel = cv2.VideoCapture(cam)
	return channel

def calcola_dimensioni(frame:numpy.ndarray) -> tuple[int, int]:
	"""Calcola le dimensioni in pixel del frame.
    
	:param numpy.ndarray frame: frame catturato

	:return tuple[int, int]: larghezza e altezza
	"""
	height, width = frame.shape[:2] # il terzo elemento ritorna il numero di canali colore (non serve)
	return width, height

def lines_position(width:int, height:int) -> tuple[float, float]:
    """Calcola le posizioni delle linee che dividono lo schermo.
    
    :param numpy.ndarray frame: frame catturato
    :param int width: larghezza del frame
    :param int height: altezza del frame
    
    :return tuple[int, int]: lunghezza di dove si trovano le due linee rispetto alla lunghezza del frame
    """

    return 40/100*width, 60/100*width

def output_camera(frame:numpy.ndarray):
    """Mostra il frame.

    :param numpy.ndarray frame: frame catturato
    """
    cv2.namedWindow("output", cv2.WINDOW_NORMAL)
    cv2.imshow("output", frame)

def quit() -> bool:
    """Controlla se la finestra viene chiusa.
    
	:return boolean: True se la finestra viene chiusa
    """
    cv2.waitKey(30)
    if cv2.getWindowProperty("output", cv2.WND_PROP_VISIBLE) == 0:		# controlla se ho chiuso la finestra
        cv2.destroyAllWindows()										# chiude tutte le finestre del codice aperte
        return True

if __name__ == "__main__":
    
    channel = initialize_camera()                                                           # fa partire videocamera
    
    while True:
        check, frame = channel.read()														# ritorna il frame

        if check:
            width, height = calcola_dimensioni(frame)										# calcola dimensioni
            print("Frame catturato. Dimensioni:", str(width), "x", str(height))
        else:
            print("Frame perso")

        output_camera(frame)																# mostra frame

        if quit():                                                                          # termina codice
             break
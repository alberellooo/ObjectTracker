# ObjectTracker

![Visual Studio Code](https://img.shields.io/badge/Visual%20Studio%20Code-0078d7.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)
![ChatGPT](https://img.shields.io/badge/chatGPT-74aa9c?style=for-the-badge&logo=openai&logoColor=white)
![Cline](https://img.shields.io/badge/Cline-1000?style=for-the-badge&logo=Cline&logoColor=fafafa&labelColor=17171c&color=17171c)

**📄 Versione inglese: [README_EN.md](README_EN.md)**

ObjectTracker è un'applicazione di rilevamento e localizzazione di oggetti in tempo reale, costruita con Python, OpenCV e YOLOv8 Nano. Cattura video dalla webcam, permette all'utente di selezionare quale oggetto tracciare tramite un menu a tendina, lo rileva con YOLO e determina se l'oggetto si trova a **sinistra**, al **centro** o a **destra** della vista della telecamera.

---

## Come funziona

1. L'applicazione apre una **finestra GUI Tkinter** dove l'utente seleziona quale oggetto tracciare da un menu a tendina contenente tutte le 80 classi COCO (person, cat, dog, car, ecc.).
2. Dopo aver cliccato **"Confirm"**, la webcam si apre e il modello YOLOv8 Nano viene caricato.
3. Ogni 10 frame, YOLO esegue il rilevamento degli oggetti sul frame corrente.
4. Tutti gli oggetti rilevati vengono strutturati in una lista (bounding box, nome classe, confidence).
5. L'applicazione verifica se l'**oggetto target selezionato** è stato rilevato.
6. Se trovato, viene calcolato il centro del bounding box e confrontato con due linee verticali che dividono il frame in tre aree:
   - **Sinistra** (0–40% della larghezza)
   - **Centro** (40–60% della larghezza)
   - **Destra** (60–100% della larghezza)
7. La direzione viene mostrata come testo sul frame video: `LEFT`, `CENTER`, `RIGHT` o `NOT PRESENT`.
8. I bounding box con nomi delle classi e confidence vengono disegnati **solo per l'oggetto target selezionato**.
9. Il flusso video viene mostrato in una finestra OpenCV.

---

## Struttura del progetto

```text
ObjectTracker/
│
├── main.py           # Entry point dell'applicazione. Inizializza camera e YOLO,
│                     # chiede all'utente di selezionare l'oggetto target,
│                     # esegue il loop di detection, mostra i risultati.
│
├── camera.py         # Gestione telecamera: inizializzazione, lettura frame,
│                     # disegno linee di divisione (40%/60%), output video,
│                     # gestione uscita. Contiene anche funzioni di test.
│
├── yolo.py           # Inizializzazione modello YOLOv8 Nano, detection
│                     # oggetti e parsing risultati in lista di dizionari.
│
├── direction.py      # Verifica se l'oggetto target è rilevato, calcola
│                     # il centro, determina la posizione (LEFT/CENTER/RIGHT)
│                     # e mostra il testo della direzione sul frame.
│
├── show_result.py    # Disegna bounding box, nomi delle classi e confidence
│                     # sul frame (solo per l'oggetto target selezionato).
│
├── question.py       # GUI Tkinter: menu a tendina per selezionare quale
│                     # oggetto tracciare tra le 80 classi COCO.
│
├── colors.py         # Mappa dei colori per ognuna delle 80 classi COCO.
│
├── requirements.txt  # Dipendenze del progetto.
│
├── .gitignore        # File ignorati da Git.
│
└── README.md         # Questo file.
```

---

## Logica di detection

Il frame è diviso da due linee verticali al **40%** e **60%** della larghezza dell'immagine:

```bash
|  LEFT (40%)  | CENTER (20%) |  RIGHT (40%)  |
```

Il centro del bounding box dell'oggetto rilevato viene confrontato con queste linee per determinarne la posizione.

| Valore di ritorno | Significato |
| --- | --- |
| `-1` | LEFT (sinistra) |
| `0` | CENTER (centro) |
| `1` | RIGHT (destra) |
| `2` | NOT PRESENT (oggetto non trovato) |

---

## Tecnologie

- **Python 3.8+**
- **OpenCV** — Cattura video, elaborazione frame e display
- **Ultralytics YOLOv8 Nano** — Rilevamento oggetti
- **Tkinter** — GUI per selezione oggetto (incluso in Python, nessuna installazione extra)
- **NumPy** — Operazioni numeriche

---

## Prerequisiti

- **Python 3.8+** installato sul sistema
- Una **webcam** funzionante
- Connessione a internet al primo avvio (per il download automatico del modello YOLOv8 Nano, ~6MB)

---

## Installazione

```bash
git clone https://github.com/alberellooo/ObjectTracker.git
cd ObjectTracker
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

pip install -r requirements.txt
```

> **Nota:** Al primo avvio, Ultralytics scaricherà automaticamente il file `yolov8n.pt` (~6MB) nella directory del progetto. È necessaria una connessione internet.

---

## Utilizzo

```bash
python main.py
```

1. Si apre una finestra GUI — seleziona l'oggetto da tracciare dal menu a tendina.
2. Clicca **"Confirm"** per avviare.
3. Appare il feed della webcam con bounding box e testo della direzione.
4. Clicca il pulsante **X** per uscire.

---

## Oggetti supportati

L'applicazione supporta tutte le 80 classi di oggetti del dataset COCO di YOLOv8, tra cui:

- Person, bicycle, car, motorcycle, bus, train, truck, boat
- Cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe
- Bottle, cup, fork, knife, spoon, bowl, banana, apple, sandwich
- Chair, couch, bed, dining table, toilet, tv, laptop, cell phone
- ...e molti altri

La lista completa viene caricata dinamicamente dal modello YOLO a runtime.

---

*ChatGPT è stato utilizzato come strumento di supporto durante lo sviluppo del progetto, aiutando a progettare, comprendere e migliorare il codice senza sostituirsi al processo di sviluppo principale.*

*README creato con [Cline](https://github.com/cline/cline)*

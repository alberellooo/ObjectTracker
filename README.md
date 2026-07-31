# ObjectTracker

ObjectTracker is a real-time object detection application built with Python, OpenCV, and YOLOv8 Nano. It captures video from a webcam, detects objects using YOLO, and determines whether a detected cat is located on the **left**, **center**, or **right** side of the camera view.

---

## How it works

1. The application opens the webcam and loads the YOLOv8 Nano model.
2. YOLO performs object detection every 10 frames.
3. All detected objects are parsed into a structured list (bounding box, class name, confidence).
4. The application checks if a **cat** is detected among the objects.
5. If a cat is found, its center is calculated and compared against two vertical lines that divide the frame into three areas:
   - **Left** (0–40% of width)
   - **Center** (40–60% of width)
   - **Right** (60–100% of width)
6. The result is printed to the console: `-1` (LEFT), `0` (FORWARD/CENTER), `1` (RIGHT), or `None` (no cat).
7. Bounding boxes with class names and confidence scores are drawn on every frame.
8. The video feed is displayed in an OpenCV window.

---

## Project structure

```text
ObjectTracker/
│
├── main.py           # Application entry point. Initializes camera and YOLO,
│                     # runs the detection loop, prints cat position.
│
├── camera.py         # Camera management: initialize, read frames, draw
│                     # dividing lines, display output, and quit handler.
│
├── yolo.py           # YOLOv8 model initialization, object detection,
│                     # and result parsing into a list of dictionaries.
│
├── direction.py      # Checks if a cat is detected, calculates its center,
│                     # and determines its position (LEFT/CENTER/RIGHT).
│
├── show_result.py    # Draws bounding boxes, class names, and confidence
│                     # scores on the frame with colored backgrounds.
│
├── colors.py         # Color mapping for each of the 80 COCO classes.
│
├── requirements.txt  # Project dependencies.
│
├── .gitignore        # Git ignored files.
│
└── README.md         # This file.
```

---

## Detection logic

The frame is divided by two vertical lines at **40%** and **60%** of the image width:

```bash
|  LEFT (40%)  | CENTER (20%) |  RIGHT (40%)  |
```

The center of the detected cat's bounding box is compared to these lines to determine its position.

---

## Technologies

- **Python 3.8+**
- **OpenCV** — Video capture and display
- **Ultralytics YOLOv8 Nano** — Object detection
- **NumPy** — Numerical operations

---

## Installation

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

---

## Usage

```bash
python main.py
```

- Press **`q`** or click the **X** button to exit.
- Detected cat position is printed to the console.

---

## Notes

- The application currently only tracks **cats** (hardcoded in `direction.py`).
- YOLO detects all 80 COCO classes, but the direction logic filters for `"cat"`.
- The webcam is accessed at index `0` (default).

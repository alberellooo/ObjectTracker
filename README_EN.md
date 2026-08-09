# ObjectTracker

![Visual Studio Code](https://img.shields.io/badge/Visual%20Studio%20Code-0078d7.svg?style=for-the-badge&logo=visual-studio-code&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![GitHub](https://img.shields.io/badge/github-%23121011.svg?style=for-the-badge&logo=github&logoColor=white)
![ChatGPT](https://img.shields.io/badge/chatGPT-74aa9c?style=for-the-badge&logo=openai&logoColor=white)
![Cline](https://img.shields.io/badge/Cline-1000?style=for-the-badge&logo=Cline&logoColor=fafafa&labelColor=17171c&color=17171c)

**📄 Italian version: [README.md](README.md)**

ObjectTracker is a real-time object detection and localization application built with Python, OpenCV, and YOLOv8 Nano. It captures video from a webcam, lets the user select which object to track via a GUI dropdown, detects it using YOLO, and determines whether the object is located on the **left**, **center**, or **right** side of the camera view.

---

## How it works

1. The application opens a **Tkinter GUI window** where the user selects which object to track from a dropdown containing all 80 COCO classes (person, cat, dog, car, etc.).
2. After clicking **"Confirm"**, the webcam opens and the YOLOv8 Nano model is loaded.
3. Every 10 frames, YOLO performs object detection on the current frame.
4. All detected objects are parsed into a structured list (bounding box, class name, confidence).
5. The application checks if the **selected target object** is detected.
6. If found, its bounding box center is calculated and compared against two vertical lines that divide the frame into three areas:
   - **Left** (0–40% of width)
   - **Center** (40–60% of width)
   - **Right** (60–100% of width)
7. The direction is displayed as text on the video frame: `LEFT`, `CENTER`, `RIGHT`, or `NOT PRESENT`.
8. Bounding boxes with class names and confidence scores are drawn **only for the selected target object**.
9. The video feed is displayed in an OpenCV window.

---

## Project structure

```text
ObjectTracker/
│
├── main.py           # Application entry point. Initializes camera and YOLO,
│                     # asks user to select target object, runs the detection
│                     # loop, displays results.
│
├── camera.py         # Camera management: initialize, read frames, draw
│                     # dividing lines (40%/60%), display output, quit handler.
│                     # Also contains test functions for circle and rectangle.
│
├── yolo.py           # YOLOv8 Nano model initialization, object detection,
│                     # and result parsing into a list of dictionaries.
│
├── direction.py      # Checks if the target object is detected, calculates
│                     # its center, determines position (LEFT/CENTER/RIGHT),
│                     # and displays the direction text on the frame.
│
├── show_result.py    # Draws bounding boxes, class names, and confidence
│                     # scores on the frame (only for the selected target).
│
├── question.py       # Tkinter GUI: dropdown menu to select which object
│                     # to track from the 80 COCO classes.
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

The center of the detected object's bounding box is compared to these lines to determine its position.

| Return value | Meaning |
| --- | --- |
| `-1` | LEFT |
| `0` | CENTER |
| `1` | RIGHT |
| `2` | NOT PRESENT (object not found) |

---

## Technologies

- **Python 3.8+**
- **OpenCV** — Video capture, frame processing, and display
- **Ultralytics YOLOv8 Nano** — Object detection
- **Tkinter** — GUI for object selection (built into Python, no extra install)
- **NumPy** — Numerical operations

---

## Prerequisites

- **Python 3.8+** installed on your system
- A working **webcam**
- Internet connection on first run (to auto-download the YOLOv8 Nano model, ~6MB)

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

> **Note:** On first run, Ultralytics will automatically download the `yolov8n.pt` file (~6MB) into the project directory. An internet connection is required.

---

## Usage

```bash
python main.py
```

1. A GUI window opens — select the object to track from the dropdown.
2. Click **"Confirm"** to start.
3. The webcam feed appears with bounding boxes and direction text.
4. Click the **X** button to exit.

---

## Supported objects

The application supports all 80 object classes from the YOLOv8 COCO dataset, including:

- Person, bicycle, car, motorcycle, bus, train, truck, boat
- Cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe
- Bottle, cup, fork, knife, spoon, bowl, banana, apple, sandwich
- Chair, couch, bed, dining table, toilet, tv, laptop, cell phone
- ...and many more

The full list is dynamically loaded from the YOLO model at runtime.

---

*ChatGPT was used as a support tool during project development, helping to design, understand, and improve the code without replacing the main development process.*

*README created with [Cline](https://github.com/cline/cline)*

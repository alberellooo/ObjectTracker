# ObjectTracker

ObjectTracker is a real-time object detection and localization application built with Python, OpenCV, and YOLOv8.

The program allows the user to select any object supported by the YOLO model (person, cat, dog, car, bottle, etc.). It then processes a live video stream, detects the selected object, and determines whether it is located on the **left**, **center**, or **right** side of the camera view.

This project was designed as a modular computer vision application and serves as a foundation for future robotics and automation projects.

---

## Features

- Live video capture (USB webcam or IP camera)
- Real-time object detection using YOLOv8 Nano
- User-selectable target object
- Object localization (Left / Center / Right)
- Bounding boxes with labels and confidence scores
- Unique color assigned to each detected class
- Modular architecture for easy extension

---

## Supported Objects

The application supports all object classes available in the default YOLOv8 COCO model (80 classes), including:

- Person
- Bicycle
- Car
- Motorcycle
- Bus
- Train
- Cat
- Dog
- Horse
- Bird
- Bottle
- Chair
- Laptop
- Cell Phone
- TV
- ...and many more.

---

## Project Structure

```
VisionTracker/
│
├── main.py              # Application entry point
├── camera.py            # Camera management
├── detector.py          # YOLO inference
├── direction.py         # Object position calculation
├── show_result.py       # Drawing bounding boxes and labels
├── colors.py            # Color mapping for classes
├── requirements.txt
└── README.md
```

---

## How It Works

1. Start the application.
2. Select the object to detect.
3. The camera captures live frames.
4. YOLO detects every visible object.
5. The application filters the selected class.
6. The object's center is calculated.
7. The object is classified as:

- LEFT
- CENTER
- RIGHT

8. The result is displayed in real time.

---

## Technologies

- Python
- OpenCV
- Ultralytics YOLOv8 Nano
- NumPy

---

## Installation

Clone the repository:

```bash
git clone https://github.com/alberellooo/ObjectTracker.git
cd VisionTracker
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

---

## Future Improvements

- Multi-object tracking
- Object persistence between frames
- Robot integration
- ROS2 support
- Webots simulation
- Performance optimizations for embedded devices
- Custom YOLO models

---

## License

This project is released under the MIT License.

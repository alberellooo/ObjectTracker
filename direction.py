"""
Questo codice dice al robot la direzione da seguire in base a dove si trova il gatto nella scena.
La funzione ritorna -1 (LEFT), 0 (FORWARD) o 1 (RIGHT) e il file del robot penserà a tradurlo in movimenti.
"""

import camera, yolo, show_result, question
import cv2

def check_obj(frame, everything, target):
    exist = False
    for el in everything:
        if el["name"] == target:
            exist = True
            width, height = camera.dimension(frame)
            frame, lline, rline = camera.draw_lines(frame, width, height, draw=False)
            x1, y1, x2, y2 = el["box"]
            center = (int((x1 + x2) / 2), int((y1 + y2) / 2))
            if center[0] < lline:
                return frame, -1
            elif center[0] > lline and center[0] < rline:
                return frame, 0
            else:
                return frame, 1
    if not exist:
        return frame, 2 # in caso non trova target

def show_direction(frame, pos_obj, width, height):
    
    if pos_obj == -1:
        text = "LEFT"
    elif pos_obj == 0:
        text = "FORWARD"
    elif pos_obj == 1:
        text = "RIGHT"
    elif pos_obj == 2:
        text = "NOT PRESENT"

    text_props = {"font": cv2.FONT_HERSHEY_SIMPLEX, "scale": 1.5, "thickness": 3}
    (text_props["text_width"], text_props["text_height"]), _ = cv2.getTextSize(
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
    return frame

if __name__ == "__main__":
    canale = camera.initialize_camera()
    check, frame = camera.read_frame(canale)
    width, height = camera.dimension(frame)
    model = yolo.initialize_YOLO()
    target = question.ask_object(model)
    while True:
        check, frame = camera.read_frame(canale)
        results = yolo.get_results(model, frame)
        everything = yolo.sort_results(model, results)
        frame = show_result.draw_rectangles_and_names(frame, everything, target)
        frame, pos_obj = check_obj(frame, everything, target)
        frame = show_direction(frame, pos_obj, width, height)
        camera.output_camera(frame)

        if camera.quit(key_to_stop="q"):
            break
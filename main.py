"""
Questo è il file principale da eseguire per fare funzionare il programma.
Chiama le funzioni dagli altri file e le esegue
"""
import camera, yolo, show_result, direction, question

if __name__ == "__main__":
    canale = camera.initialize_camera()
    model = yolo.initialize_YOLO()
    target = question.ask_object(model)
    check, frame = camera.read_frame(canale)
    width, height = camera.dimension(frame)
    count = 0
    while True:
        check, frame = camera.read_frame(canale)
        if count % 10 == 0:
            results = yolo.get_results(model, frame)
            everything = yolo.sort_results(model, results)
            pos_obj = direction.check_obj(frame, everything, target)
            count = 0
        direction.show_direction(frame, pos_obj, width, height) # lo metto fuori dall'if altrimenti il testo si vedrebbe ogni 10 frame
        show_result.draw_rectangles_and_names(frame, everything, target)
        count += 1
        camera.output_camera(frame)

        if camera.quit(key_to_stop="q"):
            break
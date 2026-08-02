"""
Questo è il file principale da eseguire per fare funzionare il programma.
Chiama le funzioni dagli altri file e le esegue
"""
import camera, yolo, show_result, direction, question

if __name__ == "__main__":
    canale = camera.initialize_camera()                                     # fa partire videocamera
    model = yolo.initialize_YOLO()                                          # carica il modello YOLO
    target = question.ask_object(model)                                     # chiede cosa si vuole cercare
    check, frame = camera.read_frame(canale)                                # restituisce il frame una volta per sapere dimensioni
    width, height = camera.dimension(frame)                                 # calcola dimensioni frame
    count = 0
    while True:
        check, frame = camera.read_frame(canale)                            # restituisce il frame
        if count % 10 == 0:
            results = yolo.get_results(model, frame)                        # restituisce tutti i dati di YOLO per quel frame
            everything = yolo.sort_results(model, results)                  # organizza results
            pos_obj = direction.check_obj(frame, everything, target)        # dice la posizione approssimativa del target
            count = 0
        direction.show_direction(frame, pos_obj, width, height)             # scrive la posizione nel frame (fuori dall'if così si vede sempre)
        show_result.draw_rectangles_and_names(frame, everything, target)    # disegna il rettangolo attorno al target
        count += 1
        camera.output_camera(frame)                                         # mostra frame

        if camera.quit(key_to_stop="q"):                                    # termina codice
            break
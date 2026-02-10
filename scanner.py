import cv2
import numpy as np

def get_color_name(hsv_pixel):
    h, s, v = hsv_pixel
    
    # --- 1. DETECCIÓN DE BLANCO ---
    # Baja saturación (s) y buen brillo (v)
    if s < 70 and v > 60: 
        return 'W'

    # --- 2. DETECCIÓN POR MATIZ (HUE) ---
    # Ajustamos rangos para separar bien rojo de naranja
    if h < 8 or h > 170: 
        return 'R'  # Rojo
    if 8 <= h < 22: 
        return 'O'  # Naranja
    if 22 <= h < 40: 
        return 'Y'  # Amarillo
    if 40 <= h < 90: 
        return 'G'  # Verde
    if 90 <= h < 140: 
        return 'B'  # Azul
        
    return '?'

def scan_face():
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    print("Cámara lista. [ESPACIO] Capturar | [Q] Salir")

    while True:
        ret, frame = cap.read()
        if not ret: break

        frame = cv2.flip(frame, 1) # Espejo activado
        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        preview_colors = []
        puntos_lectura = []

        # --- AQUÍ ESTÁ EL CAMBIO CLAVE ---
        # Volvemos al bucle original que recorre las columnas 
        # desde la 2 hasta la 0 (Derecha a Izquierda en pantalla).
        # Esto contrarresta el efecto espejo.
        
        for row in range(3):
            for col in range(2, -1, -1): # <--- Bucle invertido para corregir el espejo
                
                # Coordenadas originales centradas
                cx = 240 + col * 80
                cy = 160 + row * 80
                
                # Leemos el color
                roi = hsv_frame[cy-5:cy+5, cx-5:cx+5]
                avg_hsv = cv2.mean(roi)[:3]
                color_code = get_color_name(avg_hsv)
                preview_colors.append(color_code)

                # --- DIBUJADO EN PANTALLA ---
                # Mapa de colores para la interfaz (BGR)
                visual_map = {
                    'W': (255, 255, 255), 'Y': (0, 255, 255),
                    'R': (0, 0, 255),     'O': (0, 165, 255),
                    'G': (0, 255, 0),     'B': (255, 0, 0),
                    '?': (100, 100, 100)
                }
                color_bgr = visual_map.get(color_code, (128,128,128))

                # Dibujamos recuadro y letra
                cv2.rectangle(frame, (cx-35, cy-35), (cx+35, cy+35), color_bgr, 2)
                cv2.putText(frame, color_code, (cx-10, cy+10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, color_bgr, 2)

                # (Opcional) Debug HSV para ajustar luz si falla
                # cv2.putText(frame, f"{int(avg_hsv[0])}", (cx-20, cy+30), 
                #             cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255,255,255), 1)

        cv2.imshow('Escaneando Cubo', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord(' '):
            cap.release()
            cv2.destroyAllWindows()
            return preview_colors # Ahora la lista lleva el orden correcto

        elif key == ord('q'):
            cap.release()
            cv2.destroyAllWindows()
            return None

    cap.release()
    cv2.destroyAllWindows()
    return None
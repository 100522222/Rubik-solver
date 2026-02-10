import scanner
import solver_engine
import time

def main():
    print("=== SOLUCIONADOR DE CUBO DE RUBIK ===")
    print("Instrucciones:")
    print("1. Mantén el centro BLANCO arriba y VERDE frente a ti.")
    print("2. Sigue el orden que te pida el programa.")
    print("3. Pulsa [ESPACIO] para capturar y [Q] para salir.\n")

    # Diccionario para guardar las 6 caras
    # U=Up (Arriba/Blanco), R=Right (Derecha/Rojo), F=Front (Frente/Verde)
    # D=Down (Abajo/Amarillo), L=Left (Izquierda/Naranja), B=Back (Atrás/Azul)
    estado_cubo = {}
    
    # Orden OBLIGATORIO para el solver
    orden_escaneo = ['U', 'R', 'F', 'D', 'L', 'B']
    
    # Nombres amigables para guiarte
    nombres_caras = {
        'U': 'ARRIBA (Centro BLANCO)',
        'R': 'DERECHA (Centro ROJO)',
        'F': 'FRENTE (Centro VERDE)',
        'D': 'ABAJO (Centro AMARILLO)',
        'L': 'IZQUIERDA (Centro NARANJA)',
        'B': 'ATRÁS (Centro AZUL)'
    }

    # --- BUCLE DE ESCANEO ---
    for cara in orden_escaneo:
        print(f"\n>>> ESCANEA LA CARA: {nombres_caras[cara]} <<<")
        
        # Llamamos al scanner
        # Nota: scanner.scan_face() devuelve una lista de 9 letras ['W', 'W', 'R'...]
        colores_detectados = scanner.scan_face()

        if colores_detectados is None:
            print("Escaneo cancelado por el usuario.")
            return

        # Guardamos la cara
        estado_cubo[cara] = colores_detectados
        print(f"   -> Guardado: {colores_detectados}")
        time.sleep(0.5) # Pequeña pausa para mover el cubo

    # --- CONSTRUCCIÓN DEL STRING FINAL ---
    print("\n--- PROCESANDO DATOS ---")
    string_final = ""
    
    # Juntamos las caras en el orden estricto U-R-F-D-L-B
    for cara in orden_escaneo:
        lista_colores = estado_cubo[cara]
        # Convertimos la lista ['W', 'W'...] en texto "WW..."
        texto_cara = "".join(lista_colores)
        string_final += texto_cara

    print(f"Cadena generada ({len(string_final)} chars):")
    print(string_final)

    # Verificación rápida antes de enviar
    if 'W' not in string_final:
        print("\n[ERROR CRÍTICO] No se han detectado bloques blancos (W) en la cadena final.")
        print("Revisa si scanner.py está devolviendo 'W' mayúscula.")
        return

    # --- RESOLUCIÓN ---
    solucion = solver_engine.solve(string_final)

    if solucion:
        print("\n" + "="*40)
        print(f" SOLUCIÓN ENCONTRADA: {len(solucion)} pasos")
        print(f" {solucion}")
        print("="*40)
        
        # --- AQUÍ EMPIEZA LA VISUALIZACIÓN ---
    
        # 1. Importamos la clase del cubo visual
        from cube_logic import RubikCube
    
        # 2. Creamos el cubo virtual
        mi_cubo = RubikCube()
    
        # 3. Le "pegamos" los colores escaneados
        mi_cubo.cargar_estado_desde_string(string_final)
    
        # 4. Iniciamos el modo interactivo (3D + Teclado)
        print("\nAbriendo visualización 3D Interactiva...")
        print("IMPORTANTE: Haz clic en la ventana del cubo para que detecte el teclado.")
        mi_cubo.visualizar_interactivo(solucion)
        
    else:
        print("No se pudo encontrar solución.")

if __name__ == "__main__":
    main()
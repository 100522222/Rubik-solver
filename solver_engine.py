import kociemba
import time

def solve(string_colores):
    """
    Recibe el string de 54 caracteres del escáner (ej: "WWWW...RRR...")
    Usa la librería nativa de Kociemba para resolverlo.
    """
    print(f"\n[Solver Engine] Recibida cadena bruta: {string_colores}")

    if len(string_colores) != 54:
        print(f"Error: La cadena tiene {len(string_colores)} caracteres (se esperaban 54).")
        return None

    # --- PASO A: TRADUCCIÓN DINÁMICA DE COLORES A CARAS ---
    # Kociemba necesita saber qué color es 'Arriba' (U), 'Frente' (F), etc.
    # Lo deducimos mirando los CENTROS de tu escaneo.
    
    # Índices de los centros en el string (índice 4 de cada bloque de 9)
    # Orden de escaneo asumido en main.py: U, R, F, D, L, B
    centros_indices = {
        'U': 4,   # Centro Arriba
        'R': 13,  # Centro Derecha
        'F': 22,  # Centro Frente
        'D': 31,  # Centro Abajo
        'L': 40,  # Centro Izquierda
        'B': 49   # Centro Atrás
    }

    mapa_color_cara = {}
    colores_centros_detectados = []
    
    try:
        # Descubrimos qué color corresponde a cada cara
        print("--- Verificando Centros ---")
        for cara_kociemba, indice in centros_indices.items():
            color_detectado = string_colores[indice]
            colores_centros_detectados.append(color_detectado)
            mapa_color_cara[color_detectado] = cara_kociemba
            print(f"Centro {cara_kociemba}: Color escaneado '{color_detectado}'")
            
        # --- VALIDACIÓN CRÍTICA ---
        # Si hay menos de 6 claves en el mapa, es que se repitió algún color en los centros
        if len(mapa_color_cara) != 6:
            print("\n[ERROR FATAL DE ESCANEO]")
            print(f"Has escaneado estos centros: {colores_centros_detectados}")
            print("¡Hay colores repetidos en los centros! Un cubo tiene 6 centros únicos.")
            print("Solución: Vuelve a escanear asegurándote de que la iluminación no confunda (ej: Rojo con Naranja).")
            return None

    except Exception as e:
        print(f"Error al procesar centros: {e}")
        return None

    # --- PASO B: CREAR STRING PARA KOCIEMBA ---
    # Convertimos "WWG..." a "UUF..."
    cadena_kociemba = ""
    for char in string_colores:
        if char in mapa_color_cara:
            cadena_kociemba += mapa_color_cara[char]
        else:
            # Si aparece un color que no es ninguno de los centros (error raro)
            print(f"Error: Color extraño '{char}' en la cadena que no coincide con ningún centro.")
            return None

    print(f"[Solver Engine] Cadena traducida para Kociemba: {cadena_kociemba}")

    # --- PASO C: EJECUTAR EL ALGORITMO ---
    try:
        print("Calculando solución óptima...")
        inicio = time.time()
        
        # Kociemba devuelve un string con espacios: "R U R' U'"
        solucion_str = kociemba.solve(cadena_kociemba)
        
        fin = time.time()
        print(f"¡Solución encontrada en {fin - inicio:.4f} segundos!")
        print(f"Movimientos: {solucion_str}")
        
        # Convertimos a lista para tu main.py: ["R", "U", "R'", "U'"]
        return solucion_str.split()

    except ValueError:
        print("\n[ERROR] El cubo escaneado es IMPOSIBLE de resolver matemáticamente.")
        print("Causas más probables:")
        print("1. Has confundido ROJO con NARANJA (o Blanco con Amarillo) en el escaneo.")
        print("2. Has escaneado dos veces la misma cara sin querer.")
        return None
    except Exception as e:
        print(f"Error desconocido en Kociemba: {e}")
        return None
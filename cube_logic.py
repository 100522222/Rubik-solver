import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

class RubikCube:
    def __init__(self):
        # Estado inicial (colores lógicos)
        self.faces = {
            'U': np.full((3, 3), 'W'),
            'D': np.full((3, 3), 'Y'),
            'F': np.full((3, 3), 'G'),
            'B': np.full((3, 3), 'B'),
            'L': np.full((3, 3), 'O'),
            'R': np.full((3, 3), 'R')
        }
        
        self.fig = None
        self.ax = None
        
        # Variables para el control paso a paso
        self.solucion_pendiente = []
        self.paso_actual = 0
        
        self.colors = {
            'W': '#FFFFFF', 'Y': '#FFD500', 'R': '#B90000',
            'O': '#FF5800', 'G': '#009E60', 'B': '#0051BA', '?': '#888888'
        }

    def cargar_estado_desde_string(self, string_colores):
        orden = ['U', 'R', 'F', 'D', 'L', 'B']
        idx = 0
        for cara in orden:
            datos = list(string_colores[idx:idx+9])
            self.faces[cara] = np.array(datos).reshape(3, 3)
            idx += 9

    def visualizar_interactivo(self, lista_movimientos):
        """Prepara la ventana 3D y el sistema de eventos"""
        self.solucion_pendiente = lista_movimientos
        self.paso_actual = 0
        
        # Configurar ventana
        self.fig = plt.figure(figsize=(9, 9))
        self.fig.canvas.manager.set_window_title('Solver Rubik - Pulsa [ENTER] para avanzar')
        self.ax = self.fig.add_subplot(111, projection='3d')
        
        # --- CONECTAR EL TECLADO ---
        # Esto le dice a Python: "Cuando alguien toque una tecla, llama a la función on_key"
        self.fig.canvas.mpl_connect('key_press_event', self.on_key)
        
        # Instrucciones en pantalla
        self.actualizar_titulo()
        
        self.dibujar_cubo()
        print("\n--- MODO INTERACTIVO ---")
        print("Haz clic sobre la ventana del cubo para activarla.")
        print("Pulsa [ENTER] para realizar el siguiente movimiento.")
        
        plt.show() # Esto mantiene la ventana abierta

    def on_key(self, event):
        """Esta función se ejecuta cada vez que tocas una tecla"""
        if event.key == 'enter':
            if self.paso_actual < len(self.solucion_pendiente):
                # 1. Obtener el movimiento actual
                mov = self.solucion_pendiente[self.paso_actual]
                
                # 2. Ejecutar lógica
                self.aplicar_movimiento(mov)
                
                # 3. Avanzar contador
                self.paso_actual += 1
                
                # 4. Actualizar pantalla
                self.actualizar_titulo()
                self.dibujar_cubo()
            else:
                self.ax.set_title("¡CUBO RESUELTO!", color='green', fontsize=20)
                self.fig.canvas.draw()

    def actualizar_titulo(self):
        total = len(self.solucion_pendiente)
        if self.paso_actual < total:
            siguiente = self.solucion_pendiente[self.paso_actual]
            self.ax.set_title(f"Paso {self.paso_actual + 1}/{total}\nSiguiente movimiento: {siguiente}  (Pulsa ENTER)", fontsize=14)
        else:
            self.ax.set_title("¡TERMINADO!", fontsize=14)

    def aplicar_movimiento(self, mov):
        print(f"Ejecutando: {mov}")
        giros = 1
        base = mov[0]
        if len(mov) > 1:
            if mov[1] == '2': giros = 2
            elif mov[1] == "'": giros = 3
        
        for _ in range(giros):
            if base == 'U': self.rotate_U()
            elif base == 'D': self.rotate_D()
            elif base == 'F': self.rotate_F()
            elif base == 'B': self.rotate_B()
            elif base == 'L': self.rotate_L()
            elif base == 'R': self.rotate_R()

    def dibujar_cubo(self):
        """Dibuja el cubo en 3D"""
        if self.ax is None: return
        self.ax.clear()
        self.ax.set_box_aspect([1,1,1])
        self.ax.set_xlim(0, 3); self.ax.set_ylim(0, 3); self.ax.set_zlim(0, 3)
        self.ax.axis('off')
        
        self._dibujar_cara_3d('U', 3, 'z')
        self._dibujar_cara_3d('D', 0, 'z')
        self._dibujar_cara_3d('F', 0, 'y')
        self._dibujar_cara_3d('B', 3, 'y')
        self._dibujar_cara_3d('L', 0, 'x')
        self._dibujar_cara_3d('R', 3, 'x')
        
        # Volvemos a poner el título tras limpiar
        self.actualizar_titulo()
        self.fig.canvas.draw()

    def _dibujar_cara_3d(self, nombre_cara, z_fijo, eje):
        matriz = self.faces[nombre_cara]
        for r in range(3):
            for c in range(3):
                color_code = matriz[r, c]
                color_hex = self.colors.get(color_code, 'gray')
                if eje == 'z':
                    x, y, z = c, 2-r, z_fijo
                    verts = [[(x,y,z), (x+1,y,z), (x+1,y+1,z), (x,y+1,z)]]
                elif eje == 'y':
                    x, z, y = c, 2-r, z_fijo
                    verts = [[(x,y,z), (x+1,y,z), (x+1,y,z+1), (x,y,z+1)]]
                elif eje == 'x':
                    y, z, x = c, 2-r, z_fijo
                    verts = [[(x,y,z), (x,y+1,z), (x,y+1,z+1), (x,y,z+1)]]
                
                self.ax.add_collection3d(Poly3DCollection(verts, facecolors=color_hex, edgecolors='black', linewidths=1))

    # --- LÓGICA DE GIROS ---
    def rotate_face_cw(self, face_key): self.faces[face_key] = np.rot90(self.faces[face_key], -1)
    def rotate_U(self):
        self.rotate_face_cw('U')
        t = np.copy(self.faces['F'][0, :]); self.faces['F'][0, :] = self.faces['R'][0, :]
        self.faces['R'][0, :] = self.faces['B'][0, :]; self.faces['B'][0, :] = self.faces['L'][0, :]
        self.faces['L'][0, :] = t
    def rotate_D(self):
        self.rotate_face_cw('D')
        t = np.copy(self.faces['F'][2, :]); self.faces['F'][2, :] = self.faces['L'][2, :]
        self.faces['L'][2, :] = self.faces['B'][2, :]; self.faces['B'][2, :] = self.faces['R'][2, :]
        self.faces['R'][2, :] = t
    def rotate_F(self):
        self.rotate_face_cw('F')
        t = np.copy(self.faces['U'][2, :]); self.faces['U'][2, :] = self.faces['L'][::-1, 2]
        self.faces['L'][:, 2] = self.faces['D'][0, :]; self.faces['D'][0, :] = self.faces['R'][::-1, 0]
        self.faces['R'][:, 0] = t
    def rotate_B(self):
        self.rotate_face_cw('B')
        t = np.copy(self.faces['U'][0, :]); self.faces['U'][0, :] = self.faces['R'][:, 2]
        self.faces['R'][:, 2] = self.faces['D'][2, ::-1]; self.faces['D'][2, :] = self.faces['L'][:, 0]
        self.faces['L'][:, 0] = t[::-1]
    def rotate_L(self):
        self.rotate_face_cw('L')
        t = np.copy(self.faces['U'][:, 0]); self.faces['U'][:, 0] = self.faces['B'][::-1, 2]
        self.faces['B'][:, 2] = self.faces['D'][::-1, 0]; self.faces['D'][:, 0] = self.faces['F'][:, 0]
        self.faces['F'][:, 0] = t
    def rotate_R(self):
        self.rotate_face_cw('R')
        t = np.copy(self.faces['U'][:, 2]); self.faces['U'][:, 2] = self.faces['F'][:, 2]
        self.faces['F'][:, 2] = self.faces['D'][:, 2]; self.faces['D'][:, 2] = self.faces['B'][::-1, 0]
        self.faces['B'][:, 0] = t[::-1]
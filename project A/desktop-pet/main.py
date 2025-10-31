#!/usr/bin/env python3
"""
Mascota de Escritorio - Desktop Pet
Un personaje animado que camina por la barra de tareas
"""

import tkinter as tk
from tkinter import Canvas
import os
import sys
from PIL import Image, ImageTk
import random
import time

class DesktopPet:
    def __init__(self):
        self.root = tk.Tk()
        self.setup_window()
        self.load_sprites()
        self.setup_variables()
        self.setup_canvas()
        self.bind_events()
        
    def setup_window(self):
        """Configurar la ventana principal"""
        self.root.title("Desktop Pet")
        self.root.geometry("64x64")
        self.root.overrideredirect(True)  # Sin barra de título
        self.root.attributes('-topmost', True)  # Siempre encima
        self.root.attributes('-transparentcolor', 'black')  # Fondo transparente
        
        # Posicionar en la barra de tareas (parte inferior de la pantalla)
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        self.root.geometry(f"64x64+{screen_width//2}+{screen_height-100}")
        
    def load_sprites(self):
        """Cargar los sprites del personaje"""
        self.sprites = {}
        assets_path = os.path.join(os.path.dirname(__file__), 'assets')
        
        try:
            # Cargar sprites desde archivos PNG
            sprite_files = {
                'walk1': 'sprite_walk1.png',
                'walk2': 'sprite_walk2.png',
                'idle': 'sprite_idle.png'
            }
            
            for name, filename in sprite_files.items():
                filepath = os.path.join(assets_path, filename)
                if os.path.exists(filepath):
                    img = Image.open(filepath)
                    self.sprites[name] = ImageTk.PhotoImage(img)
                    print(f"✅ Cargado sprite: {name}")
                else:
                    print(f"❌ No se encontró: {filepath}")
                    
            if not self.sprites:
                self.create_fallback_sprite()
                
        except Exception as e:
            print(f"Error cargando sprites: {e}")
            self.create_fallback_sprite()
            
    def create_fallback_sprite(self):
        """Crear sprite de respaldo si no se pueden cargar las imágenes"""
        print("Usando sprite de respaldo (emoji)")
        self.current_sprite = "🐱"  # Emoji de gato como sprite temporal
        
    def setup_variables(self):
        """Inicializar variables de movimiento y animación"""
        self.x = self.root.winfo_x()
        self.y = self.root.winfo_y()
        self.direction = 1  # 1 = derecha, -1 = izquierda
        self.speed = 2
        self.animation_frame = 0
        self.animation_speed = 200  # milisegundos
        
    def setup_canvas(self):
        """Crear el canvas para dibujar el personaje"""
        self.canvas = Canvas(
            self.root,
            width=64,
            height=64,
            bg='black',  # Color de fondo transparente
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Dibujar el personaje inicial
        if self.sprites:
            # Usar sprite PNG
            self.sprite_id = self.canvas.create_image(
                32, 32,
                image=self.sprites.get('idle', self.sprites['walk1']),
                anchor='center'
            )
        else:
            # Usar emoji de respaldo
            self.sprite_id = self.canvas.create_text(
                32, 32,
                text=self.current_sprite,
                font=("Arial", 32),
                fill="orange"
            )
        
    def bind_events(self):
        """Configurar eventos del mouse"""
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        
    def on_click(self, event):
        """Manejar clics del mouse"""
        # Cambiar dirección al hacer clic
        self.direction *= -1
        
    def on_drag(self, event):
        """Permitir arrastrar la mascota"""
        x = self.root.winfo_pointerx() - 32
        y = self.root.winfo_pointery() - 32
        self.root.geometry(f"+{x}+{y}")
        
    def move(self):
        """Mover el personaje"""
        current_x = self.root.winfo_x()
        current_y = self.root.winfo_y()
        
        # Calcular nueva posición
        new_x = current_x + (self.speed * self.direction)
        
        # Límites de la pantalla
        screen_width = self.root.winfo_screenwidth()
        if new_x <= 0 or new_x >= screen_width - 64:
            self.direction *= -1  # Cambiar dirección
            new_x = current_x + (self.speed * self.direction)
            
        # Mover ventana
        self.root.geometry(f"+{new_x}+{current_y}")
        
    def animate(self):
        """Ciclo principal de animación"""
        self.move()
        
        # Cambiar frame de animación
        self.animation_frame = (self.animation_frame + 1) % 4
        
        # Actualizar sprite según estado y frame
        if self.sprites:
            # Alternar entre walk1 y walk2 para animación de caminar
            if self.animation_frame < 2:
                current_sprite_img = self.sprites.get('walk1')
            else:
                current_sprite_img = self.sprites.get('walk2')
            
            if current_sprite_img:
                # Voltear sprite si va hacia la izquierda
                if self.direction == -1:
                    # Crear versión volteada del sprite
                    sprite_to_use = current_sprite_img
                else:
                    sprite_to_use = current_sprite_img
                
                self.canvas.itemconfig(self.sprite_id, image=sprite_to_use)
        else:
            # Usar emoji de respaldo
            if self.direction == 1:
                sprite = "🐱"  # Mirando derecha
            else:
                sprite = "🐱"  # Mirando izquierda (por ahora igual)
                
            self.canvas.itemconfig(self.sprite_id, text=sprite)
        
        # Programar siguiente frame
        self.root.after(self.animation_speed, self.animate)
        
    def run(self):
        """Iniciar la aplicación"""
        print("Iniciando mascota de escritorio...")
        print("- Clic para cambiar dirección")
        print("- Arrastra para mover")
        print("- Cierra desde el administrador de tareas o presiona Ctrl+C en la terminal")
        
        # Iniciar animación
        self.root.after(100, self.animate)
        
        # Iniciar bucle principal
        self.root.mainloop()

if __name__ == "__main__":
    try:
        pet = DesktopPet()
        pet.run()
    except KeyboardInterrupt:
        print("\nCerrando mascota de escritorio...")
        sys.exit(0)
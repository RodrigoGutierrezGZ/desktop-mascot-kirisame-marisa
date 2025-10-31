#!/usr/bin/env python3
"""
Mascota de Escritorio - Desktop Pet (Versión con Sprite Sheet)
Un personaje animado que camina por la barra de tareas usando sprites personalizados
"""

import tkinter as tk
from tkinter import Canvas
import os
import sys
from PIL import Image, ImageTk, ImageOps
import random
import time
import json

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
        # Tamaño optimizado para la brujita
        self.sprite_size = 150  # Tamaño perfecto para ver todos los detalles
        self.root.geometry(f"{self.sprite_size}x{self.sprite_size}")
        self.root.overrideredirect(True)  # Sin barra de título
        self.root.attributes('-topmost', True)  # Siempre encima
        self.root.attributes('-transparentcolor', 'black')  # Fondo transparente
        
        # Posicionar en la barra de tareas (parte inferior de la pantalla)
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        start_x = screen_width // 4  # Empezar en el cuarto de la pantalla
        start_y = screen_height - 120  # Un poco más arriba de la barra de tareas
        self.root.geometry(f"{self.sprite_size}x{self.sprite_size}+{start_x}+{start_y}")
        
    def load_sprites(self):
        """Cargar los sprites del personaje"""
        self.sprites = {}
        self.animations = {}
        assets_path = os.path.join(os.path.dirname(__file__), 'assets')
        
        # Verificar si existe el archivo de configuración
        config_path = os.path.join(assets_path, 'animations.json')
        
        if os.path.exists(config_path):
            self.load_animation_sprites(assets_path, config_path)
        else:
            print("📁 No se encontró animations.json, usando sprites simples...")
            self.load_simple_sprites(assets_path)
    
    def load_animation_sprites(self, assets_path, config_path):
        """Cargar sprites desde configuración JSON"""
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            
            self.animations = config.get('animations', {})
            
            # Cargar todos los sprites referenciados en las animaciones
            all_frames = set()
            for anim_name, anim_data in self.animations.items():
                frames = anim_data.get('frames', [])
                all_frames.update(frames)
            
            # Cargar imágenes
            for frame_file in all_frames:
                filepath = os.path.join(assets_path, frame_file)
                if os.path.exists(filepath):
                    try:
                        img = Image.open(filepath)
                        # Escalar sprite - siempre escalamos para mejor visibilidad
                        # Usar NEAREST para mantener el estilo pixel art
                        img = img.resize((self.sprite_size, self.sprite_size), Image.Resampling.NEAREST)
                        
                        # Crear versiones normales y volteadas
                        self.sprites[frame_file] = ImageTk.PhotoImage(img)
                        self.sprites[f"{frame_file}_flipped"] = ImageTk.PhotoImage(ImageOps.mirror(img))
                        
                        print(f"✅ Cargado: {frame_file}")
                    except Exception as e:
                        print(f"❌ Error cargando {frame_file}: {e}")
                        
            if self.sprites:
                print(f"✅ {len(self.sprites)//2} sprites cargados exitosamente")
            else:
                self.create_fallback_sprite()
                
        except Exception as e:
            print(f"❌ Error cargando configuración: {e}")
            self.load_simple_sprites(assets_path)
    
    def load_simple_sprites(self, assets_path):
        """Cargar sprites simples (compatibilidad con versión anterior)"""
        try:
            sprite_files = {
                'walk1': 'sprite_walk1.png',
                'walk2': 'sprite_walk2.png',
                'idle': 'sprite_idle.png'
            }
            
            for name, filename in sprite_files.items():
                filepath = os.path.join(assets_path, filename)
                if os.path.exists(filepath):
                    img = Image.open(filepath)
                    # Escalar todos los sprites para mejor visibilidad
                    img = img.resize((self.sprite_size, self.sprite_size), Image.Resampling.NEAREST)
                    
                    self.sprites[name] = ImageTk.PhotoImage(img)
                    self.sprites[f"{name}_flipped"] = ImageTk.PhotoImage(ImageOps.mirror(img))
                    print(f"✅ Cargado sprite simple: {name}")
                    
            # Crear animaciones simples
            if 'walk1' in self.sprites and 'walk2' in self.sprites:
                self.animations = {
                    'walk': {
                        'frames': ['sprite_walk1.png', 'sprite_walk2.png'],
                        'fps': 4,
                        'loop': True
                    },
                    'idle': {
                        'frames': ['sprite_idle.png'],
                        'fps': 1,
                        'loop': True
                    }
                }
                
            if not self.sprites:
                self.create_fallback_sprite()
                
        except Exception as e:
            print(f"Error cargando sprites simples: {e}")
            self.create_fallback_sprite()
    
    def create_fallback_sprite(self):
        """Crear sprite de respaldo si no se pueden cargar las imágenes"""
        print("🎭 Usando sprite de respaldo (emoji)")
        self.current_sprite = "�‍♀️"  # Brujita como fallback
        self.use_fallback = True
    
    def setup_variables(self):
        """Inicializar variables de movimiento y animación"""
        self.x = self.root.winfo_x()
        self.y = self.root.winfo_y()
        self.direction = 1  # 1 = derecha, -1 = izquierda
        self.speed = 2  # Velocidad apropiada para brujita volando
        self.animation_frame = 0
        self.animation_speed = 100  # Más rápido para animación fluida (100ms por frame)
        self.current_animation = 'walk'
        self.frame_counter = 0
        self.use_fallback = False
        
    def setup_canvas(self):
        """Crear el canvas para dibujar el personaje"""
        self.canvas = Canvas(
            self.root,
            width=self.sprite_size,
            height=self.sprite_size,
            bg='black',  # Color de fondo transparente
            highlightthickness=0
        )
        self.canvas.pack()
        
        # Dibujar el personaje inicial
        if hasattr(self, 'use_fallback') and self.use_fallback:
            # Usar emoji de respaldo
            self.sprite_id = self.canvas.create_text(
                self.sprite_size//2, self.sprite_size//2,
                text=self.current_sprite,
                font=("Arial", self.sprite_size//2),
                fill="orange"
            )
        else:
            # Usar sprite PNG
            initial_sprite = self.get_current_frame()
            if initial_sprite:
                self.sprite_id = self.canvas.create_image(
                    self.sprite_size//2, self.sprite_size//2,
                    image=initial_sprite,
                    anchor='center'
                )
            else:
                self.create_fallback_sprite()
                self.setup_canvas()  # Reintentar con fallback
        
    def get_current_frame(self):
        """Obtener el frame actual de la animación"""
        if not self.animations or self.current_animation not in self.animations:
            return None
        
        anim = self.animations[self.current_animation]
        frames = anim.get('frames', [])
        
        if not frames:
            return None
        
        # Calcular frame actual
        frame_index = self.animation_frame % len(frames)
        frame_name = frames[frame_index]
        
        # Agregar sufijo de dirección si es necesario
        if self.direction == -1:  # Mirando izquierda
            frame_key = f"{frame_name}_flipped"
        else:  # Mirando derecha
            frame_key = frame_name
        
        return self.sprites.get(frame_key)
        
    def bind_events(self):
        """Configurar eventos del mouse"""
        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<Button-3>", self.on_right_click)  # Clic derecho
        self.canvas.bind("<B1-Motion>", self.on_drag)
        
    def on_click(self, event):
        """Manejar clics del mouse"""
        # Cambiar dirección al hacer clic
        self.direction *= -1
        print(f"🔄 Dirección cambiada: {'→' if self.direction == 1 else '←'}")
        
    def on_right_click(self, event):
        """Manejar clic derecho - cambiar animación"""
        if 'idle' in self.animations:
            if self.current_animation == 'walk':
                self.current_animation = 'idle'
                self.speed = 0  # Parar movimiento
                print("😴 Modo descanso")
            else:
                self.current_animation = 'walk'
                self.speed = 1  # Reanudar movimiento
                print("🚶 Modo caminar")
        
    def on_drag(self, event):
        """Permitir arrastrar la mascota"""
        x = self.root.winfo_pointerx() - self.sprite_size//2
        y = self.root.winfo_pointery() - self.sprite_size//2
        self.root.geometry(f"+{x}+{y}")
        
    def move(self):
        """Mover el personaje"""
        if self.speed == 0:  # No moverse si está en modo idle
            return
            
        current_x = self.root.winfo_x()
        current_y = self.root.winfo_y()
        
        # Calcular nueva posición
        new_x = current_x + (self.speed * self.direction)
        
        # Límites de la pantalla
        screen_width = self.root.winfo_screenwidth()
        if new_x <= 0 or new_x >= screen_width - self.sprite_size:
            self.direction *= -1  # Cambiar dirección
            new_x = current_x + (self.speed * self.direction)
            
        # Mover ventana
        self.root.geometry(f"+{new_x}+{current_y}")
        
    def animate(self):
        """Ciclo principal de animación"""
        self.move()
        
        # Avanzar frame de animación
        if self.current_animation in self.animations:
            anim = self.animations[self.current_animation]
            fps = anim.get('fps', 4)
            
            # Controlar velocidad de animación
            self.frame_counter += 1
            frames_per_anim_frame = max(1, 8 // fps)  # Ajustar velocidad
            
            if self.frame_counter >= frames_per_anim_frame:
                self.frame_counter = 0
                frames = anim.get('frames', [])
                if frames:
                    self.animation_frame = (self.animation_frame + 1) % len(frames)
        
        # Actualizar sprite visual
        if hasattr(self, 'use_fallback') and self.use_fallback:
            # Actualizar emoji
            emoji = "🦊" if self.current_animation == 'walk' else "😴"
            self.canvas.itemconfig(self.sprite_id, text=emoji)
        else:
            # Actualizar sprite PNG
            current_sprite_img = self.get_current_frame()
            if current_sprite_img:
                self.canvas.itemconfig(self.sprite_id, image=current_sprite_img)
        
        # Programar siguiente frame
        self.root.after(self.animation_speed, self.animate)
        
    def run(self):
        """Iniciar la aplicación"""
        print("🎮 Iniciando mascota de escritorio...")
        print("   - Clic izquierdo: cambiar dirección")
        print("   - Clic derecho: cambiar entre caminar/descansar")
        print("   - Arrastra para mover")
        print("   - Cierra con Ctrl+C en la terminal")
        
        # Iniciar animación
        self.root.after(100, self.animate)
        
        # Iniciar bucle principal
        self.root.mainloop()

if __name__ == "__main__":
    try:
        pet = DesktopPet()
        pet.run()
    except KeyboardInterrupt:
        print("\n👋 Cerrando mascota de escritorio...")
        sys.exit(0)
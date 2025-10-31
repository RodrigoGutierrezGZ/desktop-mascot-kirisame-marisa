#!/usr/bin/env python3
"""
Generador de sprites para la mascota de escritorio
Crea imágenes PNG simples para la animación
"""

from PIL import Image, ImageDraw
import os

def create_sprite_images():
    """Crear sprites del personaje usando PIL"""
    
    # Configuración
    size = (64, 64)
    assets_path = os.path.join(os.path.dirname(__file__), 'assets')
    
    # Colores
    body_color = (255, 140, 0)      # Naranja
    eye_color = (0, 0, 0)           # Negro
    nose_color = (255, 192, 203)    # Rosa
    whisker_color = (0, 0, 0)       # Negro
    
    # Sprite 1: Caminando frame 1
    img1 = Image.new('RGBA', size, (0, 0, 0, 0))
    draw1 = ImageDraw.Draw(img1)
    
    # Cuerpo principal (elipse)
    draw1.ellipse([15, 25, 49, 55], fill=body_color)
    
    # Cabeza
    draw1.ellipse([20, 10, 44, 35], fill=body_color)
    
    # Orejas
    draw1.ellipse([18, 8, 26, 18], fill=body_color)
    draw1.ellipse([38, 8, 46, 18], fill=body_color)
    
    # Ojos
    draw1.ellipse([24, 18, 28, 22], fill=eye_color)
    draw1.ellipse([36, 18, 40, 22], fill=eye_color)
    
    # Nariz
    draw1.ellipse([30, 24, 34, 26], fill=nose_color)
    
    # Bigotes
    draw1.line([(18, 25), (28, 24)], fill=whisker_color, width=1)
    draw1.line([(18, 27), (28, 26)], fill=whisker_color, width=1)
    draw1.line([(36, 24), (46, 25)], fill=whisker_color, width=1)
    draw1.line([(36, 26), (46, 27)], fill=whisker_color, width=1)
    
    # Patas (frame 1 - una pata adelante)
    draw1.ellipse([20, 50, 26, 58], fill=body_color)  # Pata izquierda adelante
    draw1.ellipse([32, 52, 38, 60], fill=body_color)  # Pata derecha atrás
    
    # Cola
    draw1.ellipse([45, 30, 55, 45], fill=body_color)
    
    img1.save(os.path.join(assets_path, 'sprite_walk1.png'))
    
    # Sprite 2: Caminando frame 2
    img2 = Image.new('RGBA', size, (0, 0, 0, 0))
    draw2 = ImageDraw.Draw(img2)
    
    # Cuerpo principal (elipse)
    draw2.ellipse([15, 25, 49, 55], fill=body_color)
    
    # Cabeza
    draw2.ellipse([20, 10, 44, 35], fill=body_color)
    
    # Orejas
    draw2.ellipse([18, 8, 26, 18], fill=body_color)
    draw2.ellipse([38, 8, 46, 18], fill=body_color)
    
    # Ojos
    draw2.ellipse([24, 18, 28, 22], fill=eye_color)
    draw2.ellipse([36, 18, 40, 22], fill=eye_color)
    
    # Nariz
    draw2.ellipse([30, 24, 34, 26], fill=nose_color)
    
    # Bigotes
    draw2.line([(18, 25), (28, 24)], fill=whisker_color, width=1)
    draw2.line([(18, 27), (28, 26)], fill=whisker_color, width=1)
    draw2.line([(36, 24), (46, 25)], fill=whisker_color, width=1)
    draw2.line([(36, 26), (46, 27)], fill=whisker_color, width=1)
    
    # Patas (frame 2 - otra pata adelante)
    draw2.ellipse([20, 52, 26, 60], fill=body_color)  # Pata izquierda atrás
    draw2.ellipse([32, 50, 38, 58], fill=body_color)  # Pata derecha adelante
    
    # Cola (ligeramente diferente posición)
    draw2.ellipse([46, 32, 56, 47], fill=body_color)
    
    img2.save(os.path.join(assets_path, 'sprite_walk2.png'))
    
    # Sprite 3: Quieto/parado
    img3 = Image.new('RGBA', size, (0, 0, 0, 0))
    draw3 = ImageDraw.Draw(img3)
    
    # Cuerpo principal (elipse)
    draw3.ellipse([15, 25, 49, 55], fill=body_color)
    
    # Cabeza
    draw3.ellipse([20, 10, 44, 35], fill=body_color)
    
    # Orejas
    draw3.ellipse([18, 8, 26, 18], fill=body_color)
    draw3.ellipse([38, 8, 46, 18], fill=body_color)
    
    # Ojos (más grandes cuando está quieto)
    draw3.ellipse([23, 17, 29, 23], fill=eye_color)
    draw3.ellipse([35, 17, 41, 23], fill=eye_color)
    draw3.ellipse([25, 18, 27, 20], fill=(255, 255, 255))  # Brillo en los ojos
    draw3.ellipse([37, 18, 39, 20], fill=(255, 255, 255))
    
    # Nariz
    draw3.ellipse([30, 24, 34, 26], fill=nose_color)
    
    # Bigotes
    draw3.line([(18, 25), (28, 24)], fill=whisker_color, width=1)
    draw3.line([(18, 27), (28, 26)], fill=whisker_color, width=1)
    draw3.line([(36, 24), (46, 25)], fill=whisker_color, width=1)
    draw3.line([(36, 26), (46, 27)], fill=whisker_color, width=1)
    
    # Patas (ambas en posición normal)
    draw3.ellipse([20, 51, 26, 59], fill=body_color)
    draw3.ellipse([32, 51, 38, 59], fill=body_color)
    
    # Cola (posición relajada)
    draw3.ellipse([45, 31, 55, 46], fill=body_color)
    
    img3.save(os.path.join(assets_path, 'sprite_idle.png'))
    
    print("✅ Sprites creados exitosamente:")
    print(f"   - sprite_walk1.png")
    print(f"   - sprite_walk2.png") 
    print(f"   - sprite_idle.png")

if __name__ == "__main__":
    create_sprite_images()
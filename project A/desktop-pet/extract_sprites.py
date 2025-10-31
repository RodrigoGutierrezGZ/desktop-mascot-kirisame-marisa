#!/usr/bin/env python3
"""
Extractor de Sprites - Character Sprite Sheet
Extrae sprites individuales de un sprite sheet para la mascota de escritorio
"""

from PIL import Image
import os
import json

class SpriteExtractor:
    def __init__(self, spritesheet_path, output_dir):
        self.spritesheet_path = spritesheet_path
        self.output_dir = output_dir
        self.spritesheet = None
        
    def load_spritesheet(self):
        """Cargar el sprite sheet principal"""
        try:
            self.spritesheet = Image.open(self.spritesheet_path)
            print(f"✅ Sprite sheet cargado: {self.spritesheet.size}")
            return True
        except Exception as e:
            print(f"❌ Error cargando sprite sheet: {e}")
            return False
    
    def extract_sprite_grid(self, sprite_width=32, sprite_height=32, 
                           start_x=0, start_y=0, cols=10, rows=1,
                           animation_name="walk"):
        """
        Extraer sprites de una grilla regular
        
        Args:
            sprite_width: Ancho de cada sprite individual
            sprite_height: Alto de cada sprite individual
            start_x: Posición X inicial en el sprite sheet
            start_y: Posición Y inicial en el sprite sheet
            cols: Número de columnas a extraer
            rows: Número de filas a extraer
            animation_name: Nombre base para los archivos
        """
        sprites = []
        
        for row in range(rows):
            for col in range(cols):
                # Calcular posición del sprite
                x = start_x + (col * sprite_width)
                y = start_y + (row * sprite_height)
                
                # Extraer sprite
                sprite_box = (x, y, x + sprite_width, y + sprite_height)
                sprite = self.spritesheet.crop(sprite_box)
                
                # Verificar que el sprite no esté vacío
                if self.is_sprite_empty(sprite):
                    continue
                
                # Guardar sprite
                filename = f"{animation_name}_{row}_{col:02d}.png"
                filepath = os.path.join(self.output_dir, filename)
                sprite.save(filepath)
                sprites.append(filename)
                
                print(f"✅ Extraído: {filename}")
        
        return sprites
    
    def is_sprite_empty(self, sprite):
        """Verificar si un sprite está completamente vacío/transparente"""
        # Convertir a RGBA si no lo está
        if sprite.mode != 'RGBA':
            sprite = sprite.convert('RGBA')
        
        # Obtener datos del pixel
        pixels = sprite.getdata()
        
        # Verificar si todos los píxeles son transparentes
        for pixel in pixels:
            if len(pixel) == 4 and pixel[3] > 0:  # Si hay alpha > 0
                return False
            elif len(pixel) == 3 and sum(pixel) > 0:  # Si hay color
                return False
        
        return True
    
    def extract_walking_animation(self, sprite_width=32, sprite_height=32):
        """Extraer específicamente la animación de caminar"""
        # Calcular cuántos sprites caben en una fila
        cols_possible = self.spritesheet.size[0] // sprite_width
        
        # Extraer más sprites para asegurar que tenemos la animación completa
        cols_to_extract = min(cols_possible, 12)  # Máximo 12 frames
        
        print(f"🚶 Extrayendo animación de caminar: {cols_to_extract} frames")
        
        return self.extract_sprite_grid(
            sprite_width=sprite_width,
            sprite_height=sprite_height,
            start_x=0,
            start_y=0,
            cols=cols_to_extract,
            rows=1,
            animation_name="walk"
        )
    
    def extract_idle_animation(self, sprite_width=32, sprite_height=32):
        """Extraer animación de estar quieto"""
        # Calcular cuántos sprites caben en una fila
        cols_possible = self.spritesheet.size[0] // sprite_width
        cols_to_extract = min(cols_possible, 8)  # Máximo 8 frames para idle
        
        print(f"😴 Extrayendo animación idle: {cols_to_extract} frames")
        
        # Buscar en la segunda fila (ajustar según sea necesario)
        return self.extract_sprite_grid(
            sprite_width=sprite_width,
            sprite_height=sprite_height,
            start_x=0,
            start_y=sprite_height,  # Segunda fila
            cols=cols_to_extract,
            rows=1,
            animation_name="idle"
        )
    
    def auto_detect_sprite_size(self):
        """Intentar detectar automáticamente el tamaño de los sprites"""
        if not self.spritesheet:
            return None
        
        width, height = self.spritesheet.size
        print(f"📐 Dimensiones del sprite sheet: {width}x{height}")
        
        # Tamaños comunes de sprites (empezando por más grandes)
        common_sizes = [128, 96, 64, 48, 32, 24, 16]
        
        # Intentar encontrar divisores que den un número razonable de sprites
        for size in common_sizes:
            if width % size == 0 and height % size == 0:
                cols = width // size
                rows = height // size
                # Verificar que sea un número razonable de sprites
                if cols <= 50 and rows <= 50:  # No más de 50x50 sprites
                    print(f"🔍 Tamaño detectado: {size}x{size} ({cols}x{rows} sprites)")
                    return size
        
        # Si no encuentra nada, calcular basado en proporciones típicas
        # Muchos sprite sheets tienen entre 5-20 sprites por fila
        for cols in range(5, 21):
            if width % cols == 0:
                sprite_width = width // cols
                if 16 <= sprite_width <= 128:  # Tamaño razonable
                    print(f"🔍 Calculado por columnas: {sprite_width}x{sprite_width} ({cols} columnas)")
                    return sprite_width
        
        return 64  # Valor por defecto más grande
    
    def create_animation_config(self, sprite_info):
        """Crear archivo de configuración para las animaciones"""
        config = {
            "animations": {
                "walk": {
                    "frames": [f for f in sprite_info if f.startswith("walk_")],
                    "fps": 8,
                    "loop": True
                },
                "idle": {
                    "frames": [f for f in sprite_info if f.startswith("idle_")],
                    "fps": 4,
                    "loop": True
                }
            }
        }
        
        config_path = os.path.join(self.output_dir, "animations.json")
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        print(f"✅ Configuración guardada: {config_path}")

def main():
    # Configuración
    assets_path = os.path.join(os.path.dirname(__file__), 'assets')
    spritesheet_file = "character_spritesheet.png"
    spritesheet_path = os.path.join(assets_path, spritesheet_file)
    
    # Crear extractor
    extractor = SpriteExtractor(spritesheet_path, assets_path)
    
    if not extractor.load_spritesheet():
        print("❌ No se pudo cargar el sprite sheet")
        print(f"   Asegúrate de que existe: {spritesheet_path}")
        return
    
    # Detectar tamaño automáticamente
    sprite_size = extractor.auto_detect_sprite_size()
    print(f"📏 Usando tamaño de sprite: {sprite_size}x{sprite_size}")
    
    # Extraer animaciones
    print("\n🎬 Extrayendo animaciones...")
    
    all_sprites = []
    
    # Caminar (primera fila típicamente)
    walking_sprites = extractor.extract_walking_animation(
        sprite_width=sprite_size, 
        sprite_height=sprite_size
    )
    all_sprites.extend(walking_sprites)
    
    # Idle (segunda fila típicamente) 
    idle_sprites = extractor.extract_idle_animation(
        sprite_width=sprite_size,
        sprite_height=sprite_size
    )
    all_sprites.extend(idle_sprites)
    
    # Crear configuración
    extractor.create_animation_config(all_sprites)
    
    print(f"\n✅ Extracción completa! {len(all_sprites)} sprites extraídos")
    print("   Los sprites están listos para usar en main.py")

if __name__ == "__main__":
    main()
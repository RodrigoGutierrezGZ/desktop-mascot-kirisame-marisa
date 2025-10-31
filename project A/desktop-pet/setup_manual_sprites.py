#!/usr/bin/env python3
"""
Configuración manual de sprites para la brujita
Crea la configuración JSON para usar los 15 sprites de la brujita
"""

import json
import os
from PIL import Image

def setup_manual_sprites():
    """Configurar los sprites manuales de la brujita"""
    
    assets_path = os.path.join(os.path.dirname(__file__), 'assets')
    
    # Lista de sprites de caminar (15 frames)
    walk_frames = [
        "walk_01.png", "walk_02.png", "walk_03.png", "walk_04.png", "walk_05.png",
        "walk_06.png", "walk_07.png", "walk_08.png", "walk_09.png", "walk_10.png",
        "walk_11.png", "walk_12.png", "walk_13.png", "walk_14.png", "walk_15.png"
    ]
    
    # Verificar que todos los sprites existen
    missing_sprites = []
    existing_sprites = []
    
    for sprite in walk_frames:
        sprite_path = os.path.join(assets_path, sprite)
        if os.path.exists(sprite_path):
            existing_sprites.append(sprite)
            print(f"✅ Encontrado: {sprite}")
            
            # Verificar el tamaño del sprite
            try:
                img = Image.open(sprite_path)
                print(f"   Tamaño: {img.size}")
            except Exception as e:
                print(f"   ⚠️ Error leyendo: {e}")
        else:
            missing_sprites.append(sprite)
            print(f"❌ Falta: {sprite}")
    
    if missing_sprites:
        print(f"\n⚠️ Faltan {len(missing_sprites)} sprites:")
        for sprite in missing_sprites:
            print(f"   - {sprite}")
        print(f"\nGuarda las imágenes con estos nombres en: {assets_path}")
        return False
    
    # Crear configuración de animaciones
    animations_config = {
        "animations": {
            "walk": {
                "frames": existing_sprites,
                "fps": 12,  # 12 FPS para animación fluida con 15 frames
                "loop": True
            },
            "idle": {
                "frames": [existing_sprites[0]],  # Usar primer frame como idle
                "fps": 1,
                "loop": True
            }
        },
        "sprite_info": {
            "total_frames": len(existing_sprites),
            "animation_type": "witch_flying",
            "description": "Brujita volando con escoba - 15 frames de animación"
        }
    }
    
    # Guardar configuración
    config_path = os.path.join(assets_path, 'animations.json')
    with open(config_path, 'w', encoding='utf-8') as f:
        json.dump(animations_config, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Configuración guardada: {config_path}")
    print(f"✅ {len(existing_sprites)} sprites configurados para animación")
    print("🧙‍♀️ ¡La brujita está lista para volar por tu escritorio!")
    
    return True

if __name__ == "__main__":
    print("🧙‍♀️ Configurando sprites de la brujita...")
    success = setup_manual_sprites()
    
    if success:
        print("\n🎮 Para ejecutar la mascota:")
        print("python main_advanced.py")
    else:
        print("\n📥 Por favor, guarda primero todos los sprites como se indica en INSTRUCCIONES_SPRITES.txt")
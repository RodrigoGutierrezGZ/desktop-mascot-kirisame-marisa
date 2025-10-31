# Mascota de Escritorio 🐱

Una mascota virtual animada que camina por tu barra de tareas.

## Características

- **Movimiento automático**: Camina de izquierda a derecha por la pantalla
- **Interacción**: Haz clic para cambiar la dirección
- **Arrastrable**: Arrastra la mascota a donde quieras
- **Siempre visible**: Se mantiene encima de otras ventanas
- **Fondo transparente**: Se integra naturalmente con el escritorio

## Instalación

1. Asegúrate de tener Python 3.7+ instalado
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

## Controles

- **Clic izquierdo**: Cambiar dirección de movimiento
- **Arrastrar**: Mover la mascota manualmente
- **Cerrar**: Usar el administrador de tareas o Ctrl+C en la terminal

## Personalización

Puedes personalizar tu mascota:

- Cambiar el emoji en `main.py` (línea donde dice `🐱`)
- Ajustar la velocidad modificando `self.speed`
- Cambiar el tamaño modificando las dimensiones de la ventana
- Agregar más animaciones y comportamientos

## Próximas mejoras

- [ ] Sprites personalizados en lugar de emojis
- [ ] Más animaciones (saltar, dormir, jugar)
- [ ] Sonidos
- [ ] Múltiples mascotas
- [ ] Configuración personalizable
- [ ] Integración con el sistema de notificaciones

## Problemas conocidos

- En algunos sistemas, la transparencia podría no funcionar perfectamente
- El personaje podría no ser visible en ciertos temas de Windows
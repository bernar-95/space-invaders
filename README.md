# 🚀 Space Invaders - Python & Pygame

Juego estilo **Space Invaders** desarrollado en Python utilizando la librería Pygame.

Este proyecto forma parte de mi práctica y aprendizaje en desarrollo de videojuegos con Python.

---

## 🎮 Características

- Movimiento lateral del jugador
- Disparo de láser
- Múltiples enemigos con movimiento dinámico
- Sistema de puntaje
- Sonidos de disparo, colisión y game over
- Música de fondo
- Menú interactivo al perder (Reiniciar / Salir)
- Empaquetado como archivo `.exe` usando PyInstaller

---

## 🛠 Tecnologías utilizadas

- Python 3
- Pygame
- PyInstaller
- Git & GitHub

---

## ▶ Cómo ejecutar el proyecto

### Opción 1: Ejecutar desde Python

Instala las dependencias:

```bash
pip install pygame
python space_invaders.py

📂 Estructura del proyecto
space-invaders/
│
├── assets/               # Imágenes, sonidos y fuente
│   ├── fondo.jpg
│   ├── nave-espacial.png
│   ├── nave-enemigal.png
│   ├── laser.png
│   ├── colision.wav
│   ├── fondo.wav
│   ├── game_over.wav
│   └── Plain Germanica.ttf
│
├── space_invaders.py     # Archivo principal del juego
└── README.md

🎯 Funcionalidades destacadas

Sistema de estados del juego (jugando / game_over)

Reinicio completo del juego sin cerrar la aplicación

Inclusión de assets en el ejecutable usando --add-data

Manejo de rutas compatible con PyInstaller (_MEIPASS)

👨‍💻 Autor

Desarrollado por Bernardo
GitHub: https://github.com/bernar-95

📌 Próximas mejoras

Sistema de vidas

Dificultad progresiva

Power-ups

Guardado de récord

Pantalla inicial

Mejoras visuales y animaciones

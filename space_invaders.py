import pygame
import io
''' nos permitira usar al enemigo en posiciones aleatorias'''
import random
import math
from pygame import mixer
import os
import sys

def ruta_recurso(nombre):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, nombre)
    return os.path.join(os.path.abspath("."), nombre)


pygame.init() # se usa para inicializar el modulo

#titulo e icono
pantalla = pygame.display.set_mode((800, 600)) #tamaño de pantalla
pygame.display.set_caption("Space Invaders") #cambia el nombre de nuestra ventana
icono = pygame.image.load(ruta_recurso("assets/extraterrestre.png")) #guada el icono en una imagen
pygame.display.set_icon(icono) #muestra el icono en la ventana
fondo = pygame.image.load(ruta_recurso("assets/fondo.jpg"))

#agregar sonido fondo
mixer.music.load(ruta_recurso("assets/fondo.wav"))
mixer.music.play(-1)
# sonido game over
sonido_game_over = mixer.Sound(ruta_recurso("assets/game_over.wav"))


#variables de jugador
nave_jugador= pygame.image.load(ruta_recurso("assets/nave-espacial.png"))
jugador_x= 368
jugador_y= 500
jugador_x_cambio=0
jugador_y_cambio=0

#variables de enemigo
nave_enemigo= []
enemigo_x= []
enemigo_y= []
enemigo_x_cambio= []
enemigo_y_cambio= []
cantidad_enemigos= 10
#volvemos las variables en listas para proyectar mas enemigos

for e in range(cantidad_enemigos): #aplicamos el loop para darle valores con .append
    nave_enemigo.append(pygame.image.load(ruta_recurso("assets/nave-enemigal.png")))
    enemigo_x.append(random.randint(0,736))
    enemigo_y.append(random.randint(50,200))
    enemigo_x_cambio.append(0.5)
    enemigo_y_cambio.append(50)

#variables de laser
laseres = []
laser_ima= pygame.image.load(ruta_recurso("assets/laser.png"))
laser_visible = False

#puntajes
def fuente_bytes(fuente):
    ruta_fuente = ruta_recurso(f'assets/{fuente}')
    with open(ruta_fuente, 'rb') as f:
        ttf_bytes = f.read()
    return io.BytesIO(ttf_bytes)

puntaje = 0
fuente_como_bytes = fuente_bytes('Plain Germanica.ttf')
fuente = pygame.font.Font(fuente_como_bytes, 32)
texto_x = 10
texto_y = 10

# texto final de juego
fuente_final = pygame.font.Font(fuente_como_bytes, 50)

#estado del juego
estado_juego = "jugando"   # "jugando" o "game_over"
opcion_seleccionada = 0    # 0 = Reiniciar, 1 = Salir


#funcion reiniciar juego
def reiniciar_juego():
    global jugador_x, jugador_y, puntaje, laseres, estado_juego
    global enemigo_x, enemigo_y

    jugador_x = 368
    jugador_y = 500
    puntaje = 0
    laseres.clear()

    for e in range(cantidad_enemigos):
        enemigo_x[e] = random.randint(0,736)
        enemigo_y[e] = random.randint(50,200)

    estado_juego = "jugando"

#menu final
def texto_final():
    titulo = fuente_final.render("JUEGO TERMINADO", True, (255,255,255))
    pantalla.blit(titulo, (100,200))

    opciones = ["Reiniciar", "Salir"]

    for i, opcion in enumerate(opciones):
        if i == opcion_seleccionada:
            color = (255,0,0)
        else:
            color = (255,255,255)

        texto_opcion = fuente.render(opcion, True, color)
        pantalla.blit(texto_opcion, (320, 300 + i * 40))

#funcion puntaje
def mostrar_puntaje(x,y):
    texto = fuente.render(f'Puntaje: {puntaje}', True, (255,255,255))
    pantalla.blit(texto, (x, y))

#funcion jugador
def jugador(x,y): #posiciona al jugador y esto se hace dentro del loop
    pantalla.blit(nave_jugador, (x,y))

#funcion enemigo
def enemigo(x,y,ene): #posiciona al enemigo
    pantalla.blit(nave_enemigo[ene], (x,y))

#funcion colision
def hay_colision (x_1,y_1,x_2,y_2):
    distancia = math.sqrt(math.pow(x_2-x_1, 2)+ math.pow(y_2-y_1,2))
    if distancia <= 20:
        return True
    else:
        return False


se_ejecuta = True

#este loop se ejecuta revisando todos y cada uno de los eventos que registremos
while se_ejecuta:

    pantalla.blit(fondo, (0, 0))

    #iteracion de los eventos en el loop
    for event in pygame.event.get():

        #evento cerrar ventana
        if event.type == pygame.QUIT:
            se_ejecuta = False

        #control del menu cuando termina el juego
        if estado_juego == "game_over":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    opcion_seleccionada = (opcion_seleccionada - 1) % 2
                if event.key == pygame.K_DOWN:
                    opcion_seleccionada = (opcion_seleccionada + 1) % 2
                if event.key == pygame.K_RETURN:
                    if opcion_seleccionada == 0:
                        reiniciar_juego()
                    else:
                        se_ejecuta = False

        #controles normales del jugador
        if estado_juego == "jugando":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    jugador_x_cambio = -0.5
                if event.key == pygame.K_RIGHT:
                    jugador_x_cambio = 0.5
                if event.key == pygame.K_SPACE:
                    sonido_laser=mixer.Sound(ruta_recurso("assets/laser.wav"))
                    sonido_laser.play()
                    nuevo_laser = {'x':jugador_x,'y':jugador_y,'velocidad': -5}
                    laseres.append(nuevo_laser)

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    jugador_x_cambio = 0

    #si el juego terminó solo mostramos menu
    if estado_juego == "game_over":
        texto_final()
        pygame.display.update()
        continue

    #modificar ubicacion jugador
    jugador_x += jugador_x_cambio

    #limites jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >=736:
        jugador_x = 736

    # modificar ubicacion enemigo
    for e in range(cantidad_enemigos):

        #fin del juego
        if enemigo_y[e] > 450 and estado_juego == "jugando":
            sonido_game_over.play()
            estado_juego = "game_over"
            break

        enemigo_x[e] += enemigo_x_cambio[e]

        # limites enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e]= 0.3
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.3
            enemigo_y[e] += enemigo_y_cambio[e]

        # colision
        for laser in laseres:
            if hay_colision(enemigo_x[e], enemigo_y[e], laser["x"], laser["y"]):
                sonido_colision=mixer.Sound(ruta_recurso("assets/colision.wav"))
                sonido_colision.set_volume(0.3)
                sonido_colision.play()

                laseres.remove(laser)
                puntaje += 1
                enemigo_x[e] = random.randint(0, 736)
                enemigo_y[e] = random.randint(50, 200)
                break

        enemigo(enemigo_x[e], enemigo_y[e],e)

    #movimiento bala
    for laser in laseres:
        laser["y"] += laser["velocidad"]
        pantalla.blit(laser_ima, (laser["x"] + 16, laser["y"] + 10))
        if laser["y"] < 0:
            laseres.remove(laser)

    jugador(jugador_x,jugador_y)

    #mostrar puntaje
    mostrar_puntaje(texto_x,texto_y)

    #actualizar
    pygame.display.update()

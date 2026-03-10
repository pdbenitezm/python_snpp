"""
4. Prueba el siguiente código:
(Ejemplo extraído de: https://code.intef.es/prop_didacticas/pygame-realizando-juegos-con
python/)
Copia desde la web el código final.
Agregar alguna personalización
"""

# Advertencia: Instalar python 3.12 por incompatibilidad con "setuptools" en las versiones más recientes de python.
# https://github.com/adang1345/PythonWindows


# Traceback (most recent call last):
# File "C:\Users\xxxx\AppData\Local\Temp\pip-install-9nhh5ijt\pygame_864d75814f4e498eb7b39a55eaa8a04e\buildconfig\vstools.py", line 4, in <module>
# from distutils.msvccompiler import MSVCCompiler, get_build_architecture
# ModuleNotFoundError: No module named 'distutils.msvccompiler'

import pygame
import requests
import sys
from io import BytesIO


def obtenerImg(url):  # para cargar imagenes sin tener que descargarlas manualmente
    response = requests.get(url)
    if response.status_code == 200:
        return BytesIO(response.content)
    else:
        sys.stderr.write(f"\nError al descargar la imagen: {response.status_code}\n")
        # print(f"Error al descargar la imagen: {response.status_code}")
    return None


pygame.init()
ventana = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Ejemplo 3")
ball = pygame.image.load(
    obtenerImg(
        "https://images.vexels.com/media/users/3/146850/isolated/lists/b314541f49ce483dd4c47d0142a47f77-icono-de-pelota-de-futbol-clasico.png",
    )
)
ball = pygame.transform.smoothscale(ball, (80, 80))
ballrect = ball.get_rect()
speed = [4, 4]
ballrect.move_ip(0, 0)
# Crea el objeto bate, y obtengo su rectángulo
bate = pygame.image.load(
    obtenerImg(
        "https://static.vecteezy.com/system/resources/thumbnails/010/975/682/small/blue-neon-button-glowing-neon-button-png.png",
    )
)
bate = pygame.transform.smoothscale(bate, (80, 70))
baterect = bate.get_rect()
# Pongo el bate en la parte inferior de la pantalla
baterect.move_ip(240, 400)
jugando = True
while jugando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            jugando = False
    # Compruebo si se ha pulsado alguna tecla
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        baterect = baterect.move(-3, 0)
    if keys[pygame.K_RIGHT]:
        baterect = baterect.move(3, 0)
    # Compruebo si hay colisión
    if baterect.colliderect(ballrect):
        speed[1] = -speed[1]

    ballrect = ballrect.move(speed)
    if ballrect.left < 0 or ballrect.right > ventana.get_width():
        speed[0] = -speed[0]
    if ballrect.top < 0 or ballrect.bottom > ventana.get_height():
        speed[1] = -speed[1]
    ventana.fill((252, 243, 207))
    ventana.blit(ball, ballrect)
    # Dibujo el bate
    ventana.blit(bate, baterect)
    pygame.display.flip()
    pygame.time.Clock().tick(120)
pygame.quit()

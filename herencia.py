
from p5 import *
from Config import *
from clases import *
import p5

rectangulo: Rectangulo
elipse: Elipse
coord_x = 0
coord_y = 0


def setup():
    global rectangulo
    global elipse
    
    size(ALTURA,BASE)
    rectangulo = Rectangulo()
    rectangulo.color = (200,200,200)
    elipse = Elipse()

def draw():
    global mouse_button, coord_x
    background(*COLOR_FONDO)
    rectangulo.dibujar(coord_x, coord_y)
    mover()
    
def mover():
    global coord_x, coord_y
    global key
    print(f"tecla: {key}")
    if key == "RIGHT":
        coord_x+=5
    elif key == "LEFT":
        coord_x-=5
    elif key == "DOWN":
        coord_y+=5
    elif key == "UP":
        coord_y-=5


# def key_pressed():
#     global coord_x, coord_y
#     global key
#     print(f"tecla: {key}")
#     if key == "RIGHT":
#         coord_x+=5
#     elif key == "LEFT":
#         coord_x-=5
#     elif key == "DOWN":
#         coord_y+=5
#     elif key == "UP":
#         coord_y-=5
        




# def mouse_wheel():
#     rectangulo.dimension.altura+=5    
#     rectangulo.dimension.base+=5
#     rectangulo.dibujar(mouse_x, mouse_y)
    
# def mouse_dragged():
#     rectangulo.dimension.altura=100    
#     rectangulo.dimension.base=200
#     rectangulo.dibujar(mouse_x, mouse_y)
    
# def mouse_moved():
#     elipse.dimension.altura=100    
#     elipse.dimension.base=200
#     elipse.dibujar(mouse_x, mouse_y)

# def mouse_pressed():
#     print("Presionado")
#     rectangulo.dibujar(mouse_x, mouse_y)

# def mouse_released():
#     print("Liberado")
#     elipse.dibujar(mouse_x, mouse_y)

run()
from os import *
from p5 import *
from Config import *
from clases import *

rectangulo: Rectangulo
elipse: Elipse

def setup():
    global rectangulo
    global elipse
    size(ALTURA,BASE)
    rectangulo = Rectangulo()
    elipse = Elipse()

def draw():
    background(*COLOR_FONDO)
    rectangulo.dibujar()
    elipse.dibujar()

run()
from p5 import *

#Clases base
class Borde:
    def __init__(self, color=(0,0,0), grosor=2):
        self._color = color
        self._grosor = grosor

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value

    @property
    def grosor(self):
        return self._grosor

    @grosor.setter
    def grosor(self, value):
        self._grosor = value
    
    def __str__(self):
        return f"Borde[color = {self.color}, grosor = {self.grosor}]"    

class Posicion:
    def __init__(self, coordX=0, coordY=0):
        self._coordX = coordX
        self._coordY = coordY

    @property
    def coordX(self):
        return self._coordX

    @coordX.setter
    def coordX(self, value):
        self._coordX = value

    @property
    def coordY(self):
        return self._coordY

    @coordY.setter
    def coordY(self, value):
        self._coordY = value

class Dimension:
    def __init__(self, base=100, altura=100):
        self._base = base
        self._altura = altura

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self, value):
        self._base = value

    @property
    def altura(self):
        return self._altura

    @altura.setter
    def altura(self, value):
        self._altura = value
#Fin de clases base

#Clases de objetos
#Clase Rectangulo
class Rectangulo:
    def __init__(self, borde=None, posicion=None, dimension=None, color=(255,255,255)):
        self._borde = borde if borde is not None else Borde()
        self._posicion = posicion if posicion is not None else Posicion()
        self._dimension = dimension if dimension is not None else Dimension()
        self._color = color

    @property
    def borde(self):
        return self._borde

    @borde.setter
    def borde(self, value):
        self._borde = value

    @property
    def posicion(self):
        return self._posicion

    @posicion.setter
    def posicion(self, value):
        self._posicion = value

    @property
    def dimension(self):
        return self._dimension

    @dimension.setter
    def dimension(self, value):
        self._dimension = value

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value
        
    def dibujar(self):
        #define grosor de borde
        grosor = self.borde.grosor
        #define color de borde
        colorBorde=self.borde.color
        #define color de relleno
        colorRelleno = self.color
        #define origen en x
        origenX = self.posicion.coordX
        #define origen en y
        origenY = self.posicion.coordY
        #define pixeles de la base
        base = self.dimension.base
        #define pixeles de la altura
        altura = self.dimension.altura
        
        stroke(*colorBorde)
        stroke_weight(grosor)
        fill(*colorRelleno)
        rect(origenX, origenY, base, altura)
    
    def dibujar(self,x, y):
        #define grosor de borde
        grosor = self.borde.grosor
        #define color de borde
        colorBorde=self.borde.color
        #define color de relleno
        colorRelleno = self.color
        #define origen en x
        origenX = self.posicion.coordX
        #define origen en y
        origenY = self.posicion.coordY
        #define pixeles de la base
        base = self.dimension.base
        #define pixeles de la altura
        altura = self.dimension.altura
        
        stroke(*colorBorde)
        stroke_weight(grosor)
        fill(*colorRelleno)
        rect(x, y, base, altura)
    
        
#Fin de clase Rectangulo    

#Clase Elipse
class Elipse:
    def __init__(self, borde=None, posicion=None, dimension=None, color=(255,255,255)):
        self._borde = borde if borde is not None else Borde()
        self._posicion = posicion if posicion is not None else Posicion()
        self._dimension = dimension if dimension is not None else Dimension()
        self._color = color

    @property
    def borde(self):
        return self._borde

    @borde.setter
    def borde(self, value):
        self._borde = value

    @property
    def posicion(self):
        return self._posicion

    @posicion.setter
    def posicion(self, value):
        self._posicion = value

    @property
    def dimension(self):
        return self._dimension

    @dimension.setter
    def dimension(self, value):
        self._dimension = value

    @property
    def color(self):
        return self._color

    @color.setter
    def color(self, value):
        self._color = value
    
    def dibujar(self):
        #define grosor de borde
        grosor = self.borde.grosor
        #define color de borde
        colorBorde=self.borde.color
        #define color de relleno
        colorRelleno = self.color
        #define origen en x
        origenX = self.posicion.coordX
        #define origen en y
        origenY = self.posicion.coordY
        #define pixeles de la base
        base = self.dimension.base
        #define pixeles de la altura
        altura = self.dimension.altura
        
        stroke(*colorBorde)
        stroke_weight(grosor)
        fill(*colorRelleno)
        ellipse(origenX, origenY, base, altura)
    
    def dibujar(self,x, y):
        #define grosor de borde
        grosor = self.borde.grosor
        #define color de borde
        colorBorde=self.borde.color
        #define color de relleno
        colorRelleno = self.color
        #define origen en x
        origenX = self.posicion.coordX
        #define origen en y
        origenY = self.posicion.coordY
        #define pixeles de la base
        base = self.dimension.base
        #define pixeles de la altura
        altura = self.dimension.altura
        
        stroke(*colorBorde)
        stroke_weight(grosor)
        fill(*colorRelleno)
        ellipse(x, y, base, altura)
#Fin de la clase Elipse
#Fin de clases objetos
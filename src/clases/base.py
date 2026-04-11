"""
Aqui van las clases abstractas.

1. La Clase Abstracta (El "Plano" o "Idea")
Imagina que la clase abstracta es como el concepto general
 de un Pokémon. Sabes que todos los Pokémon deben "hablar" 
 y "actualizar sus stats", pero no sabes cómo lo hace cada 
 uno de forma específica.

No puedes crear un objeto directamente de ella. No puedes 
decir: mi_poke = PokemonBase(), porque no existe un Pokémon 
que sea "solo base".

Sirve para obligarte a ti y a tu compañero a seguir las 
mismas reglas.

RECUERDA QUE HAY QUE BORRAR ESTO ANTES DE ENTREGARLO
"""

from abc import ABC, abstractmethod

class PokemonBase(ABC):
    def __init__(self, nombre="Sin pokemon", descripcion="No descripcion", ataque=0, defensa=0, vida=0, nivel=0, evolucion=1, atrapado=False):
        self.nombre = nombre
        self.descripcion = descripcion
        self.ataque = ataque
        self.defensa = defensa
        self.vida = vida
        self.nivel = nivel
        self.evolucion = evolucion
        self.atrapado = atrapado

    @abstractmethod
    def hablar(self):
        pass
        
    @abstractmethod
    def actualizar(self):
        pass

    @abstractmethod
    def detallesPokemon(self):
        pass

    @abstractmethod
    def entrenar(self):
        pass

class Entrenamiento(ABC):
    @abstractmethod
    def subirAtaque(self):
        pass

    @abstractmethod
    def subirDefensa(self):
        pass

    @abstractmethod
    def subirVida(self):
        pass
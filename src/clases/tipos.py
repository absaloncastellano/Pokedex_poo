"""
aqui agua, fuwrgo, etc
"""

from clases.Datos_pokemon import PokemonConEntrenamiento

class PokemonAgua(PokemonConEntrenamiento):
    def __init__(self, nombre, descripcion, ataque, defensa, vida):
        super().__init__(nombre, descripcion, ataque, defensa, vida)
        self.ataque_especial = "Hidrobomba"

    def actualizar(self):
        self.ataque += 18
        self.defensa += 18
        self.vida += 18

class PokemonFuego(PokemonConEntrenamiento):
    def __init__(self, nombre, descripcion, ataque, defensa, vida):
        super().__init__(nombre, descripcion, ataque, defensa, vida)
        self.ataque_especial = "Lanzallamas"

    def actualizar(self):
        self.ataque += 20
        self.defensa += 20
        self.vida += 20

class PokemonElectrico(PokemonConEntrenamiento):
    def __init__(self, nombre, descripcion, ataque, defensa, vida):
        super().__init__(nombre, descripcion, ataque, defensa, vida)
        self.ataque_especial = "Impactrueno"
    
    def actualizar(self):
        self.ataque += 25
        self.defensa += 25
        self.vida += 25

class PokemonHierba(PokemonConEntrenamiento):
    def __init__(self, nombre, descripcion, ataque, defensa, vida):
        super().__init__(nombre, descripcion, ataque, defensa, vida)
        self.ataque_especial = "Látigo Cepa"
    
    def actualizar(self):
        self.ataque += 15
        self.defensa += 15
        self.vida += 15
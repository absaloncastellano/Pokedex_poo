"""
aqui las clase concreta.
2. La Clase Concreta (La "Realidad")
Una Clase Concreta es una clase que sí se puede instanciar
(es decir, de la que sí puedes crear objetos).

Es la clase que hereda de la abstracta y rellena los huecos.
En tu proyecto, la clase Pokemon es la clase concreta porque
ahí es donde realmente escribes el código de la función 
hablar() y entrenar().
"""

from clases.base import PokemonBase, Entrenamiento

class Pokemon(PokemonBase):
    def detallesPokemon(self):
        print(f"\n--- Detalles de {self.nombre} ---")
        print(f"Descripción: {self.descripcion}")
        print(f"Ataque: {self.ataque} | Defensa: {self.defensa} | Vida: {self.vida}")
        print(f"Nivel: {self.nivel} | Evolución: {self.evolucion}/3")
        print(f"Atrapado: {'Sí' if self.atrapado else 'No'}")

    def hablar(self):
        print(f"¡{self.nombre}, {self.nombre}!")

    def entrenar(self):
        self.ataque += 10
        self.defensa += 10
        self.vida += 10
        self.nivel += 10

        if self.nivel >= 100 and self.evolucion < 3:
            self.nivel = 0
            self.evolucion += 1

            if hasattr(self, "lista_evolucion"):
                self.nombre=self.lista_evolucion[self.evolucion-1]
                print(f"Increible! ahora es un {self.nombre}")

    def subirAtaque(self):
        self.ataque += 20

    def subirDefensa(self):
        self.defensa += 20

    def subirVida(self):
        self.vida += 20

    def actualizar(self):
        self.ataque += 20
        self.defensa += 20
        self.vida += 20

class PokemonConEntrenamiento(Pokemon, Entrenamiento):
    # Hereda todo de Pokemon y cumple el contrato de Entrenamiento
    pass
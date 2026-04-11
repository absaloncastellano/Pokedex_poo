from clases.tipos import PokemonAgua, PokemonFuego, PokemonElectrico, PokemonHierba
from clases.Pokemons import Pokedex


def iniciar_juego():
    print("--- BIENVENIDO A LA POKÉDEX ---")
    nombre_entrenador = input("¿Cuál es tu nombre, entrenador?: ")
    print(f"\nHola {nombre_entrenador}. No tienes Pokémon aún.")

    print("Elige un compañero inicial:")
    print("1. Agua (Squirtle)")
    print("2. Fuego (Charmander)")
    print("3. Eléctrico (Pikachu)")
    print("4. Hierba (Bulbasaur)")

    opcion = input("Selecciona un número: ")

    if opcion == "1":   
        datos = Pokedex("squirtle")
        mi_poki=PokemonAgua(datos["evolucion"][0],datos["descripcion"],datos["ataque"],datos["defemsa"],datos["vida"])
    elif opcion == "2":
        datos = Pokedex("Charmander")
        mi_poki=PokemonFuego(datos["evolucion"][0],datos["descripcion"],datos["ataque"],datos["defemsa"],datos["vida"])
    elif opcion == "3":
        datos = Pokedex("pikachu")
        mi_poki=PokemonElectrico(datos["evolucion"][0],datos["descripcion"],datos["ataque"],datos["defemsa"],datos["vida"])
    else:
        datos = Pokedex("bulbasaur")
        mi_poki=PokemonHierba(datos["evolucion"][0],datos["descripcion"],datos["ataque"],datos["defemsa"],datos["vida"])

    mi_poki.lista_evolucion = datos["evolucion"]
    return mi_poki

def menu_entrenamiento(mi_poki):
    while True:
        print("\n--- MENÚ DE ENTRENAMIENTO ---")
        print("1. Entrenamiento Normal (Ataque, Defensa, Nivel)")
        print("2. Entrenamiento Individual (Ataque o Defensa o Vida)")
        print("3. Entrenamiento Intensivo (Ataque, Defensa y Vida con Boost)")
        print("4. Entrenamiento Personalizado (Valores manuales)")
        print("5. Volver al menú principal")

        opc_ent = input("Elige un entrenamiento: ")

        if opc_ent == "1":
            mi_poki.entrenar()
        elif opc_ent == "2":
            print("1. Subir Ataque | 2. Subir Defensa | 3. Subir Vida")
            sub = input("¿Qué stats subir?: ")
            if sub == "1": mi_poki.subirAtaque()
            elif sub == "2": mi_poki.subirDefensa()
            elif sub == "3": mi_poki.subirVida()
        elif opc_ent == "3":
            mi_poki.actualizar()
        elif opc_ent == "4":
            mi_poki.ataque = int(input("Nuevo Ataque: "))
            mi_poki.defensa = int(input("Nueva Defensa: "))
            mi_poki.vida = int(input("Nueva Vida: "))
        elif opc_ent == "5":
            break

        print(f"\nStats actuales -> ATK: {mi_poki.ataque} | DEF: {mi_poki.defensa} | HP: {mi_poki.vida}")

def menu_principal():
    poki_jugador = iniciar_juego()
    
    while True:
        print("\n--- Menú Pokedex ---")
        print("1. Detalles de mi Pokémon")
        print("2. Hablar Pokémon")
        print("3. Entrenamiento")
        print("4. Combatir")
        print("5. Ver Pokémon Atrapados")
        print("6. Crear Pokémon Enemigo")
        print("7. Salir")

        opc = input("Elige una opción: ")

        if opc == "1":
            poki_jugador.detallesPokemon()
        elif opc == "2":
            poki_jugador.hablar()
        elif opc == "3":
            menu_entrenamiento(poki_jugador)
        elif opc == "7":
            print("Cerrando Pokédex... ¡Hasta luego!")
            break

if __name__ == "__main__":
    menu_principal()
# pokedex.py

while True:
    try:
        pokemon = input("Introduce el nombre de un Pokémon: ").strip()

        # Validar que no esté vacío
        if pokemon == "":
            raise ValueError("No puedes dejar el campo vacío.")

        # Validar que no sean números
        if pokemon.isdigit():
            raise ValueError("Debes ingresar texto, no números.")

        # Validar caracteres prohibidos
        if not pokemon.replace(" ", "").isalpha():
            raise ValueError("El nombre contiene caracteres no permitidos.")

        print(f"✅ Pokémon encontrado: {pokemon.title()}")
        break

    except ValueError as error:
        print(f"x Error: {error}")

    except KeyboardInterrupt:
        print("\nx Operación cancelada por el usuario.")
        break

    finally:
        print("Sistema de búsqueda Pokémon activo.\n")
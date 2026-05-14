
usuarios: dict[str, dict] = {
    "USR-001": {"nombre": "Carlos", "edad": 22},
    "USR-002": {"nombre": "María", "edad": 19},
    "USR-003": {"nombre": "Juan", "edad": 25},
    "USR-004": {"nombre": "Valentina", "edad": 21},
    "USR-005": {"nombre": "Andrés", "edad": 28},
    "USR-006": {"nombre": "Camila", "edad": 23},
    "USR-007": {"nombre": "Santiago", "edad": 20},
    "USR-008": {"nombre": "Laura", "edad": 24},
    "USR-009": {"nombre": "Miguel", "edad": 27},
    "USR-010": {"nombre": "Daniela", "edad": 18},
    "USR-011": {"nombre": "Kevin", "edad": 26},
    "USR-012": {"nombre": "Paula", "edad": 22},
    "USR-013": {"nombre": "Julián", "edad": 29},
    "USR-014": {"nombre": "Natalia", "edad": 20},
    "USR-015": {"nombre": "Cristian", "edad": 31},
    "USR-016": {"nombre": "Isabella", "edad": 19},
    "USR-017": {"nombre": "Sebastián", "edad": 24},
    "USR-018": {"nombre": "Tatiana", "edad": 27},
    "USR-019": {"nombre": "Nicolás", "edad": 23},
    "USR-020": {"nombre": "Sara", "edad": 21},
    "USR-021": {"nombre": "Diego", "edad": 30},
    "USR-022": {"nombre": "Karen", "edad": 22},
    "USR-023": {"nombre": "Felipe", "edad": 26},
    "USR-024": {"nombre": "Danna Sofia", "edad": 17},
    "USR-025": {"nombre": "Maria Alejandra", "edad": 16},
    "USR-026": {"nombre": "Mateo", "edad": 18}
}

class UsuarioNoEncontradoError(Exception):
    pass

def registrar_usuario(nombre, edad):

    try:

        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío")

        edad = int(edad)

        if edad <= 0:
            raise ValueError("La edad debe ser mayor que cero")

        # Generar ID automático
        nuevo_id = f"USR-{len(usuarios) + 1:03}"

        usuarios[nuevo_id] = {
            "nombre": nombre,
            "edad": edad
        }

        print("Usuario registrado correctamente")

    except ValueError as error:
        print(f"Error: {error}")

    finally:
        print("Operación de registro finalizada")


def listar_usuarios():

    try:
        if not usuarios:
            print("No hay usuarios registrados")
            return

        print("\nLista de usuarios:")

        for codigo, datos in usuarios.items():

            print(
                f"{codigo} -> "
                f"{datos['nombre']} "
                f"({datos['edad']} años)"
            )

    finally:
        print("Operación de Listar finalizada")
    


def buscar_usuario(nombre):

    try:

        for codigo, datos in usuarios.items():

            if datos["nombre"].lower() == nombre.lower():

                print(
                    f"Usuario encontrado:\n"
                    f"{codigo} -> "
                    f"{datos['nombre']} "
                    f"({datos['edad']} años)"
                )

                return

        raise UsuarioNoEncontradoError(
            "El usuario no fue encontrado"
        )

    except UsuarioNoEncontradoError as error:
        print(f"Error: {error}")

    finally:
        print("Búsqueda finalizada")
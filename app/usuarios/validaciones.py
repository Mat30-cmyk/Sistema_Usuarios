def validar_nombre(nombre):

    if not nombre.strip():
        raise ValueError(
            "El nombre no puede estar vacío"
        )

def validar_edad(edad):

    if edad <= 0:
        raise ValueError(
            "La edad debe ser mayor que cero"
        )
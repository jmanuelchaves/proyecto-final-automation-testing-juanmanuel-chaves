def validacion(respuesta, status_code):
    """
        Verifica el codigo de estado HTTP de la respuesta
    """
    assert respuesta.status_code == status_code, (
        f"La respuesta esperada es http:{status_code}, "
        f"La respuesta recibida fue: {respuesta.status_code}"
    )


def validar_campos(datos, campos):
    """
        Verifica que el JSON (dict) tenga todos los campos indicados
    """
    faltantes = [campo for campo in campos if campo not in datos]
    assert not faltantes, f"Faltan campos en la respuesta: {faltantes}"

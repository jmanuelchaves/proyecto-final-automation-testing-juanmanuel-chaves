import pytest

from metodos_http import (
    actualizar_publicacion,
    crear_publicacion,
    eliminar_publicacion,
    obtener_endpoint_inexistente,
    obtener_publicacion,
    obtener_publicaciones_de_usuario,
    obtener_usuario,
)
from utils.helpers import logger
from validaciones import validacion, validar_campos

DATOS_NUEVA_PUBLICACION = {
    "title": "Título de publicación CREADA",
    "body": "CUERPO de la publicación",
    "userId": 1,
}

DATOS_PUBLICACION_ACTUALIZADA = {
    "id": 1,
    "title": "Título ACTUALIZADO",
    "body": "CUERPO actualizado",
    "userId": 1,
}


# GET
@pytest.mark.parametrize("id_publicacion", [1, 2, 3])
def test_obtener_publicacion(id_publicacion):
    logger.info("Iniciando la peticion GET de la publicacion %s", id_publicacion)
    respuesta = obtener_publicacion(id_publicacion)

    # validar http
    validacion(respuesta, 200)

    # validar estructura y contenido
    datos = respuesta.json()
    assert isinstance(datos, dict)
    validar_campos(datos, ["userId", "id", "title", "body"])

    assert datos["id"] == id_publicacion
    assert isinstance(datos["title"], str) and datos["title"] != ""


# POST
def test_crear_publicacion():
    logger.info("Iniciando la peticion POST")
    respuesta = crear_publicacion(DATOS_NUEVA_PUBLICACION)

    validacion(respuesta, 201)

    datos = respuesta.json()
    validar_campos(datos, ["id", "title", "body", "userId"])

    assert datos["title"] == DATOS_NUEVA_PUBLICACION["title"]
    assert datos["body"] == DATOS_NUEVA_PUBLICACION["body"]
    assert datos["userId"] == DATOS_NUEVA_PUBLICACION["userId"]


# PUT
def test_actualizar_publicacion():
    logger.info("Iniciando la peticion PUT")
    respuesta = actualizar_publicacion(1, DATOS_PUBLICACION_ACTUALIZADA)

    validacion(respuesta, 200)

    datos = respuesta.json()
    assert datos["id"] == 1
    assert datos["title"] == DATOS_PUBLICACION_ACTUALIZADA["title"]
    assert datos["body"] == DATOS_PUBLICACION_ACTUALIZADA["body"]


# DELETE
def test_eliminar_publicacion():
    logger.info("Iniciando la peticion DELETE")
    respuesta = eliminar_publicacion(1)

    validacion(respuesta, 200)

    datos = respuesta.json()
    assert isinstance(datos, dict)
    assert datos == {}, "ERROR: la API debería devolver un objeto vacío al eliminar"


# ESCENARIOS DE ERROR
def test_obtener_endpoint_inexistente():
    logger.info("Iniciando la peticion GET a un endpoint inexistente")
    respuesta = obtener_endpoint_inexistente()

    validacion(respuesta, 404)


def test_obtener_publicacion_inexistente():
    logger.info("Iniciando la peticion GET de una publicacion que no existe")
    respuesta = obtener_publicacion(9999)

    validacion(respuesta, 404)
    assert respuesta.json() == {}


# ENCADENAMIENTO: cada peticion usa un dato de la anterior
def test_encadenado_publicacion_usuario_y_sus_publicaciones():
    logger.info("Paso 1: obtener la publicacion 1")
    respuesta_publicacion = obtener_publicacion(1)
    validacion(respuesta_publicacion, 200)
    publicacion = respuesta_publicacion.json()
    id_usuario = publicacion["userId"]

    logger.info("Paso 2: obtener el usuario autor (id %s)", id_usuario)
    respuesta_usuario = obtener_usuario(id_usuario)
    validacion(respuesta_usuario, 200)
    usuario = respuesta_usuario.json()
    validar_campos(usuario, ["id", "name", "email"])
    assert usuario["id"] == id_usuario

    logger.info("Paso 3: obtener las publicaciones de ese usuario")
    respuesta_publicaciones = obtener_publicaciones_de_usuario(id_usuario)
    validacion(respuesta_publicaciones, 200)
    publicaciones = respuesta_publicaciones.json()

    assert all(p["userId"] == id_usuario for p in publicaciones)
    assert publicacion["id"] in [p["id"] for p in publicaciones]

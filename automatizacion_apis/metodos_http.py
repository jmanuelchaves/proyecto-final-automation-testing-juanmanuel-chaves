import requests

URL = "https://jsonplaceholder.typicode.com"
POSTS = f"{URL}/posts"
TIMEOUT = 10  # segundos; evita que un test quede colgado si la API no responde


# GET
def obtener_publicacion(id_publicacion=1):
    return requests.get(f"{POSTS}/{id_publicacion}", timeout=TIMEOUT)


def obtener_publicaciones_de_usuario(id_usuario):
    return requests.get(POSTS, params={"userId": id_usuario}, timeout=TIMEOUT)


def obtener_usuario(id_usuario):
    return requests.get(f"{URL}/users/{id_usuario}", timeout=TIMEOUT)


def obtener_endpoint_inexistente():
    return requests.get(f"{URL}/endpoint_loco", timeout=TIMEOUT)


# POST
def crear_publicacion(datos):
    return requests.post(POSTS, json=datos, timeout=TIMEOUT)


# PUT
def actualizar_publicacion(id_publicacion, datos):
    return requests.put(f"{POSTS}/{id_publicacion}", json=datos, timeout=TIMEOUT)


# DELETE
def eliminar_publicacion(id_publicacion=1):
    return requests.delete(f"{POSTS}/{id_publicacion}", timeout=TIMEOUT)

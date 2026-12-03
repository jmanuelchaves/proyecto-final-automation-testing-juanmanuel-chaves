# Datos de prueba para los tests de saucedemo.com
# Cada lista alimenta un @pytest.mark.parametrize en tests/test_saucedemo.py

# Usuario que usan los tests que solo necesitan estar logueados
USUARIO_VALIDO = ("standard_user", "secret_sauce")

# Producto que usan los flujos de carrito y checkout
PRODUCTO_BASE = "Sauce Labs Backpack"


# LOGIN EXITOSO: (usuario, password)
datos_login_exitoso = [
    ("standard_user", "secret_sauce"),
    ("problem_user", "secret_sauce"),
    ("performance_glitch_user", "secret_sauce"),
]

# LOGIN INVALIDO: (usuario, password, texto que debe contener el mensaje de error)
datos_login_invalido = [
    ("standard_user", "secret_saucer", "Username and password do not match"),
    ("usuario_inexistente", "secret_sauce", "Username and password do not match"),
    ("locked_out_user", "secret_sauce", "this user has been locked out"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
]

# CARRITO: nombres exactos de los productos
datos_productos = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
]

# ORDENAMIENTO: valores del selector (az, za, lohi = precio menor a mayor, hilo = mayor a menor)
datos_orden = ["az", "za", "lohi", "hilo"]

# CHECKOUT EXITOSO: (nombre, apellido, codigo_postal)
datos_checkout_exitoso = [
    ("Juan", "Perez", "5000"),
    ("Maria", "Gomez", "1000"),
]

# CHECKOUT INVALIDO: (nombre, apellido, codigo_postal, texto que debe contener el error)
datos_checkout_invalido = [
    ("", "Perez", "5000", "First Name is required"),
    ("Juan", "", "5000", "Last Name is required"),
    ("Juan", "Perez", "", "Postal Code is required"),
]

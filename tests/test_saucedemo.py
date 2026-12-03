import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from data.datos import (
    PRODUCTO_BASE,
    USUARIO_VALIDO,
    datos_checkout_exitoso,
    datos_checkout_invalido,
    datos_login_exitoso,
    datos_login_invalido,
    datos_orden,
    datos_productos,
)

from pages.LoginPage import LoginPage
from pages.InventoryPage import InventoryPage
from pages.checkoutPage import CheckoutPage

from utils.helpers import logger

URL = "https://www.saucedemo.com/"


def iniciar_sesion(driver):
    """
        Abre saucedemo y se loguea con el usuario valido.
        Lo usan todos los tests que necesitan empezar logueados.
    """
    driver.get(URL)
    LoginPage(driver).hacer_login(*USUARIO_VALIDO)
    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))


# ---------- LOGIN ----------

@pytest.mark.parametrize("usuario,password", datos_login_exitoso)
def test_01_login_exitoso(driver, usuario, password):
    logger.info("Iniciando login exitoso con usuario: %s", usuario)
    login = LoginPage(driver)

    driver.get(URL)
    logger.info("Completando credenciales.....")
    login.hacer_login(usuario, password)

    WebDriverWait(driver, 10).until(EC.url_contains("inventory.html"))
    logger.info("Verificando redireccion exitosa")
    assert "/inventory.html" in driver.current_url, "ERROR: No se redirigió a /inventory.html"
    assert InventoryPage(driver).obtener_titulo() == "Products"


@pytest.mark.parametrize("usuario,password,error_esperado", datos_login_invalido)
def test_02_login_invalido(driver, usuario, password, error_esperado):
    logger.info("Iniciando login invalido con usuario: '%s'", usuario)
    login = LoginPage(driver)

    driver.get(URL)
    login.hacer_login(usuario, password)

    mensaje = login.obtener_mensaje_error()
    logger.info("Mensaje de error obtenido: %s", mensaje)
    assert error_esperado in mensaje, f"ERROR: se esperaba '{error_esperado}' y apareció '{mensaje}'"
    assert "/inventory.html" not in driver.current_url, "ERROR: el login inválido no debería ingresar al inventario"


# ---------- INVENTARIO ----------

def test_03_logo_inventario(driver):
    logger.info("Verificando el logo del inventario")
    iniciar_sesion(driver)

    assert InventoryPage(driver).obtener_logo() == "Swag Labs"


def test_04_cantidad_productos(driver):
    logger.info("Verificando la cantidad de productos")
    iniciar_sesion(driver)

    assert InventoryPage(driver).obtener_cantidad_productos() == 6


@pytest.mark.parametrize("criterio", datos_orden)
def test_05_ordenar_productos(driver, criterio):
    logger.info("Ordenando productos con criterio: %s", criterio)
    iniciar_sesion(driver)
    inventory = InventoryPage(driver)

    inventory.ordenar_productos(criterio)

    if criterio == "az":
        nombres = inventory.obtener_nombres_productos()
        assert nombres == sorted(nombres), "ERROR: los productos no están ordenados de A a Z"
    elif criterio == "za":
        nombres = inventory.obtener_nombres_productos()
        assert nombres == sorted(nombres, reverse=True), "ERROR: los productos no están ordenados de Z a A"
    elif criterio == "lohi":
        precios = inventory.obtener_precios_productos()
        assert precios == sorted(precios), "ERROR: los precios no están de menor a mayor"
    elif criterio == "hilo":
        precios = inventory.obtener_precios_productos()
        assert precios == sorted(precios, reverse=True), "ERROR: los precios no están de mayor a menor"


# ---------- CARRITO ----------

@pytest.mark.parametrize("producto", datos_productos)
def test_06_agregar_producto_al_carrito(driver, producto):
    logger.info("Agregando al carrito: %s", producto)
    iniciar_sesion(driver)
    inventory = InventoryPage(driver)

    inventory.agregar_producto_al_carrito(producto)
    assert inventory.obtener_cantidad_carrito() == 1, "ERROR: el contador del carrito no marca 1"

    logger.info("Verificando el producto dentro del carrito")
    inventory.ir_al_carrito()
    assert producto in CheckoutPage(driver).obtener_nombres_productos_carrito()


def test_07_remover_producto_del_carrito(driver):
    logger.info("Agregando y removiendo: %s", PRODUCTO_BASE)
    iniciar_sesion(driver)
    inventory = InventoryPage(driver)

    inventory.agregar_producto_al_carrito(PRODUCTO_BASE)
    inventory.remover_producto_del_carrito(PRODUCTO_BASE)

    assert inventory.obtener_cantidad_carrito() == 0, "ERROR: el carrito debería quedar vacío"


# ---------- CHECKOUT ----------

@pytest.mark.parametrize("nombre,apellido,codigo_postal", datos_checkout_exitoso)
def test_08_compra_completa(driver, nombre, apellido, codigo_postal):
    logger.info("Compra completa con: %s %s", nombre, apellido)
    iniciar_sesion(driver)
    inventory = InventoryPage(driver)
    checkout = CheckoutPage(driver)

    inventory.agregar_producto_al_carrito(PRODUCTO_BASE)
    inventory.ir_al_carrito()
    checkout.presionar_checkout()

    logger.info("Completando datos de envio")
    checkout.completar_datos_envio(nombre, apellido, codigo_postal)

    logger.info("Verificando el resumen de la compra")
    assert "checkout-step-two" in driver.current_url
    assert checkout.obtener_subtotal() + checkout.obtener_impuesto() == pytest.approx(
        checkout.obtener_total()
    ), "ERROR: subtotal + impuesto no coincide con el total"

    checkout.presionar_finalizar()
    assert checkout.obtener_mensaje_confirmacion() == "Thank you for your order!"


@pytest.mark.parametrize("nombre,apellido,codigo_postal,error_esperado", datos_checkout_invalido)
def test_09_checkout_datos_incompletos(driver, nombre, apellido, codigo_postal, error_esperado):
    logger.info("Checkout con datos incompletos: '%s' '%s' '%s'", nombre, apellido, codigo_postal)
    iniciar_sesion(driver)
    inventory = InventoryPage(driver)
    checkout = CheckoutPage(driver)

    inventory.agregar_producto_al_carrito(PRODUCTO_BASE)
    inventory.ir_al_carrito()
    checkout.presionar_checkout()
    checkout.completar_datos_envio(nombre, apellido, codigo_postal)

    mensaje = checkout.obtener_mensaje_error()
    assert error_esperado in mensaje, f"ERROR: se esperaba '{error_esperado}' y apareció '{mensaje}'"
    assert "checkout-step-one" in driver.current_url, "ERROR: no debería avanzar al resumen"


# ---------- LOGOUT ----------

def test_10_logout(driver):
    logger.info("Cerrando sesion")
    iniciar_sesion(driver)

    InventoryPage(driver).cerrar_sesion()

    WebDriverWait(driver, 10).until(EC.url_to_be(URL))
    assert driver.current_url == URL, "ERROR: no volvió a la pantalla de login"

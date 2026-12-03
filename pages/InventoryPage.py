from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


# CREO LA CLASE INVENTORYPAGE (https://www.saucedemo.com/inventory.html)
class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

        # LOCALIZADORES
        self.logo = (By.CLASS_NAME, "app_logo")
        self.titulo = (By.CLASS_NAME, "title")
        self.productos = (By.CLASS_NAME, "inventory_item")
        self.nombres_productos = (By.CLASS_NAME, "inventory_item_name")
        self.precios_productos = (By.CLASS_NAME, "inventory_item_price")
        self.selector_orden = (By.CLASS_NAME, "product_sort_container")
        self.carrito = (By.CLASS_NAME, "shopping_cart_link")
        self.carrito_contador = (By.CLASS_NAME, "shopping_cart_badge")
        self.menu_boton = (By.ID, "react-burger-menu-btn")
        self.logout_link = (By.ID, "logout_sidebar_link")

    # ---------- LOCALIZADORES DINAMICOS ----------
    # En saucedemo los botones se identifican con el nombre del producto:
    # "Sauce Labs Backpack" -> add-to-cart-sauce-labs-backpack

    def _slug(self, nombre_producto):
        return nombre_producto.lower().replace(" ", "-")

    def _boton_agregar(self, nombre_producto):
        return (By.CSS_SELECTOR, f"[data-test='add-to-cart-{self._slug(nombre_producto)}']")

    def _boton_remover(self, nombre_producto):
        return (By.CSS_SELECTOR, f"[data-test='remove-{self._slug(nombre_producto)}']")

    # ---------- ACCIONES ----------

    def obtener_logo(self):
        """
            Devuelve el texto del logo
        """
        return self.driver.find_element(*self.logo).text

    def obtener_titulo(self):
        """
            Devuelve el titulo de la seccion (ej: Products)
        """
        return self.driver.find_element(*self.titulo).text

    def obtener_cantidad_productos(self):
        """
            Devuelve cuantos productos se muestran en el inventario
        """
        return len(self.driver.find_elements(*self.productos))

    def obtener_nombres_productos(self):
        """
            Devuelve una lista con los nombres de los productos
        """
        elementos = self.driver.find_elements(*self.nombres_productos)
        return [elemento.text for elemento in elementos]

    def obtener_precios_productos(self):
        """
            Devuelve una lista de precios como numeros (ej: [29.99, 9.99])
        """
        elementos = self.driver.find_elements(*self.precios_productos)
        return [float(elemento.text.replace("$", "")) for elemento in elementos]

    def agregar_producto_al_carrito(self, nombre_producto):
        self.driver.find_element(*self._boton_agregar(nombre_producto)).click()

    def remover_producto_del_carrito(self, nombre_producto):
        self.driver.find_element(*self._boton_remover(nombre_producto)).click()

    def obtener_cantidad_carrito(self):
        """
            Devuelve el numero del icono del carrito (0 si esta vacio).
            El contador no existe cuando el carrito esta vacio, y como el
            driver tiene implicitly_wait(10), find_elements esperaria 10 segundos.
            Por eso se desactiva la espera un momento y despues se restaura.
        """
        self.driver.implicitly_wait(0)
        try:
            contador = self.driver.find_elements(*self.carrito_contador)
        finally:
            self.driver.implicitly_wait(10)
        return int(contador[0].text) if contador else 0

    def ordenar_productos(self, criterio):
        """
            Ordena los productos. Valores validos:
            'az' (A-Z), 'za' (Z-A), 'lohi' (precio menor a mayor), 'hilo' (precio mayor a menor)
        """
        Select(self.driver.find_element(*self.selector_orden)).select_by_value(criterio)

    def ir_al_carrito(self):
        self.driver.find_element(*self.carrito).click()

    def cerrar_sesion(self):
        """
            Abre el menu lateral y hace logout
        """
        self.driver.find_element(*self.menu_boton).click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.logout_link)
        ).click()

from selenium.webdriver.common.by import By


# CREO LA CLASE CHECKOUTPAGE
# Cubre el flujo completo de compra de saucedemo:
#   /cart.html -> /checkout-step-one.html -> /checkout-step-two.html -> /checkout-complete.html
class CheckoutPage:

    def __init__(self, driver):
        self.driver = driver

        # LOCALIZADORES - CARRITO (/cart.html)
        self.items_carrito = (By.CLASS_NAME, "cart_item")
        self.nombres_carrito = (By.CLASS_NAME, "inventory_item_name")
        self.checkout_button = (By.ID, "checkout")
        self.seguir_comprando_button = (By.ID, "continue-shopping")

        # LOCALIZADORES - DATOS DE ENVIO (/checkout-step-one.html)
        self.first_name = (By.ID, "first-name")
        self.last_name = (By.ID, "last-name")
        self.postal_code = (By.ID, "postal-code")
        self.continue_button = (By.ID, "continue")
        self.cancel_button = (By.ID, "cancel")
        self.error_message = (By.CSS_SELECTOR, "[data-test='error']")

        # LOCALIZADORES - RESUMEN (/checkout-step-two.html)
        self.subtotal_label = (By.CLASS_NAME, "summary_subtotal_label")
        self.tax_label = (By.CLASS_NAME, "summary_tax_label")
        self.total_label = (By.CLASS_NAME, "summary_total_label")
        self.finish_button = (By.ID, "finish")

        # LOCALIZADORES - CONFIRMACION (/checkout-complete.html)
        self.complete_header = (By.CLASS_NAME, "complete-header")
        self.complete_text = (By.CLASS_NAME, "complete-text")
        self.back_home_button = (By.ID, "back-to-products")

    # ---------- CARRITO ----------

    def obtener_nombres_productos_carrito(self):
        """
            Devuelve los nombres de los productos que estan en el carrito
        """
        elementos = self.driver.find_elements(*self.nombres_carrito)
        return [elemento.text for elemento in elementos]

    def obtener_cantidad_items_carrito(self):
        return len(self.driver.find_elements(*self.items_carrito))

    def presionar_checkout(self):
        self.driver.find_element(*self.checkout_button).click()

    def seguir_comprando(self):
        self.driver.find_element(*self.seguir_comprando_button).click()

    # ---------- DATOS DE ENVIO ----------

    def ingresar_nombre(self, nombre):
        self.driver.find_element(*self.first_name).send_keys(nombre)

    def ingresar_apellido(self, apellido):
        self.driver.find_element(*self.last_name).send_keys(apellido)

    def ingresar_codigo_postal(self, codigo_postal):
        self.driver.find_element(*self.postal_code).send_keys(codigo_postal)

    def presionar_continuar(self):
        self.driver.find_element(*self.continue_button).click()

    def completar_datos_envio(self, nombre, apellido, codigo_postal):
        """
            Completa el formulario de envio y avanza al resumen
        """
        self.ingresar_nombre(nombre)
        self.ingresar_apellido(apellido)
        self.ingresar_codigo_postal(codigo_postal)
        self.presionar_continuar()

    def cancelar(self):
        self.driver.find_element(*self.cancel_button).click()

    def obtener_mensaje_error(self):
        """
            Devuelve el error del formulario (ej: 'Error: First Name is required')
        """
        return self.driver.find_element(*self.error_message).text

    # ---------- RESUMEN ----------

    def _extraer_monto(self, texto):
        # 'Item total: $29.99' -> 29.99
        return float(texto.split("$")[1])

    def obtener_subtotal(self):
        return self._extraer_monto(self.driver.find_element(*self.subtotal_label).text)

    def obtener_impuesto(self):
        return self._extraer_monto(self.driver.find_element(*self.tax_label).text)

    def obtener_total(self):
        return self._extraer_monto(self.driver.find_element(*self.total_label).text)

    def presionar_finalizar(self):
        self.driver.find_element(*self.finish_button).click()

    # ---------- CONFIRMACION ----------

    def obtener_mensaje_confirmacion(self):
        """
            Devuelve el titulo de la compra exitosa ('Thank you for your order!')
        """
        return self.driver.find_element(*self.complete_header).text

    def obtener_texto_confirmacion(self):
        return self.driver.find_element(*self.complete_text).text

    def volver_a_productos(self):
        self.driver.find_element(*self.back_home_button).click()

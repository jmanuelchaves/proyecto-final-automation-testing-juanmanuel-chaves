import base64
import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Carpeta de capturas, siempre relativa a este archivo (raíz del proyecto)
CARPETA_CAPTURAS = Path(__file__).parent / "reports" / "screenshots"


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    options = Options()

    # Evita algunos avisos/intervenciones de Chrome
    # https://www.selenium.dev/documentation/webdriver/drivers/options/
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-infobars")

    # Desactiva el administrador de contraseñas de Chrome y el aviso
    # "Change your password" (contraseña filtrada), que bloquea los tests
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })

    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(10)

    yield driver

    driver.quit()


# Personalizar el título del reporte HTML
def pytest_html_report_title(report):
    report.title = "Reporte de Automatización - Sauce Demo"


# Si un test falla, saca una captura y la adjunta al reporte HTML
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when == "call" and reporte.failed:
        driver = item.funcargs.get("driver")

        if driver:
            CARPETA_CAPTURAS.mkdir(parents=True, exist_ok=True)

            nombre = re.sub(r"[^a-zA-Z0-9_-]", "_", item.nodeid)
            fecha_hora = datetime.now().strftime("%Y%m%d_%H%M%S")
            ruta_captura = CARPETA_CAPTURAS / f"{nombre}_{fecha_hora}.png"

            if driver.save_screenshot(str(ruta_captura)):
                imagen_base64 = base64.b64encode(
                    ruta_captura.read_bytes()
                ).decode("utf-8")

                extras = getattr(reporte, "extras", [])
                extras.append(
                    pytest_html.extras.png(imagen_base64, name="Captura del error")
                )
                reporte.extras = extras

# Proyecto Final – Framework de Automatización de Pruebas

Autor: Juan Manuel Chaves

## Propósito

Framework de automatización de pruebas en Python que combina:

- **Pruebas de UI** con Selenium WebDriver sobre [saucedemo.com](https://www.saucedemo.com/), aplicando el patrón **Page Object Model**.
- **Pruebas de API** con la biblioteca Requests sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/).
- **Datos de prueba parametrizados**, **capturas de pantalla automáticas** cuando un test falla, **logging** y **reportes HTML**.

## Tecnologías utilizadas

- Python 3.12
- Pytest y pytest-html
- Selenium WebDriver (Google Chrome) y webdriver-manager
- Requests
- Git y GitHub

## Estructura del proyecto

```
.
├── automatizacion_apis/
│   ├── metodos_http.py        # Peticiones HTTP (GET, POST, PUT, DELETE)
│   ├── validaciones.py        # Validaciones reutilizables de respuestas
│   └── tests/
│       └── test_post.py       # Tests de API
├── data/
│   └── datos.py               # Datos de prueba parametrizados
├── pages/                     # Page Object Model
│   ├── LoginPage.py
│   ├── InventoryPage.py
│   └── checkoutPage.py
├── tests/
│   └── test_saucedemo.py      # Tests de UI
├── utils/
│   └── helpers.py             # Logger
├── logs/                      # Logs de ejecución
├── reports/                   # Reporte HTML y capturas de pantalla
├── conftest.py                # Fixture del driver y captura de pantalla ante fallos
├── pytest.ini                 # Configuración de pytest
└── requirements.txt           # Dependencias
```

## Instalación

Requisitos previos: Python 3.12 o superior, Google Chrome y Git.

```bash
git clone https://github.com/<jmanuelchaves>/proyecto-final-automation-testing-juanmanuel-chaves.git
cd proyecto-final-automation-testing-juanmanuel-chaves

python -m venv venv
venv\Scripts\activate          # En macOS/Linux: source venv/bin/activate

pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

```bash
pytest                        # Todas las pruebas (UI + API)
pytest tests                  # Solo UI
pytest automatizacion_apis    # Solo API
pytest -k login               # Solo los tests que tengan "login" en el nombre
```

Los tests de UI abren Google Chrome. Cada test usa su propio navegador, por lo que son independientes entre sí.

## Casos de prueba

**UI (saucedemo.com)**
- Login exitoso (varios usuarios) y login inválido (credenciales incorrectas, usuario bloqueado, campos vacíos).
- Verificación del logo y de la cantidad de productos.
- Ordenamiento de productos (A-Z, Z-A, precio ascendente y descendente).
- Agregar y remover productos del carrito.
- Compra completa (checkout) y checkout con datos incompletos.
- Logout.

**API (JSONPlaceholder)**
- GET (con varios ids), POST, PUT y DELETE.
- Escenarios de error (404).
- Prueba encadenada: publicación → usuario autor → publicaciones del usuario.

## Cómo interpretar los reportes

- **Reporte HTML:** se genera automáticamente en cada ejecución en `reports/reporte.html`. Se abre con cualquier navegador y muestra cada test con su estado (passed / failed), su duración y el detalle del error si falló.
- **Capturas de pantalla:** cuando un test de UI falla se guarda una captura en `reports/screenshots/`, con el nombre del test y la fecha y hora. La misma captura se incluye dentro del reporte HTML, en la fila del test fallido.
- **Logs:** los pasos clave de cada ejecución se registran con `logging` en la carpeta `logs/`.

# Proyecto de automatización de pruebas para SauceDemo

Este proyecto automatiza pruebas de la aplicación web [SauceDemo](https://www.saucedemo.com/) usando Python, Selenium WebDriver y Pytest.

## Descripción

El objetivo es validar funcionalidades básicas como:
- inicio de sesión exitoso
- visualización del catálogo de productos
- agregar un producto al carrito

## Requisitos

- Python 3.8 o superior
- Google Chrome instalado
- Conexión a internet para acceder a SauceDemo

## Instalación

1. Clona el proyecto o descarga los archivos.
2. Crea y activa un entorno virtual (recomendado):
   - Windows PowerShell:
     ```powershell
     py -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
3. Instala las dependencias:
   ```powershell
   pip install -r requirements.txt
   ```

## Estructura del proyecto

- `conftest.py`: define la fixture `driver` que crea y cierra el navegador.
- `requirements.txt`: lista de dependencias Python.
- `tests/test_saucedemo.py`: pruebas automatizadas.
- `utils/helpers.py`: funciones auxiliares para iniciar el navegador y realizar login.

## Cómo ejecutar las pruebas

Ejecuta todas las pruebas:
```powershell
pytest tests/ -v
```

Ejecuta un solo test:
```powershell
pytest tests/test_saucedemo.py::test_agregar_al_carrito -v
```

Generar reporte HTML (opcional):
```powershell
pytest tests/ --html=report.html
```

## Descripción de las pruebas

- `test_login`: verifica que el usuario puede iniciar sesión correctamente.
- `test_catalogo_productos`: verifica que el catálogo carga productos y que el primero se llama "Sauce Labs Backpack".
- `test_agregar_al_carrito`: agrega un producto al carrito y valida el contador y el contenido del carrito.

## Notas importantes

- Actualmente el proyecto usa `utils/helpers.py` para el método `login`, no `utils/login.py`.
- `conftest.py` maneja el cierre del navegador con `driver.quit()` después de cada prueba.
- Si el navegador no abre correctamente, revisa que Chrome esté instalado y actualizado.

## Dependencias

El archivo `requirements.txt` contiene:
- `pytest`
- `selenium`
- `pytest-html`
- `webdriver-manager`

## Mejoras futuras

- Agregar más validaciones al carrito.
- Manejar errores de carga y mensajes de advertencia.
- Separar más funciones en page objects o helpers adicionales.


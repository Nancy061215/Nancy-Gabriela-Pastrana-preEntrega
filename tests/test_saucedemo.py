from utils.helpers import login
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login(driver):
    login(driver, "standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"


def test_catalogo_productos(driver):
    login(driver, "standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    title = driver.find_element(By.CLASS_NAME, "title").text
    assert title == "Products"

    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed()

    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    assert nombre == "Sauce Labs Backpack"


def test_validar_elementos_interfaz(driver):
    login(driver, "standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url
    assert driver.find_element(By.ID, "react-burger-menu-btn").is_displayed()
    assert driver.find_element(By.CLASS_NAME, "shopping_cart_link").is_displayed()
    assert driver.find_element(By.CLASS_NAME, "product_sort_container").is_displayed()
    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"
    assert len(driver.find_elements(By.CLASS_NAME, "inventory_item")) > 0

    menu_button = driver.find_element(By.ID, "react-burger-menu-btn")
    menu_button.click()

    assert WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "inventory_sidebar_link"))
    ).text == "All Items"
    assert driver.find_element(By.ID, "about_sidebar_link").text == "About"
    assert driver.find_element(By.ID, "logout_sidebar_link").text == "Logout"
    assert driver.find_element(By.ID, "reset_sidebar_link").text == "Reset App State"


def test_agregar_al_carrito(driver):
    login(driver, "standard_user", "secret_sauce")
    wait = WebDriverWait(driver, 10)

    nombre_producto = driver.find_element(By.CLASS_NAME, "inventory_item_name").text

    bnt_add = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add to cart')]")
    ))
    bnt_add.click()

    badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert badge.text == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    producto_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert producto_carrito == nombre_producto
    
import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select 
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities
import time
import sys

url_web = "https://gpsinteractivo.com/login"
licencia_usuario = "DEV-000000-0000"


def agregar_contenido(driver):
    print("Navegando a la sección de agregar contenido...")
    boton_agregar_contenido = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/section/div/section[2]/div[1]/div/div[2]/button[1]')
    boton_agregar_contenido.click()
    time.sleep(5)  # Esperar a que la página cargue completamente
   
    select_materia= driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[1]/select')
    materia = Select(select_materia)
    opciones_materias = materia.options
    print("Materias disponibles:")
    for opcion in opciones_materias:
        print(f" - {opcion.text}")
    materia.select_by_visible_text('Sharing 5 - - - BC')
    time.sleep(2)


    select_multimedia = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[2]/div[1]/select')
    multimedia = Select(select_multimedia)
    multimedia.select_by_visible_text('Juegos')

    select_unidad = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[2]/div[1]/select')
    unidad = Select(select_unidad)
    unidad.select_by_visible_text('Unidad 1')
    for u in unidad.options:
        print(f" - {u.text}")
    time.sleep(2)

    select_idioma = driver.find_element(By.XPATH, '/html/body/app-root/app-administrador/app-add-multimedia/div/div[2]/form/div[1]/div[1]/div[2]/div[2]/select')
    idioma = Select(select_idioma)
    idioma.select_by_visible_text('All')
    for i in idioma.options:
        print(f" - {i.text}")
    time.sleep(2)


if __name__ == "__main__":
    print ("Iniciando el navegador...")
    driver = webdriver.Chrome()
    driver.get(url_web)
    driver.maximize_window()
    driver.find_element(By.XPATH, '/html/body/app-root/app-login/section/div[2]/div/div/form/div[1]/div/input').send_keys(licencia_usuario)
    
    boton_inicio = driver.find_element(By.XPATH, '/html/body/app-root/app-login/section/div[2]/div/div/form/button')
    boton_inicio.click()  

    time.sleep(5)  # Esperar a que la página cargue completamente
    agregar_contenido(driver)    

    time.sleep(100000)
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.support.ui import Select

import time


driver = webdriver.Chrome() 
driver.maximize_window()
driver.get("https://prueba1.torvalsoft.com/")
time.sleep(2)

#Agregar Cliente 1
driver.find_element(By.ID, "clienteCedula").send_keys("1850568526")
driver.find_element(By.ID, "clienteNombre").send_keys("Edison")
driver.find_element(By.ID, "clienteApellido").send_keys("Sanchez")
driver.find_element(By.ID, "clienteCorreo").send_keys("esanchez8526@uta.edu.ec")
driver.find_element(By.ID, "clienteTelefono").send_keys("0960483496")
driver.find_element(By.CLASS_NAME, "agregar_cliente").click()
time.sleep(2)

#Agregar Cliente 2
driver.find_element(By.ID, "clienteCedula").send_keys("1802143535")
driver.find_element(By.ID, "clienteNombre").send_keys("Martin")
driver.find_element(By.ID, "clienteApellido").send_keys("Sanchez")
driver.find_element(By.ID, "clienteCorreo").send_keys("msanchez@gmail.com")
driver.find_element(By.ID, "clienteTelefono").send_keys("0984639386")
driver.find_element(By.CLASS_NAME, "agregar_cliente").click()
time.sleep(3)

#Editar Cliente 1
driver.find_element(By.CLASS_NAME, "edit").click()

driver.find_element(By.ID, "clienteNombre").clear()
driver.find_element(By.ID, "clienteNombre").send_keys("Julio")

driver.find_element(By.CLASS_NAME, "agregar_cliente").click()
time.sleep(3)
#Eliminar Cliente 1
driver.find_element(By.CLASS_NAME, "delete").click()
time.sleep(3)
#Abrir Cuentas
driver.find_element(By.ID, "_cuentas").click()

#Agregar Cuenta 1
select_cliente1 = Select(driver.find_element(By.ID, "cuentaCliente"))
select_cliente1.select_by_visible_text("Martin Sanchez")
select_cliente1 = Select(driver.find_element(By.ID, "cuentaTipo"))
select_cliente1.select_by_visible_text("Ahorro")
driver.find_element(By.ID, "agrega_cuenta").click()
time.sleep(3)
#Agregar Cuenta 2
select_cliente1 = Select(driver.find_element(By.ID, "cuentaCliente"))
select_cliente1.select_by_visible_text("Martin Sanchez")
select_cliente1 = Select(driver.find_element(By.ID, "cuentaTipo"))
select_cliente1.select_by_visible_text("Corriente")
driver.find_element(By.ID, "agrega_cuenta").click()
time.sleep(3)
#Desactivar Cuenta Corriente


#Realizar Deposito 1
driver.find_element(By.ID, "_dep0sitos").click()
select_cliente1 = Select(driver.find_element(By.ID, "depositoCuenta"))
select_cliente1.select_by_visible_text("Martin Sanchez - Ahorro")
driver.find_element(By.ID, "depositoFecha").send_keys("18-06-2025")
driver.find_element(By.ID, "depositoMonto").send_keys("500")
time.sleep(2)
driver.find_element(By.NAME, " _agregarDeposito").click()
time.sleep(2)
#Realizar Deposito 2
driver.find_element(By.ID, "_dep0sitos").click()
select_cliente1 = Select(driver.find_element(By.ID, "depositoCuenta"))
select_cliente1.select_by_visible_text("Martin Sanchez - Ahorro")
driver.find_element(By.ID, "depositoFecha").clear()
driver.find_element(By.ID, "depositoFecha").send_keys("10-01-2025")
driver.find_element(By.ID, "depositoMonto").clear()
driver.find_element(By.ID, "depositoMonto").send_keys("700")
time.sleep(2)
driver.find_element(By.NAME, " _agregarDeposito").click()
time.sleep(2)

#Eliminar el utlimo deposito
driver.find_element(By.ID, "eliminarDep").get_attribute("value")
time.sleep(2)
driver.find_element(By.ID, "eliminarDep").click()
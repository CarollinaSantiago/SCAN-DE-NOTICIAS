from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--start-maximized")

service = Service(r"C:\Users\Carolina\Desktop\codigos\NOTICIAS\chromedriver.exe")

print("Iniciando navegador...")

driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.google.com")

time.sleep(2)

print("Digitando busca...")

caixa_busca = driver.find_element(By.NAME, "q")
caixa_busca.send_keys("alagamento diario de pernambuco jornal")
caixa_busca.send_keys(Keys.ENTER)

print("Busca realizada!")

input("Pressione ENTER para fechar o navegador...")
driver.quit()
